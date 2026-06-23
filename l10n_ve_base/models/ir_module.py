from odoo import fields, models, api, _


class IrModule(models.Model):
    _inherit = "ir.module.module"

    serviplus = fields.Boolean(default=False)
