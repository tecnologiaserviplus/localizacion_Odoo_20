# -*- coding: utf-8 -*-
from odoo import _, models
from odoo.exceptions import ValidationError


class StockScrapMove(models.Model):
    _inherit = "stock.move"

    def action_scrap(self):
        """Validate Odoo 20 scrap moves against available stock and manufactured quantities."""
        for move in self:
            if not self.env.company.allow_scrap_more_than_available:
                if not move.check_available_qty():
                    raise ValidationError(
                        _("You cannot scrap more than the available product quantity in this location.")
                    )

            if (
                self.env.company.not_allow_scrap_more_than_what_was_manufactured
                and "production_id" in move._fields
                and move.production_id
            ):
                production = move.production_id
                done_scraps = (
                    production.scrap_ids.filtered(lambda s: s.state == "done")
                    if "scrap_ids" in production._fields
                    else self.env["stock.move"].search([
                        ("production_id", "=", production.id),
                        ("is_scrap", "=", True),
                        ("state", "=", "done"),
                    ])
                )
                if done_scraps:
                    count = sum(done_scraps.mapped("quantity"))
                    if (
                        count >= production.qty_produced
                        or (move.quantity + count) > production.qty_produced
                        or move.quantity > production.qty_produced
                    ):
                        raise ValidationError(
                            _("No more than what is manufactured can be discarded in this operation.")
                        )

        return super().action_scrap()