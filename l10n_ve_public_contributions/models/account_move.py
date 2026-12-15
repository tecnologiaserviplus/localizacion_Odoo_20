from odoo import _, fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    public_contribution_line_ids = fields.One2many(
        comodel_name="account.public.contribution.line",
        inverse_name="move_id",
        string="Timbre Fiscal / CRS",
    )
    public_contribution_count = fields.Integer(
        string="Aportes Públicos",
        compute="_compute_public_contribution_count",
    )

    def _compute_public_contribution_count(self):
        for move in self:
            move.public_contribution_count = len(
                move.public_contribution_line_ids.mapped("contribution_id")
            )

    def action_view_public_contributions(self):
        self.ensure_one()
        contributions = self.public_contribution_line_ids.mapped("contribution_id")
        action = {
            "type": "ir.actions.act_window",
            "name": _("Timbre Fiscal / Responsabilidad Social"),
            "res_model": "account.public.contribution",
            "view_mode": "list,form",
            "domain": [("id", "in", contributions.ids)],
        }
        if len(contributions) == 1:
            action["view_mode"] = "form"
            action["res_id"] = contributions.id
        return action
