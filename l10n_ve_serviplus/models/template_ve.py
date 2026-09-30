# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import models, fields, api, _
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @template("ve_serviplus")
    def _get_ve_serviplus_template_data(self):
        return {
            "code_digits": "7",
            "property_account_receivable_id": "account_activa_account_11130501",
            "property_account_payable_id": "account_activa_account_21101001",
            "property_account_expense_categ_id": "account_activa_account_61600101",
            "property_account_income_categ_id": "account_activa_account_41051001",
            "name": _("Serviplus"),
        }

    @template("ve_serviplus", "res.company")
    def _get_ve_serviplus_res_company(self):
        vals = {
            "account_fiscal_country_id": "base.ve",
            "bank_account_code_prefix": "1113",
            "cash_account_code_prefix": "1111",
            "transfer_account_code_prefix": "1129003",
            "income_currency_exchange_account_id": "account_activa_account_71050102",
            "expense_currency_exchange_account_id": "account_activa_account_72050102",
            "account_sale_tax_id": "tax1sale",
            "account_purchase_tax_id": "tax1purchase",
        }
        if "account_default_pos_receivable_account_id" in self.env["res.company"]._fields:
            vals["account_default_pos_receivable_account_id"] = "account_activa_account_11130501"
        return {
            self.env.company.id: vals,
        }
