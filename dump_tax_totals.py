import json

invoice = env['account.move'].search([('move_type', '=', 'in_invoice')], limit=1)
if invoice:
    with open('c:\\xampp\\htdocs\\Odoo_19\\custom_addons\\tax_totals.json', 'w') as f:
        json.dump(invoice.tax_totals, f, indent=4)
