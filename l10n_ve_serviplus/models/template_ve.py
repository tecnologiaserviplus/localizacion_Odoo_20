# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import models, fields, api, _
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @template("ve_serviplus")
    def _get_ve_serviplus_template_data(self):
        return {
            "code_digits": "8",
            "property_account_receivable_id": "account_activa_account_11200501",
            "property_account_payable_id": "account_activa_account_21100101",
            "property_account_expense_categ_id": "account_activa_account_51100101",
            "property_account_income_categ_id": "account_activa_account_41100101",
            "name": _("Serviplus"),
        }

    @template("ve_serviplus", "res.company")
    def _get_ve_serviplus_res_company(self):
        vals = {
            "account_fiscal_country_id": "base.ve",
            "bank_account_code_prefix": "111005",
            "cash_account_code_prefix": "111004",
            "transfer_account_code_prefix": "11100599",
            "income_currency_exchange_account_id": "account_activa_account_42300101",
            "expense_currency_exchange_account_id": "account_activa_account_64300101",
            "account_sale_tax_id": "tax1sale",
            "account_purchase_tax_id": "tax1purchase",
        }
        if "account_default_pos_receivable_account_id" in self.env["res.company"]._fields:
            vals["account_default_pos_receivable_account_id"] = "account_activa_account_11200501"
        return {
            self.env.company.id: vals,
        }
