from dateutil.relativedelta import relativedelta
from io import StringIO
from odoo import fields, models, _
from odoo.exceptions import UserError
from datetime import date


def _clean_rif(prefix, vat):
    raw = ((prefix or "") + (vat or "")).replace("-", "").strip().upper()
    if prefix and raw.startswith(prefix.upper() * 2):
        raw = raw[len(prefix):]
    return raw


class TxtWizard(models.TransientModel):
    _name = "wizard.retention.iva"
    _description = "File IVA taxes with the SENIAT"

    date_start = fields.Date(default=date.today().replace(day=1))
    date_end = fields.Date(default=date.today().replace(day=1) + relativedelta(months=1, days=-1))

    def generate_txt(self):
        company_id = self.env.company.id
        if not (self.date_start and self.date_end):
            raise UserError(_("You must enter a start and end date"))
        if not self.env.company.vat:
            raise UserError(_("No VAT number for company %s" % self.env.company.name))
        retention_count = self.env["account.retention"].search_count(
            [
                ("date", ">=", self.date_start),
                ("date", "<=", self.date_end),
                ("state", "=", "emitted"),
                ("type_retention", "=", "iva"),
                ("type", "=", "in_invoice"),
                ("company_id", "=", company_id),
            ]
        )
        if retention_count == 0:
            raise UserError(_("No retentions found for the selected period"))

        url = "/web/binary/download_retention_iva_txt?&date_start=%s&date_end=%s&company_id=%s" % (
            self.date_start,
            self.date_end,
            str(company_id),
        )
        return {"type": "ir.actions.act_url", "url": url, "target": "self"}

    def get_iva_txt_content(self, retentions):
        """Return SENIAT 16-column tab-delimited TXT content for IVA retentions."""
        data = self._retention_iva(retentions)
        f = StringIO()
        for l in data:
            cols = [
                str(l.get("RIF del agente de retención") or ""),
                str(l.get("Período impositivo") or ""),
                str(l.get("Fecha de factura") or ""),
                str(l.get("Tipo de operación") or "C"),
                str(l.get("Tipo de documento") or "01"),
                str(l.get("RIF de proveedor") or ""),
                str(l.get("Número de documento") or ""),
                str(l.get("Número de control") or "0"),
                "{:.2f}".format(l.get("Monto total del documento") or 0.0),
                "{:.2f}".format(l.get("Base imponible") or 0.0),
                "{:.2f}".format(l.get("Monto del Iva Retenido") or 0.0),
                str(l.get("Número del documento afectado") or "0"),
                str(l.get("Número de comprobante de retención") or "0"),
                "{:.2f}".format(l.get("Monto exento del IVA") or 0.0),
                "{:.2f}".format(l.get("Alícuota") or 0.0),
                str(l.get("Número de Expediente") or "0"),
            ]
            f.write("\t".join(cols) + "\n")
        return f.getvalue()

    def _retention_iva(self, retentions):
        document_types = {
            "in_invoice": "01",
            "in_debit": "02",
            "in_refund": "03",
        }

        data = []
        for line in retentions.mapped("retention_line_ids"):
            line_data = {}
            comp_partner = line.retention_id.company_id.partner_id
            comp_vat = (comp_partner.vat or "").replace("-", "").strip().upper()
            if comp_partner.prefix_vat and not comp_vat.startswith(("V", "E", "J", "G", "P", "C")):
                comp_vat = comp_partner.prefix_vat + comp_vat
            line_data["RIF del agente de retención"] = comp_vat
            line_data["Período impositivo"] = line.retention_id.date.strftime("%Y%m")
            inv_date = line.move_id.invoice_date_display or line.move_id.invoice_date or line.retention_id.date
            line_data["Fecha de factura"] = inv_date.strftime("%Y-%m-%d")
            line_data["Tipo de operación"] = "C"

            if line.move_id.journal_id.is_debit:
                line_data["Tipo de documento"] = document_types["in_debit"]
                line_data["Número del documento afectado"] = line.move_id.debit_origin_id.name or "0"
            else:
                line_data["Tipo de documento"] = document_types.get(line.move_id.move_type, "01")
                line_data["Número del documento afectado"] = line.move_id.reversed_entry_id.name or "0"

            line_data["RIF de proveedor"] = _clean_rif(
                line.retention_id.partner_id.prefix_vat,
                line.retention_id.partner_id.vat,
            )
            line_data["Número de documento"] = line.move_id.name or "0"
            line_data["Número de control"] = line.move_id.correlative or "00-00000000"
            voucher_num = str(line.retention_id.number or "").strip()
            line_data["Número de comprobante de retención"] = (
                voucher_num.zfill(14) if voucher_num.isdigit() else (voucher_num or "0")
            )
            line_data["Alícuota"] = line.aliquot
            if not line.retention_id.base_currency_is_vef:
                exempt_amount = sum(
                    line.move_id.invoice_line_ids.filtered(lambda l: l.tax_ids.amount == 0).mapped(
                        "foreign_subtotal"
                    )
                )

                line_data["Monto total del documento"] = (
                    line.foreign_invoice_amount + line.foreign_iva_amount + exempt_amount
                )
                line_data["Base imponible"] = line.foreign_invoice_amount
                line_data["Monto del Iva Retenido"] = line.foreign_retention_amount
                line_data["Monto exento del IVA"] = exempt_amount
            else:
                exempt_amount = sum(
                    line.move_id.invoice_line_ids.filtered(lambda l: l.tax_ids.amount == 0).mapped(
                        "price_subtotal"
                    )
                )
                line_data["Monto total del documento"] = (
                    line.invoice_amount + line.iva_amount + exempt_amount
                )
                line_data["Base imponible"] = line.invoice_amount
                line_data["Monto del Iva Retenido"] = line.retention_amount
                line_data["Monto exento del IVA"] = exempt_amount
            line_data["Número de Expediente"] = "0"
            data.append(line_data)
        return data
