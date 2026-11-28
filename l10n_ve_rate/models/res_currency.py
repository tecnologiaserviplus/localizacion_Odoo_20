from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools import SQL, frozendict, float_round, float_is_zero


import logging

_logger = logging.getLogger(__name__)
class ResCurrency(models.Model):
    _inherit = "res.currency"

    def _get_rates(self, company, date):
        """Override Odoo 20 core _get_rates to use `<= date` for Venezuelan BCV same-day rates."""
        company = company.root_id
        currency_rates = self.env.cr.cache.setdefault('res.currency.rate.values', {})
        key = (company.id, date)
        if rates := currency_rates.get(key):
            return rates

        Currency = self.env['res.currency'].sudo()
        Rate = self.env['res.currency.rate'].sudo()

        currency_query = Currency._search([('id', 'in', self.ids)] if self else [], active_test=False)
        currency_id_field = currency_query.table.id

        rate_query = Rate._search(
            [('name', '<=', date), ('company_id', 'in', (False, company.root_id.id))],
            order='company_id.id, name DESC', limit=1)
        rate_table = rate_query.table
        rate_query.add_where(
            SQL("%s = %s", rate_table.currency_id, currency_id_field))
        rate_query = rate_query.subselect(rate_table.rate, rate_table.name)
        currency_query.add_join('LEFT JOIN LATERAL', 'before_rate', rate_query, SQL('TRUE'))
        rate_query_fallback = Rate._search(
            [('company_id', 'in', (False, company.root_id.id))],
            order='company_id.id, name ASC', limit=1)
        rate_table_fallback = rate_query_fallback.table
        rate_query_fallback.add_where(
            SQL("%s = %s", rate_table_fallback.currency_id, currency_id_field))
        rate_query_fallback = rate_query_fallback.subselect(rate_table_fallback.rate, rate_table_fallback.name)
        currency_query.add_join('LEFT JOIN LATERAL', 'after_rate', rate_query_fallback, SQL('TRUE'))

        rates = {
            currency_id: (rate or 1.0, rate_date)
            for currency_id, rate, rate_date in self.env.execute_query(currency_query.select(
                SQL.identifier('res_currency', 'id'),
                SQL('COALESCE("before_rate"."rate", "after_rate"."rate", 1.0) AS "rate"'),
                SQL('COALESCE("before_rate"."name", "after_rate"."name") AS "name"'),
            ))
        }
        if not self:
            currency_rates[key] = frozendict(rates)
        return rates

    def _convert(self, from_amount, to_currency, company=None, date=None, round=True, custom_rate=0.0):
        """
        Versión Integrada: Soporta custom_rate y garantiza simetría de redondeo
        para evitar descuadres de 0.01 en Bolívares y otras monedas.
        """
        if date is None:
            date = fields.Date.today()
        if company is None:
            company = self.env.company
            
        self, to_currency = self or to_currency, to_currency or self
        assert self, "convert amount from unknown currency"
        assert to_currency, "convert amount to unknown currency"

        if self == to_currency:
            rate = 1.0
        elif custom_rate > 0:
            rate = custom_rate
        else:
            rate = self._get_conversion_rate(self, to_currency, company, date)

        if from_amount:
            to_amount = from_amount * rate
        else:
            return 0.0

        if round:
            rounded_res = to_currency.round(to_amount)
            
            # PRUEBA DE REVERSIBILIDAD: ¿El redondeo mantiene la paridad?
            # Dividimos el resultado redondeado entre la tasa para volver al origen
            back_to_foreign = rounded_res / rate if rate else 0.0
            diff_foreign = from_amount - back_to_foreign
            
            # Si hay una diferencia infinitesimal en la moneda origen (ruido de decimales)
            if not float_is_zero(diff_foreign, precision_rounding=self.rounding):
                # Calculamos el ajuste necesario en la moneda destino (Bolívares, Euros, etc.)
                adjustment = float_round(diff_foreign * rate, precision_rounding=to_currency.rounding)
                # Aplicamos el ajuste para que el asiento sea perfectamente reversible
                
                return rounded_res + adjustment
     
            return rounded_res
        
        return to_amount
    

