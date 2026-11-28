from odoo import api, models, fields, _


class TaxUnit(models.Model):
    _name = "tax.unit"
    _description = "Tax Unit"
    _order = "date desc, id desc"

    name = fields.Char(string="Description", help="Tax Unit Description", required=True, store=True)
    value = fields.Float(help="Tax unit value", required=True, store=True)
    date = fields.Date(string="Effective Date", default=fields.Date.context_today, store=True)
    status = fields.Boolean(default=False, string="Active?", store=True)

    @api.model
    def get_active_tax_unit(self, target_date=None):
        """Return the active Tax Unit applicable for target_date (or latest active)."""
        target_date = target_date or fields.Date.context_today(self)
        domain = [("status", "=", True)]
        dated_tu = self.search(
            domain + [("date", "!=", False), ("date", "<=", target_date)],
            order="date desc, id desc",
            limit=1,
        )
        if dated_tu:
            return dated_tu
        return self.search(domain, order="date desc, id desc", limit=1)
