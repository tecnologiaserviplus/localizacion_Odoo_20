from odoo import http
from odoo.http import request


class GenerateTxt(http.Controller):
    @http.route("/web/binary/download_retention_iva_txt", type="http", auth="user")
    def download_retention_iva_txt(self, date_start, date_end, company_id, **kw):
        retentions = request.env["account.retention"].search(
            [
                ("date", ">=", date_start),
                ("date", "<=", date_end),
                ("state", "=", "emitted"),
                ("type_retention", "=", "iva"),
                ("type", "=", "in_invoice"),
                ("company_id", "=", int(company_id)),
            ]
        )

        content = request.env["wizard.retention.iva"].get_iva_txt_content(retentions)
        return request.make_response(
            content,
            [
                ("Content-Type", "text/plain; charset=utf-8"),
                ("Content-Disposition", "attachment; filename=retenciones_iva.txt"),
            ],
        )
