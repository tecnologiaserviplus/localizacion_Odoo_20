from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    public_contribution_journal_id = fields.Many2one(
        related="company_id.public_contribution_journal_id",
        readonly=False,
    )
    timbre_fiscal_account_id = fields.Many2one(
        related="company_id.timbre_fiscal_account_id",
        readonly=False,
    )
    timbre_fiscal_rate = fields.Float(
        related="company_id.timbre_fiscal_rate",
        readonly=False,
    )
    crs_account_id = fields.Many2one(
        related="company_id.crs_account_id",
        readonly=False,
    )
    crs_rate = fields.Float(
        related="company_id.crs_rate",
        readonly=False,
    )
