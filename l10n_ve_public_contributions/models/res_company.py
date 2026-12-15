from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    public_contribution_journal_id = fields.Many2one(
        comodel_name="account.journal",
        string="Diario de Timbre Fiscal y CRS",
        domain="[('type', '=', 'general')]",
        help="Diario contable misceláneo utilizado para registrar los asientos de Timbre Fiscal (1x1000) y Aporte CRS (3%).",
    )
    timbre_fiscal_account_id = fields.Many2one(
        comodel_name="account.account",
        string="Cuenta de Gasto Timbre Fiscal",
        domain="[('account_type', 'in', ('expense', 'expense_direct_cost', 'asset_current'))]",
        help="Cuenta contable donde se contabilizan las retenciones de Ley de Timbre Fiscal (ej. 64100104 TIMBRES FISCALES).",
    )
    timbre_fiscal_rate = fields.Float(
        string="Alícuota Timbre Fiscal (%)",
        digits=(16, 4),
        default=0.10,
        help="Porcentaje por defecto para retenciones de Ley de Timbre Fiscal (1x1000 = 0.10%).",
    )
    crs_account_id = fields.Many2one(
        comodel_name="account.account",
        string="Cuenta de Gasto Responsabilidad Social (CRS)",
        domain="[('account_type', 'in', ('expense', 'expense_direct_cost', 'asset_current'))]",
        help="Cuenta contable donde se contabilizan los aportes de Compromiso de Responsabilidad Social (ej. 64100102).",
    )
    crs_rate = fields.Float(
        string="Alícuota CRS (%)",
        digits=(16, 4),
        default=3.00,
        help="Porcentaje por defecto para aportes de Compromiso de Responsabilidad Social (3.00%).",
    )
