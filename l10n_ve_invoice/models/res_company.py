import logging

from odoo import api, fields, models

_logger = logging.getLogger(__name__)

INVOICE_CONTROL_SEQUENCES = (
    {
        "name": "Número de Control",
        "code": "invoice.correlative",
        "padding": 5,
        "active": True,
    },
    {
        "name": "Número de Control para Series",
        "code": "series.invoice.correlative",
        "padding": 5,
        "active": False,
    },
)


class ResCompany(models.Model):
    _inherit = "res.company"

    max_product_invoice = fields.Integer(default=23)
    group_sales_invoicing_series = fields.Boolean()
    show_total_on_usd_invoice = fields.Boolean(default=True)
    show_tag_on_usd_invoice = fields.Boolean(default=True)
    show_column_default_code_free_form = fields.Boolean(default=True)
    auto_select_debit_note_journal = fields.Boolean(default=False) 
    block_invoice_display_date_upper_than_date = fields.Boolean()
    enable_contingency_sequence_alert = fields.Boolean(
        string="Alertar duplicidad con Diario de Contingencia",
        default=False,
    )
    contingency_check_journal_id = fields.Many2one(
        "account.journal",
        string="Diario de Contingencia de Ventas",
        domain="[('type', '=', 'sale'), ('is_contingency', '=', True)]",
    )
    contingency_sequence_alert_mode = fields.Selection(
        [
            ("warning", "Solo alerta informativa"),
            ("block", "Alerta y bloquear confirmación"),
        ],
        string="Modo de alerta de contingencia",
        default="warning",
    )

    def _create_missing_company_sequences(self, sequence_specs):
        """Create missing ir.sequence records per company from the given specs."""
        if not self or not sequence_specs:
            return self.env["ir.sequence"]

        codes = [spec["code"] for spec in sequence_specs]
        existing = (
            self.env["ir.sequence"]
            .with_context(active_test=False)
            .sudo()
            .search([("code", "in", codes), ("company_id", "in", self.ids)])
        )
        existing_pairs = {(seq.code, seq.company_id.id) for seq in existing}

        vals_list = [
            {**spec, "company_id": company.id}
            for company in self
            for spec in sequence_specs
            if (spec["code"], company.id) not in existing_pairs
        ]
        if vals_list:
            return self.env["ir.sequence"].sudo().create(vals_list)
        return self.env["ir.sequence"]

    def _create_invoice_control_sequences(self):
        """Ensure invoice control sequences exist for each company in self."""
        return self._create_missing_company_sequences(INVOICE_CONTROL_SEQUENCES)

    @api.model
    def create_missing_invoice_control_sequences(self):
        """Create missing invoice control sequences for all existing companies."""
        return self.sudo().search([])._create_invoice_control_sequences()

    @api.model_create_multi
    def create(self, vals_list):
        companies = super().create(vals_list)
        companies._create_invoice_control_sequences()
        return companies
