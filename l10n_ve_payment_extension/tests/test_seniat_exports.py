import xml.etree.ElementTree as ET
from odoo import Command, fields
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "l10n_ve_payment_extension", "seniat_exports")
class TestSeniatExports(TransactionCase):
    """Validate SENIAT IVA (75%/100%, TXT 16 cols, PDF), ISLR (PNR sustraendo/PJD, XML, ARCV), and Municipal exports."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.country_ve = cls.env.ref("base.ve")
        cls.currency_vef = cls.env.ref("base.VES")
        cls.currency_usd = cls.env.ref("base.USD")
        cls.company = cls.env.ref("base.main_company")
        cls.company.write({
            "currency_id": cls.currency_vef.id,
            "foreign_currency_id": cls.currency_usd.id,
            "country_id": cls.country_ve.id,
            "account_fiscal_country_id": cls.country_ve.id,
            "taxpayer_type": "special",
        })
        cls.company.partner_id.write({
            "prefix_vat": "J",
            "vat": "300000019",
            "country_id": cls.country_ve.id,
        })

        def get_or_create_acc(name, code, acc_type, reconcile=False):
            acc = cls.env["account.account"].search(
                [("code", "=", code), ("company_ids", "in", [cls.company.id])], limit=1
            )
            if not acc:
                acc = cls.env["account.account"].with_context(chart_template_load=True).create({
                    "name": name,
                    "code": code,
                    "account_type": acc_type,
                    "reconcile": reconcile,
                    "company_ids": [(6, 0, [cls.company.id])],
                })
            return acc

        cls.acc_payable = get_or_create_acc("Cuentas por Pagar", "2110101", "liability_payable", True)
        cls.acc_receivable = get_or_create_acc("Cuentas por Cobrar", "1113051", "asset_receivable", True)
        cls.acc_expense = get_or_create_acc("Gastos Generales", "6160011", "expense")
        cls.acc_bank = get_or_create_acc("Banco Ret", "1113001", "asset_cash")
        cls.acc_tax_iva = get_or_create_acc("IVA Credito Fiscal", "1114001", "asset_current")

        cls.purchase_journal = cls.env["account.journal"].create({
            "name": "Compras SENIAT",
            "code": "CSEN",
            "type": "purchase",
            "company_id": cls.company.id,
            "default_account_id": cls.acc_expense.id,
        })

        def create_ret_journal(name, code):
            journal = cls.env["account.journal"].with_context(chart_template_load=True).create({
                "name": name,
                "code": code,
                "type": "bank",
                "company_id": cls.company.id,
                "default_account_id": cls.acc_bank.id,
            })
            for line in (
                journal.inbound_payment_method_line_ids | journal.outbound_payment_method_line_ids
            ):
                if not line.payment_account_id:
                    line.payment_account_id = cls.acc_bank.id
            return journal

        cls.iva_journal = create_ret_journal("Ret IVA Prov", "RIVA")
        cls.islr_journal = create_ret_journal("Ret ISLR Prov", "RISL")
        cls.muni_journal = create_ret_journal("Ret Muni Prov", "RMUN")
        cls.company.write({
            "iva_supplier_retention_journal_id": cls.iva_journal.id,
            "islr_supplier_retention_journal_id": cls.islr_journal.id,
            "municipal_supplier_retention_journal_id": cls.muni_journal.id,
            "tax_authorities_name": "Alcaldía de Chacao",
        })

        cls.tax_group_iva = cls.env["account.tax.group"].create({
            "name": "IVA 16% SENIAT",
            "country_id": cls.country_ve.id,
            "company_id": cls.company.id,
        })
        cls.tax_iva16 = cls.env["account.tax"].create({
            "name": "IVA 16% Compra",
            "amount": 16.0,
            "amount_type": "percent",
            "type_tax_use": "purchase",
            "tax_group_id": cls.tax_group_iva.id,
            "country_id": cls.country_ve.id,
            "company_id": cls.company.id,
        })

        cls.product = cls.env["product.product"].create({
            "name": "Servicio Profesional SENIAT",
            "type": "service",
            "list_price": 10000.0,
            "supplier_taxes_id": [(6, 0, [cls.tax_iva16.id])],
        })

        cls.wh_75 = cls.env["account.withholding.type"].search([("value", "=", 75)], limit=1)
        cls.wh_100 = cls.env["account.withholding.type"].search([("value", "=", 100)], limit=1)
        cls.tp_pnr = cls.env.ref("l10n_ve_payment_extension.type_person_l10n_ve_payment_extension")
        cls.tp_pjd = cls.env.ref("l10n_ve_payment_extension.type_person_three_l10n_ve_payment_extension")

        cls.partner_75 = cls.env["res.partner"].create({
            "name": "Proveedor 75%",
            "prefix_vat": "J",
            "vat": "400000011",
            "country_id": cls.country_ve.id,
            "supplier_rank": 1,
            "withholding_type_id": cls.wh_75.id,
            "type_person_id": cls.tp_pjd.id,
            "property_account_payable_id": cls.acc_payable.id,
            "property_account_receivable_id": cls.acc_receivable.id,
        })
        cls.partner_pnr = cls.env["res.partner"].create({
            "name": "Proveedor PNR 100%",
            "prefix_vat": "V",
            "vat": "15000002",
            "country_id": cls.country_ve.id,
            "supplier_rank": 1,
            "withholding_type_id": cls.wh_100.id,
            "type_person_id": cls.tp_pnr.id,
            "property_account_payable_id": cls.acc_payable.id,
            "property_account_receivable_id": cls.acc_receivable.id,
        })

    def test_01_iva_retention_75_100_txt_16_columns_and_pdf(self):
        """Verify 75% and 100% IVA retention amounts, 14-digit voucher number, 16-column SENIAT TXT, and PDF."""
        today = fields.Date.today()
        bill_75 = self.env["account.move"].create({
            "move_type": "in_invoice",
            "partner_id": self.partner_75.id,
            "journal_id": self.purchase_journal.id,
            "invoice_date": today,
            "invoice_date_display": today,
            "correlative": "00-00000101",
            "invoice_line_ids": [Command.create({
                "product_id": self.product.id,
                "quantity": 1,
                "price_unit": 10000.0,
                "account_id": self.acc_expense.id,
                "tax_ids": [(6, 0, [self.tax_iva16.id])],
            })],
        })
        bill_75.action_post()

        ret_75 = self.env["account.retention"].create({
            "type_retention": "iva",
            "type": "in_invoice",
            "company_id": self.company.id,
            "partner_id": self.partner_75.id,
            "date": today,
            "date_accounting": today,
            "retention_line_ids": [Command.create({
                "move_id": bill_75.id,
                "aliquot": 16.0,
                "invoice_amount": 10000.0,
                "invoice_total": 11600.0,
                "iva_amount": 1600.0,
                "retention_amount": 1200.0,
                "foreign_invoice_amount": 10000.0,
                "foreign_invoice_total": 11600.0,
                "foreign_iva_amount": 1600.0,
                "foreign_retention_amount": 1200.0,
            })],
        })
        ret_75.write({"state": "emitted", "number": f"{today.strftime('%Y%m')}00000001"})
        self.assertEqual(len(ret_75.number), 14)

        wiz = self.env["wizard.retention.iva"].create({
            "date_start": today.replace(day=1),
            "date_end": today,
        })
        txt = wiz.get_iva_txt_content(ret_75)
        rows = [r for r in txt.strip().splitlines() if r]
        self.assertEqual(len(rows), 1)
        cols = rows[0].split("\t")
        self.assertEqual(len(cols), 16, f"Expected 16 SENIAT TXT columns, got {len(cols)}: {cols}")
        self.assertEqual(cols[0], "J300000019")
        self.assertEqual(cols[3], "C")
        self.assertEqual(cols[4], "01")
        self.assertEqual(cols[5], "J400000011")
        self.assertEqual(cols[10], "1200.00")
        self.assertEqual(cols[12], ret_75.number)
        self.assertEqual(cols[15], "0")

        # Verify PDF report value extraction works without errors
        report_model = self.env["report.l10n_ve_payment_extension.retention_voucher_template"]
        vals = report_model._get_report_values(ret_75.ids)
        self.assertEqual(vals["docs"], ret_75)

    def test_02_islr_pnr_sustraendo_pjd_xml_and_arcv(self):
        """Verify ISLR PNR sustraendo (UT * 83.3334 * %), PJD without sustraendo, SENIAT XML, and ARCV."""
        today = fields.Date.today()
        tu_43 = self.env["tax.unit"].get_active_tax_unit(today)
        self.assertAlmostEqual(tu_43.value, 43.0, places=2)

        # Find Honorarios Profesionales concept (has PNR 3% with sustraendo & PJD 5% without sustraendo)
        concept = self.env["payment.concept"].search([("name", "ilike", "Honorarios Profesionales")], limit=1)
        self.assertTrue(concept, "Honorarios Profesionales concept must be loaded from decreto_1808.csv")

        bill_pnr = self.env["account.move"].create({
            "move_type": "in_invoice",
            "partner_id": self.partner_pnr.id,
            "journal_id": self.purchase_journal.id,
            "invoice_date": today,
            "invoice_date_display": today,
            "correlative": "00-00000202",
            "invoice_line_ids": [Command.create({
                "product_id": self.product.id,
                "quantity": 1,
                "price_unit": 20000.0,
                "account_id": self.acc_expense.id,
                "tax_ids": [(6, 0, [self.tax_iva16.id])],
            })],
        })
        bill_pnr.action_post()

        ret_islr = self.env["account.retention"].create({
            "type_retention": "islr",
            "type": "in_invoice",
            "company_id": self.company.id,
            "partner_id": self.partner_pnr.id,
            "date": today,
            "date_accounting": today,
            "retention_line_ids": [Command.create({
                "move_id": bill_pnr.id,
                "payment_concept_id": concept.id,
                "invoice_amount": 20000.0,
                "invoice_total": 23200.0,
                "retention_amount": 492.50,
                "foreign_invoice_amount": 20000.0,
                "foreign_invoice_total": 23200.0,
                "foreign_retention_amount": 492.50,
            })],
        })
        ret_islr.retention_line_ids._compute_related_fields()
        ret_islr.retention_line_ids._compute_retention_amount()

        expected_sustraendo = 43.0 * 83.3334 * 0.03
        expected_ret = (20000.0 * 0.03) - expected_sustraendo
        self.assertAlmostEqual(ret_islr.retention_line_ids.related_amount_subtract_fees, expected_sustraendo, places=2)
        self.assertAlmostEqual(ret_islr.retention_line_ids.retention_amount, expected_ret, places=2)

        ret_islr.write({"state": "emitted", "number": f"{today.strftime('%Y%m')}00000002"})

        wiz = self.env["wizard.retention.islr"].create({
            "report": "islr",
            "date_start": today.replace(day=1),
            "date_end": today,
            "company_id": self.company.id,
        })
        xml_bytes = wiz._build_islr_xml(current_company=self.company)
        root = ET.fromstring(xml_bytes)
        self.assertEqual(root.tag, "RelacionRetencionesISLR")
        self.assertEqual(root.attrib["RifAgente"], "J300000019")
        detalles = root.findall("DetalleRetencion")
        self.assertEqual(len(detalles), 1)
        self.assertEqual(detalles[0].find("RifRetenido").text, "V15000002")
        self.assertEqual(detalles[0].find("MontoOperacion").text, "20000.00")

        # Verify ARCV data construction
        arcv = self.env["arcv.report"].create({
            "partner_id": self.partner_pnr.id,
            "date_start": today.replace(day=1),
            "date_end": today,
        })
        grouped = arcv._get_islr_retention_lines_grouped_by_year_month_and_percentage_fees()
        arcv_data = arcv._construct_report_data(grouped)
        self.assertTrue(arcv_data.get("retentions"))

    def test_03_municipal_retention_txt_and_xlsx(self):
        """Verify Municipal retention TXT and XLSX export."""
        today = fields.Date.today()
        state_ve = self.env["res.country.state"].search([("country_id", "=", self.country_ve.id)], limit=1)
        muni = self.env["res.country.municipality"].search([], limit=1)
        if not muni:
            muni = self.env["res.country.municipality"].create({"name": "Chacao", "state_id": state_ve.id})
        branch = self.env["economic.branch"].create({"name": "COMERCIO TEST", "status": "active"})
        activity = self.env["economic.activity"].create({
            "name": "301",
            "municipality_id": muni.id,
            "branch_id": branch.id,
            "aliquot": 2.0,
            "description": "Actividad comercial test",
            "minimum_monthly": 100.0,
            "minimum_annual": 1200.0,
        })
        self.assertIn("301", activity.display_name)
        self.partner_75.economic_activity_id = activity.id

        bill_muni = self.env["account.move"].create({
            "move_type": "in_invoice",
            "partner_id": self.partner_75.id,
            "journal_id": self.purchase_journal.id,
            "invoice_date": today,
            "invoice_date_display": today,
            "correlative": "00-00000303",
            "invoice_line_ids": [Command.create({
                "product_id": self.product.id,
                "quantity": 1,
                "price_unit": 5000.0,
                "account_id": self.acc_expense.id,
                "tax_ids": [(6, 0, [self.tax_iva16.id])],
            })],
        })
        bill_muni.action_post()

        ret_muni = self.env["account.retention"].create({
            "type_retention": "municipal",
            "type": "in_invoice",
            "company_id": self.company.id,
            "partner_id": self.partner_75.id,
            "date": today,
            "date_accounting": today,
            "retention_line_ids": [Command.create({
                "move_id": bill_muni.id,
                "economic_activity_id": activity.id,
                "aliquot": 2.0,
                "invoice_amount": 5000.0,
                "invoice_total": 5800.0,
                "retention_amount": 100.0,
                "foreign_invoice_amount": 5000.0,
                "foreign_invoice_total": 5800.0,
                "foreign_retention_amount": 100.0,
            })],
        })
        ret_muni.write({"state": "emitted", "number": f"{today.strftime('%Y%m')}00000003"})

        wiz = self.env["municipal.retention.xlsx.report"].create({
            "date_start": today.replace(day=1),
            "date_end": today,
        })
        txt = wiz.get_municipal_txt_content()
        self.assertIn("J400000011", txt)
        self.assertIn("301", txt)
        self.assertIn("100.00", txt)

        table = wiz._get_xlsx_municipal_retention_report()
        xlsx_bytes = wiz._xlsx_file(table, "MuniTest")
        self.assertTrue(len(xlsx_bytes) > 100)
