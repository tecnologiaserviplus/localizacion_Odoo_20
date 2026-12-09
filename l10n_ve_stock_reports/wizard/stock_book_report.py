from collections import defaultdict
import logging
from datetime import datetime, timedelta
from io import BytesIO

import xlsxwriter
from dateutil.relativedelta import relativedelta
from odoo import fields, models
from xlsxwriter import utility

_logger = logging.getLogger(__name__)
INIT_LINES = 8


class WizardStockBookReport(models.TransientModel):
    _name = "wizard.stock.book.report"
    _description = "Wizard para generar reportes de libro de inventario"

    def _default_check_currency_system(self):
        is_system_currency_bs = self.env.company.currency_id.name == "VES"
        return is_system_currency_bs

    def _default_date_to(self):
        current_day = fields.Date.today()
        return current_day

    def _default_date_from(self):
        current_day = self._default_date_to()
        final_day_month = relativedelta(months=-1)
        increment_date = current_day + final_day_month
        return increment_date
    
    def _default_company_id(self):
        company_id = self.env.company.id
        return company_id

    date_from = fields.Date('Inventory at Date',
        help="Choose a date to get the inventory at that date",
        default=_default_date_from)
    
    date_to = fields.Date('Inventory at Date to',
        # help="Choose a date to get the inventory at that date",
        default=_default_date_to)
    
    company_id = fields.Many2one("res.company", default=_default_company_id)

    currency_system = fields.Boolean(string="Report in currency system", default=False)

    incoming_qty = fields.Float(default=0.0)
    
    def generate_report(self):
        return self.download_stock_book()

    def download_stock_book(self):
        self.ensure_one()
        url = "/web/download_stock_book?company_id=%s" % self.company_id.id
        return {"type": "ir.actions.act_url", "url": url, "target": "self"}
    
    def _get_move_direction_flags(self, move):
        """Determine incoming/outgoing direction on an Odoo 20 stock.move."""
        is_in = (
            bool(getattr(move, "is_in", False))
            or move.picking_code == "incoming"
            or (
                move.is_inventory
                and move.location_id.usage != "internal"
                and move.location_dest_id.usage == "internal"
            )
            or ("production_id" in move._fields and bool(move.production_id))
        )
        is_out = (not is_in) and (
            bool(getattr(move, "is_out", False))
            or move.picking_code == "outgoing"
            or (
                move.is_inventory
                and move.location_id.usage == "internal"
                and move.location_dest_id.usage != "internal"
            )
            or (
                "raw_material_production_id" in move._fields
                and bool(move.raw_material_production_id)
            )
        )
        return is_in, is_out

    def _get_move_qty_and_value(self, move):
        """Return non-negative (quantity, value) from an Odoo 20 stock.move."""
        qty = abs(move.quantity if move.quantity else move.product_uom_qty)
        val = abs(move.value) if "value" in move._fields and move.value else 0.0
        return qty, val

    def parse_stock_book_data(self):
        stock_book_lines = []
        stock_moves = self.search_stock_moves()

        if not stock_moves:
            return stock_book_lines

        product_movements = {}

        for move in stock_moves:
            is_in, is_out = self._get_move_direction_flags(move)
            if not is_in and not is_out:
                continue

            product_id = move.product_id.id
            qty, val = self._get_move_qty_and_value(move)

            if product_id not in product_movements:
                old_stock_data = self.get_old_stock_by_product(product_id)
                product_movements[product_id] = {
                    "incoming": 0.0,
                    "outgoing": 0.0,
                    "stock_move_id": move.id,
                    "withdraw": 0.0,
                    "incoming_total": 0.0,
                    "outgoing_total": 0.0,
                    "withdraw_total": 0.0,
                    "old_stock": old_stock_data["total_stock_qty"],
                    "self_consumption": 0.0,
                    "total_stock_qty_product": old_stock_data["total_stock_qty"],
                    "self_consumption_total": 0.0,
                    "total_stock_qty_product_bs": old_stock_data["old_stock_total"],
                    "old_stock_total": old_stock_data["old_stock_total"],
                }

            entry = product_movements[product_id]
            entry["stock_move_id"] = move.id

            if is_in:
                entry["incoming"] += qty
                entry["incoming_total"] += val
                entry["total_stock_qty_product"] += qty
                entry["total_stock_qty_product_bs"] += val
            elif is_out:
                entry["outgoing"] += -qty
                entry["outgoing_total"] += -val
                entry["total_stock_qty_product"] -= qty
                entry["total_stock_qty_product_bs"] -= val

            transfer_reason_code = (
                move.picking_id.transfer_reason_id.code
                if move.picking_id and "transfer_reason_id" in move.picking_id._fields
                and move.picking_id.transfer_reason_id
                else False
            )
            if transfer_reason_code == "donation":
                entry["withdraw"] += qty
                entry["withdraw_total"] += val
            elif transfer_reason_code == "self_consumption":
                entry["self_consumption"] += qty
                entry["self_consumption_total"] += val

        for product_id, movements in product_movements.items():
            stock_book_line = self._fields_stock_book_line(product_id, movements)
            stock_book_lines.append(stock_book_line)

        return stock_book_lines

    def get_old_stock_by_product(self, product_id):
        """Compute opening stock quantity and Bs value prior to date_from using Odoo 20 stock.move."""
        date_start = fields.Datetime.to_datetime(self.date_from)
        old_moves = self.env["stock.move"].search([
            ("company_id", "=", self.company_id.id),
            ("product_id", "=", product_id),
            ("date", "<", date_start),
            ("state", "=", "done"),
        ])

        total_stock_qty = 0.0
        old_stock_total = 0.0
        for move in old_moves:
            is_in, is_out = self._get_move_direction_flags(move)
            if not is_in and not is_out:
                continue
            qty, val = self._get_move_qty_and_value(move)
            if is_in:
                total_stock_qty += qty
                old_stock_total += val
            else:
                total_stock_qty -= qty
                old_stock_total -= val

        return {"total_stock_qty": total_stock_qty, "old_stock_total": old_stock_total}

    def search_stock_moves(self):
        """Search done stock moves within the report date range for the selected company."""
        domain = self._get_domain_stock_move()
        return self.env["stock.move"].search(domain, order="date asc, id asc")

    def search_valuation_layers(self):
        """Compatibility wrapper returning Odoo 20 valued stock.move records."""
        return self.search_stock_moves()

    def _get_domain_stock_move(self):
        date_start = fields.Datetime.to_datetime(self.date_from)
        date_end = fields.Datetime.to_datetime(self.date_to).replace(
            hour=23, minute=59, second=59
        )
        return [
            ("company_id", "=", self.company_id.id),
            ("date", ">=", date_start),
            ("date", "<=", date_end),
            ("state", "=", "done"),
        ]
    
    def _fields_stock_book_line(self,product_id,movements):
        
        return {
            "_id": movements["stock_move_id"],
            "description": self.env["product.product"].browse(product_id).name,
            "accounting_date": '',
            "old_stock": movements["old_stock"],
            "incoming_stock": movements["incoming"],
            "withdraw": movements["withdraw"] if movements["withdraw"]>0 else movements["withdraw"]*(-1),
            "outgoing_stock": movements["outgoing"] if movements["outgoing"]>0 else movements['outgoing']*(-1),
            "stock": movements["total_stock_qty_product"],
            "old_stock_bs": movements["old_stock_total"],
            "self_con": movements["self_consumption"] if movements["self_consumption"]>0 else movements['self_consumption']*(-1),
            "self_consumption_total": movements["self_consumption_total"] if movements["self_consumption_total"]>0 else movements['self_consumption_total']*(-1),
            "incoming_total": movements['incoming_total'],
            "outgoing_total": movements['outgoing_total'] if movements["outgoing_total"]>0 else movements['outgoing_total']*(-1),
            "total_stock_qty_product_bs": movements["total_stock_qty_product_bs"],
            "withdraw_total": movements['withdraw_total'] if movements["withdraw_total"]>0 else movements['withdraw_total']*(-1),
        }
    
    def stock_book_fields(self):
        return [
            {
                "name": "#",
                "field": "index",
            },
            {
                "name": "ITEM DE INVENTARIO",
                "field": "index",
            },
            {
                "name": "DESCRIPCIÓN",
                "field": "description",
                "size": 18,
            },
            {
                "name": "EXISTENCIA ANTERIOR", 
                "field": "old_stock", 
                "size": 10,
                "format":"number",
            },
             {
                "name": "ENTRADAS",
                "field": "incoming_stock",
                "size": 10,
                "format":"number",
            },
            {
                "name": "SALIDAS",
                "field": "outgoing_stock",
                "size": 10,
                "format":"number",
            },
            {
                "name": "RETIROS",
                "field": "withdraw",
                "size": 10,
                "format":"number",
            },
            {
                "name": "AUTO-CONSUMOS",
                "field": "self_con",
                "size": 10,
                "format":"number",
            },
            {
                "name": "EXISTENCIA", 
                "field": "stock",
                "size": 10,
                "format":"number",
            },
            {
                "name": "VALOR ANTERIOR EN BS",
                "field": "old_stock_bs",
                "size": 15,
                "format":"number"
            },
            {
                "name": "ENTRADAS",
                "field": "incoming_total",
                "format": "number",
                "size": 20,
                "format":"number",
            },
            {
                "name": "SALIDAS",
                "field": "outgoing_total",
                "format": "number",
                "size": 15,
                "format":"number",
            },
            {
                "name": "RETIROS",
                "field": "withdraw_total",
                "format": "number",
                "size": 15,
            },
            {
                "name": "AUTO-CONSUMOS",
                "field": "self_consumption_total",
                "format": "number",
                "size": 15,
            },
            {
                "name": "EXISTENCIA",
                "field": "total_stock_qty_product_bs",
                "format": "number",
                "size": 15,
            },
        ]
    
    def generate_stocks_book(self, company_id):
        self.company_id = company_id
        stock_book_lines = self.parse_stock_book_data()
        
        if not stock_book_lines:
            stock_book_lines = []
        file = BytesIO()

        workbook = xlsxwriter.Workbook(file, {"in_memory": True, "nan_inf_to_errors": True,  "calc_mode": "auto",})
        worksheet = workbook.add_worksheet()

        # cell formats
        cell_bold = workbook.add_format(
            {"bold": True, "text_wrap": True, "bottom": True}
        )
        merge_format = workbook.add_format(
            {"bold": 1, "font_name":"Arial", "font_size":7 ,"border": 1, "align": "center", "valign": "vcenter",}
        )
        cell_formats = {
            "number": workbook.add_format({"num_format": "#,##0.00"}),
            "percent": workbook.add_format({"num_format": "0.00%"}),
        }

        worksheet.merge_range(
            "D2:N2",
            f"REGISTRO DETALLADO DE ENTRADAS Y SALIDAS DE INVENTARIO DE MERCANCÍAS (PRODUCTOS TERMINADOS)",
            workbook.add_format({"border":0,"bold":True ,"center_across": True, "font_size": 12, "font_name":"Arial"}),
        )
        worksheet.merge_range(
            "A4:B4",
            (
                f"Razón Social:{self.company_id.name}"
            ),
            workbook.add_format({"border":0,"bold":True, "font_size": 10, "font_name":"Arial"}),
        )
        worksheet.merge_range(
            "A5:B5",
            (
                f"RIF:{self.company_id.vat}"
            ),
            workbook.add_format({"border":0,"bold":True,"font_size": 10, "font_name":"Arial"}),
        )

        worksheet.merge_range("K4:L4", "Fecha Inicio", workbook.add_format({"border":0,"bold":True ,"center_across":True , "font_size": 10, "font_name":"Arial"}),)

        worksheet.merge_range("K5:L5", f"{self.date_from}", workbook.add_format({"border":0,"center_across":True , "font_size": 10, "font_name":"Arial"}),)

        worksheet.write("M4", "Fecha Fin", workbook.add_format({"border":0,"bold":True ,"center_across":True , "font_size": 10, "font_name":"Arial"}),)

        worksheet.write("M5", f"{self.date_to}", workbook.add_format({"border":0,"center_across":True , "font_size": 10, "font_name":"Arial"}),)


        worksheet.merge_range(
            "D7:I7",
            f"UNIDADES DEL MES",
            workbook.add_format({"border":1, "center_across": True, "font_size": 8, "font_name":"Arial"}),
        )

        worksheet.merge_range(
            "J7:O7",
            f"BOLÍVAR DEL MES",
            workbook.add_format({"border":1, "center_across": True, "font_size": 8, "font_name":"Arial"}),
        )
        

        name_columns = self.stock_book_fields()
        total_idx = 0

        for index, field in enumerate(name_columns):
            worksheet.set_column(index, index, len(field.get("name")) + 2)
            
            worksheet.write(7, index, field.get("name"), merge_format)

            for index_line, line in enumerate(stock_book_lines):
                total_idx = (8 + index_line) + 1

                if field["field"] == "index":
                    worksheet.write(INIT_LINES + index_line, index, index_line + 1)
                else:
                    cell_format = cell_formats.get(field.get("format"), workbook.add_format())
                    worksheet.write(
                        INIT_LINES + index_line, index, line.get(field["field"]), cell_format
                    )

            # Sumatoria Final
            if field.get("format") == "number":
                col = utility.xl_col_to_name(index)
                sum_format = workbook.add_format({
                    "bold": 1,
                    "font_size": 7,
                    "border": 1,
                    "valign": "vcenter",
                    "fg_color": "silver",
                    "num_format": "#,##0.00", 
                })
                worksheet.write_formula(
                    total_idx, index, f"=SUM({col}9:{col}{total_idx})", sum_format
                )

        workbook.close()
        return file.getvalue()
    
    