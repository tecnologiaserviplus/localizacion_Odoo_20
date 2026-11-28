import logging
from odoo import api, fields, models, _

_logger = logging.getLogger(__name__)


class StockScrapMoveDonation(models.Model):
    _inherit = "stock.move"

    is_donation = fields.Boolean(string="Is Donation", default=False)
    scrap_location_domain = fields.Char(
        string="Scrap Location Domain",
        compute="_compute_scrap_location_domain",
    )

    @api.depends("is_donation")
    def _compute_scrap_location_domain(self):
        native_domain = "[('usage', '=', 'inventory')]"
        for move in self:
            if move.is_donation:
                move.scrap_location_domain = "[('is_donation_warehouse', '=', True)]"
            else:
                move.scrap_location_domain = native_domain

    @api.onchange("is_donation", "company_id")
    def _onchange_is_donation_location(self):
        for move in self:
            if move.is_donation:
                donation_loc = self.env["stock.location"].search(
                    [
                        ("is_donation_warehouse", "=", True),
                        ("company_id", "=", move.company_id.id),
                    ],
                    limit=1,
                )
                if donation_loc:
                    move.location_dest_id = donation_loc

    def _prepare_scrap_move_vals(self):
        vals = super()._prepare_scrap_move_vals()
        if self.is_donation:
            vals["reference"] = self.env["ir.sequence"].next_by_code("stock.donation") or _("New")
        return vals

    def do_scrap(self):
        """Compatibility wrapper delegating to Odoo 20 action_scrap."""
        return self.action_scrap()
