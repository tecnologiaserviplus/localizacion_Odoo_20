import json

def check_journals(env):
    out = {}
    journals = env['account.journal'].search([('name', 'ilike', 'Retencion')])
    for j in journals:
        out[j.name] = {
            'type': j.type,
            'inbound_methods': [m.code for m in j.inbound_payment_method_line_ids],
            'outbound_methods': [m.code for m in j.outbound_payment_method_line_ids]
        }
    with open('c:\\xampp\\htdocs\\Odoo_19\\custom_addons\\journal_check.json', 'w') as f:
        json.dump(out, f, indent=4)

if __name__ == '__main__':
    check_journals(env)
