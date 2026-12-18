from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "l10n_ve_invoice")
class TestCompanyInvoiceSequences(TransactionCase):
    """Tests automatic creation of invoice control sequences per company."""

    def _get_company_sequences(self, company):
        return (
            self.env["ir.sequence"]
            .with_context(active_test=False)
            .search(
                [
                    ("company_id", "=", company.id),
                    ("code", "in", ["invoice.correlative", "series.invoice.correlative"]),
                ]
            )
        )

    def test_01_new_company_creates_invoice_control_sequences(self):
        company = self.env["res.company"].create({"name": "Galpego Test"})
        sequences = self._get_company_sequences(company)
        by_code = {seq.code: seq for seq in sequences}

        self.assertEqual(set(by_code.keys()), {"invoice.correlative", "series.invoice.correlative"})
        self.assertTrue(by_code["invoice.correlative"].active)
        self.assertEqual(by_code["invoice.correlative"].padding, 5)
        self.assertFalse(by_code["series.invoice.correlative"].active)
        self.assertEqual(by_code["series.invoice.correlative"].padding, 5)

        self.env["res.company"].create_missing_invoice_control_sequences()
        self.assertEqual(len(self._get_company_sequences(company)), 2)

    def test_02_create_missing_invoice_control_sequences_backfills(self):
        company = self.env["res.company"].create({"name": "Inversiones Test"})
        self._get_company_sequences(company).unlink()
        self.assertFalse(self._get_company_sequences(company))

        self.env["res.company"].create_missing_invoice_control_sequences()
        sequences = self._get_company_sequences(company)
        self.assertEqual(
            {seq.code for seq in sequences},
            {"invoice.correlative", "series.invoice.correlative"},
        )
