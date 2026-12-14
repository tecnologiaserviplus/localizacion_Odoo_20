from odoo import api, fields, models
from odoo.tools.sql import table_exists


class IrActionsReport(models.Model):
    _inherit = "ir.actions.report"

    company_ids = fields.Many2many(
        comodel_name="res.company",
        relation="ir_actions_report_res_company_rel",
        column1="report_id",
        column2="company_id",
        string="Empresas permitidas",
        help=(
            "Si se seleccionan empresas, este formato de impresión solo aparecerá "
            "en el menú Imprimir cuando la empresa activa sea una de ellas. "
            "Si se deja vacío, estará visible para todas las empresas."
        ),
    )


class IrActionsActions(models.Model):
    _inherit = "ir.actions.actions"

    @api.model
    def get_bindings(self, model_name):
        result = super().get_bindings(model_name)
        reports = result.get("report")
        if not reports:
            return result

        report_ids = [r["id"] for r in reports if r.get("id")]
        if not report_ids:
            return result

        # Evitar error si el código ya se cargó pero aún no se ha actualizado el módulo (-u l10n_ve_invoice)
        if not table_exists(self.env.cr, "ir_actions_report_res_company_rel"):
            return result

        active_company_id = self.env.company.id
        report_recs = self.env["ir.actions.report"].sudo().browse(report_ids)
        allowed_map = {
            rep.id: set(rep.company_ids.ids)
            for rep in report_recs
            if rep.exists()
        }

        filtered = [
            r
            for r in reports
            if not allowed_map.get(r["id"]) or active_company_id in allowed_map[r["id"]]
        ]

        if filtered:
            result["report"] = filtered
        else:
            result.pop("report", None)
        return result
