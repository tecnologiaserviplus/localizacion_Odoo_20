from odoo import api, models, fields, _


class TaxUnit(models.Model):
    _inherit = "tax.unit"

    status = fields.Boolean(default=True, string="Active?", store=True)
