from odoo import http
#import pandas as pd


class IslrReportController(http.Controller):
    @http.route("/web/download_islr_report", type="http", auth="user")
    def download_islr_report(self, report, wizard, start, end, current_company_id):
        islr_report_model = http.request.env["wizard.retention.islr"]
        company = http.request.env["res.company"].browse(int(current_company_id))
        islr_report = islr_report_model.search([], order="id desc", limit=1)

        table = islr_report._retention_islr_excel(company)
        file = islr_report._excel_file_retention_islr(
            table, "XML Retencion de ISLR", start, end, company
        )

        return http.request.make_response(
            file,
            headers=[
                (
                    "Content-Type",
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                ),
                ("Content-Length", len(file)),
                ("Content-Disposition", "attachment; filename=ISLR_Report.xlsm;"),
            ],
        )

    @http.route("/web/download_islr_xml", type="http", auth="user")
    def download_islr_xml(self, wizard_id, current_company_id=None):
        wiz = http.request.env["wizard.retention.islr"].browse(int(wizard_id))
        company = (
            http.request.env["res.company"].browse(int(current_company_id))
            if current_company_id
            else http.request.env.company
        )
        xml_bytes = wiz._build_islr_xml(current_company=company)
        return http.request.make_response(
            xml_bytes,
            headers=[
                ("Content-Type", "application/xml; charset=utf-8"),
                ("Content-Length", len(xml_bytes)),
                ("Content-Disposition", "attachment; filename=ISLR_SENIAT.xml;"),
            ],
        )
