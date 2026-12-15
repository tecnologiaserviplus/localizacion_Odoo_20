from odoo import Command, _, api, fields, models
from odoo.exceptions import UserError, ValidationError
from odoo.tools.float_utils import float_round


CONTRIBUTION_LABELS = {
    "timbre_fiscal": "Retención Timbre Fiscal",
    "crs": "Aporte Responsabilidad Social (CRS)",
}


class AccountPublicContribution(models.Model):
    _name = "account.public.contribution"
    _description = "Comprobante de Timbre Fiscal / Responsabilidad Social (CRS)"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "date_accounting desc, id desc"

    name = fields.Char(
        string="Referencia",
        compute="_compute_name",
        store=True,
    )
    contribution_type = fields.Selection(
        selection=[
            ("timbre_fiscal", "Timbre Fiscal (1x1000)"),
            ("crs", "Responsabilidad Social (CRS)"),
        ],
        string="Tipo de Comprobante",
        required=True,
        default="timbre_fiscal",
        tracking=True,
    )
    state = fields.Selection(
        selection=[
            ("draft", "Borrador"),
            ("emitted", "Emitido"),
            ("cancel", "Anulado"),
        ],
        string="Estado",
        default="draft",
        required=True,
        tracking=True,
        copy=False,
    )
    partner_id = fields.Many2one(
        comodel_name="res.partner",
        string="Razón Social",
        required=True,
        tracking=True,
        domain="['|', ('company_id', '=', False), ('company_id', '=', company_id)]",
    )
    number = fields.Char(
        string="Nro de Comprobante",
        required=True,
        copy=False,
        tracking=True,
    )
    date = fields.Date(
        string="Fecha de Comprobante",
        required=True,
        default=fields.Date.context_today,
        tracking=True,
    )
    date_accounting = fields.Date(
        string="Fecha Contable",
        required=True,
        default=fields.Date.context_today,
        tracking=True,
    )
    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Empresa",
        required=True,
        default=lambda self: self.env.company,
    )
    currency_id = fields.Many2one(
        comodel_name="res.currency",
        string="Moneda",
        related="company_id.currency_id",
        store=True,
        readonly=True,
    )
    foreign_currency_id = fields.Many2one(
        comodel_name="res.currency",
        string="Moneda Alterna",
        related="company_id.foreign_currency_id",
        store=True,
        readonly=True,
    )
    line_ids = fields.One2many(
        comodel_name="account.public.contribution.line",
        inverse_name="contribution_id",
        string="Líneas del Comprobante",
        copy=True,
    )
    move_id = fields.Many2one(
        comodel_name="account.move",
        string="Asiento Contable",
        readonly=True,
        copy=False,
    )
    notes = fields.Text(string="Observaciones")

    total_base_amount = fields.Monetary(
        string="Total Base Imponible",
        currency_field="currency_id",
        compute="_compute_totals",
        store=True,
    )
    total_retention_amount = fields.Monetary(
        string="Total Retenido",
        currency_field="currency_id",
        compute="_compute_totals",
        store=True,
    )
    foreign_total_base_amount = fields.Monetary(
        string="Total Base (Ref. Divisa)",
        currency_field="foreign_currency_id",
        compute="_compute_totals",
        store=True,
    )
    foreign_total_retention_amount = fields.Monetary(
        string="Total Retenido (Ref. Divisa)",
        currency_field="foreign_currency_id",
        compute="_compute_totals",
        store=True,
    )

    @api.depends("number", "contribution_type")
    def _compute_name(self):
        for rec in self:
            if rec.number:
                rec.name = rec.number
            else:
                rec.name = _("Borrador")

    @api.depends(
        "line_ids.base_amount",
        "line_ids.retention_amount",
        "line_ids.foreign_base_amount",
        "line_ids.foreign_retention_amount",
    )
    def _compute_totals(self):
        for rec in self:
            rec.total_base_amount = sum(rec.line_ids.mapped("base_amount"))
            rec.total_retention_amount = sum(rec.line_ids.mapped("retention_amount"))
            rec.foreign_total_base_amount = sum(rec.line_ids.mapped("foreign_base_amount"))
            rec.foreign_total_retention_amount = sum(rec.line_ids.mapped("foreign_retention_amount"))

    def _get_accounting_config(self):
        self.ensure_one()
        company = self.company_id
        journal = company.public_contribution_journal_id
        if not journal:
            raise UserError(
                _(
                    "Debe configurar el 'Diario de Timbre Fiscal y CRS' en "
                    "Ajustes → Localización Venezuela antes de aprobar este comprobante."
                )
            )
        if self.contribution_type == "timbre_fiscal":
            account = company.timbre_fiscal_account_id
            if not account:
                raise UserError(
                    _(
                        "Debe configurar la 'Cuenta de Gasto Timbre Fiscal' en "
                        "Ajustes → Localización Venezuela antes de aprobar."
                    )
                )
        else:
            account = company.crs_account_id
            if not account:
                raise UserError(
                    _(
                        "Debe configurar la 'Cuenta de Gasto Responsabilidad Social (CRS)' en "
                        "Ajustes → Localización Venezuela antes de aprobar."
                    )
                )
        return journal, account

    def _validate_before_post(self):
        self.ensure_one()
        if self.state != "draft":
            raise UserError(_("Solo se pueden aprobar comprobantes en estado Borrador."))
        if not self.number or not self.number.strip():
            raise UserError(_("Debe indicar el Nro de Comprobante antes de aprobar."))
        if not self.line_ids:
            raise UserError(_("Debe agregar al menos una factura antes de aprobar."))

        duplicate = self.search(
            [
                ("id", "!=", self.id),
                ("company_id", "=", self.company_id.id),
                ("partner_id", "=", self.partner_id.id),
                ("contribution_type", "=", self.contribution_type),
                ("number", "=", self.number.strip()),
                ("state", "=", "emitted"),
            ],
            limit=1,
        )
        if duplicate:
            raise ValidationError(
                _(
                    "Ya existe un comprobante emitido con el número '%s' para el cliente %s."
                )
                % (self.number.strip(), self.partner_id.name)
            )

        for line in self.line_ids:
            inv = line.move_id
            if not inv:
                raise UserError(_("Todas las líneas deben tener una factura asociada."))
            if inv.state != "posted":
                raise UserError(_("La factura %s debe estar publicada.") % inv.name)
            if inv.partner_id != self.partner_id:
                raise UserError(
                    _("La factura %s no pertenece al cliente %s.")
                    % (inv.name, self.partner_id.name)
                )
            if line.retention_amount <= 0:
                raise UserError(
                    _("El monto retenido para la factura %s debe ser mayor a cero.") % inv.name
                )
            inv_residual_company = abs(inv.amount_residual_signed)
            if line.retention_amount > inv_residual_company + 0.05:
                raise UserError(
                    _(
                        "El monto retenido (%.2f %s) supera el saldo pendiente de la factura %s (%.2f %s)."
                    )
                    % (
                        line.retention_amount,
                        self.currency_id.symbol or "",
                        inv.name,
                        inv_residual_company,
                        self.currency_id.symbol or "",
                    )
                )

    def action_post(self):
        for rec in self:
            rec._validate_before_post()
            journal, expense_account = rec._get_accounting_config()
            label = CONTRIBUTION_LABELS.get(rec.contribution_type, "Aporte")
            company_currency = rec.company_id.currency_id

            move_lines = []
            reconcile_pairs = []

            for line in rec.line_ids:
                inv = line.move_id
                inv_rec_line = inv.sudo().line_ids.filtered(
                    lambda l: l.account_id.account_type == "asset_receivable" and not l.reconciled
                )[:1]
                if not inv_rec_line:
                    inv_rec_line = inv.sudo().line_ids.filtered(
                        lambda l: l.account_id.account_type == "asset_receivable"
                    )[:1]
                receivable_account = (
                    inv_rec_line.account_id
                    if inv_rec_line
                    else rec.partner_id.with_company(rec.company_id).property_account_receivable_id
                )
                if not receivable_account:
                    raise UserError(
                        _("No se encontró una Cuenta por Cobrar para el cliente %s.")
                        % rec.partner_id.name
                    )

                amount_company = float_round(
                    line.retention_amount,
                    precision_digits=company_currency.decimal_places,
                )
                line_label = f"{label} Comp. {rec.number.strip()} - {inv.name}"

                is_foreign_inv = inv.currency_id and inv.currency_id != company_currency
                if is_foreign_inv:
                    rate = (
                        inv.foreign_rate
                        if ("foreign_rate" in inv._fields and inv.foreign_rate and inv.foreign_rate > 0)
                        else 0.0
                    )
                    if rate:
                        amount_inv_curr = float_round(
                            amount_company / rate,
                            precision_digits=inv.currency_id.decimal_places,
                        )
                    else:
                        amount_inv_curr = company_currency._convert(
                            amount_company,
                            inv.currency_id,
                            rec.company_id,
                            rec.date_accounting,
                        )
                    debit_vals = {
                        "account_id": expense_account.id,
                        "partner_id": rec.partner_id.id,
                        "name": line_label,
                        "debit": amount_company,
                        "credit": 0.0,
                        "currency_id": inv.currency_id.id,
                        "amount_currency": amount_inv_curr,
                    }
                    credit_vals = {
                        "account_id": receivable_account.id,
                        "partner_id": rec.partner_id.id,
                        "name": line_label,
                        "debit": 0.0,
                        "credit": amount_company,
                        "currency_id": inv.currency_id.id,
                        "amount_currency": -amount_inv_curr,
                    }
                else:
                    debit_vals = {
                        "account_id": expense_account.id,
                        "partner_id": rec.partner_id.id,
                        "name": line_label,
                        "debit": amount_company,
                        "credit": 0.0,
                    }
                    credit_vals = {
                        "account_id": receivable_account.id,
                        "partner_id": rec.partner_id.id,
                        "name": line_label,
                        "debit": 0.0,
                        "credit": amount_company,
                    }

                move_lines.append(Command.create(debit_vals))
                move_lines.append(Command.create(credit_vals))
                reconcile_pairs.append((inv_rec_line, receivable_account.id, line_label))

            move_vals = {
                "move_type": "entry",
                "journal_id": journal.id,
                "date": rec.date_accounting,
                "ref": f"{label} N° {rec.number.strip()}",
                "company_id": rec.company_id.id,
                "line_ids": move_lines,
            }

            move = self.env["account.move"].sudo().with_company(rec.company_id).create(move_vals)
            move.action_post()

            used_entry_line_ids = set()
            for inv_rec_line, rec_account_id, line_label in reconcile_pairs:
                if not inv_rec_line or inv_rec_line.reconciled:
                    continue
                entry_credit_line = move.line_ids.filtered(
                    lambda l: (
                        l.id not in used_entry_line_ids
                        and l.account_id.id == rec_account_id
                        and l.credit > 0
                        and l.name == line_label
                        and not l.reconciled
                    )
                )[:1]
                if entry_credit_line:
                    used_entry_line_ids.add(entry_credit_line.id)
                    (inv_rec_line + entry_credit_line).reconcile()

            rec.write(
                {
                    "move_id": move.id,
                    "state": "emitted",
                    "name": rec.number.strip(),
                }
            )
        return True

    def action_cancel(self):
        for rec in self:
            if rec.state == "cancel":
                continue
            if rec.move_id:
                move_sudo = rec.move_id.sudo()
                move_sudo.line_ids.remove_move_reconcile()
                if move_sudo.state == "posted":
                    move_sudo.button_draft()
                if move_sudo.state == "draft":
                    move_sudo.button_cancel()
            rec.state = "cancel"
        return True

    def action_draft(self):
        for rec in self:
            if rec.state != "cancel":
                raise UserError(_("Solo se pueden restablecer a borrador comprobantes anulados."))
            rec.write({"state": "draft", "move_id": False})
        return True

    def action_open_move(self):
        self.ensure_one()
        if not self.move_id:
            return False
        return {
            "type": "ir.actions.act_window",
            "name": _("Asiento Contable"),
            "res_model": "account.move",
            "res_id": self.move_id.id,
            "view_mode": "form",
        }

    def unlink(self):
        for rec in self:
            if rec.state == "emitted":
                raise ValidationError(
                    _(
                        "No se puede eliminar un comprobante emitido. "
                        "Debe anularlo primero para reversar y desconciliar su asiento."
                    )
                )
        return super().unlink()


class AccountPublicContributionLine(models.Model):
    _name = "account.public.contribution.line"
    _description = "Línea de Comprobante de Timbre Fiscal / CRS"

    contribution_id = fields.Many2one(
        comodel_name="account.public.contribution",
        string="Comprobante",
        required=True,
        ondelete="cascade",
    )
    company_id = fields.Many2one(
        related="contribution_id.company_id",
        store=True,
        readonly=True,
    )
    partner_id = fields.Many2one(
        related="contribution_id.partner_id",
        store=True,
        readonly=True,
    )
    contribution_type = fields.Selection(
        related="contribution_id.contribution_type",
        store=True,
        readonly=True,
    )
    state = fields.Selection(
        related="contribution_id.state",
        store=True,
        readonly=True,
    )
    currency_id = fields.Many2one(
        related="contribution_id.currency_id",
        store=True,
        readonly=True,
    )
    foreign_currency_id = fields.Many2one(
        related="contribution_id.foreign_currency_id",
        store=True,
        readonly=True,
    )
    move_id = fields.Many2one(
        comodel_name="account.move",
        string="Factura",
        required=True,
        domain="[('partner_id', '=', partner_id), ('move_type', 'in', ('out_invoice', 'out_refund')), ('state', '=', 'posted'), ('amount_residual', '>', 0), ('company_id', '=', company_id)]",
    )
    invoice_date = fields.Date(
        string="Fecha Factura",
        related="move_id.invoice_date",
        readonly=True,
    )
    invoice_total = fields.Monetary(
        string="Total Facturado",
        currency_field="currency_id",
        compute="_compute_invoice_amounts",
        store=True,
    )
    base_amount = fields.Monetary(
        string="Base Imponible",
        currency_field="currency_id",
        compute="_compute_invoice_amounts",
        store=True,
        readonly=False,
    )
    rate_percent = fields.Float(
        string="Alícuota (%)",
        digits=(16, 4),
        compute="_compute_default_rate",
        store=True,
        readonly=False,
    )
    retention_amount = fields.Monetary(
        string="Monto Retenido",
        currency_field="currency_id",
        compute="_compute_retention_amount",
        store=True,
        readonly=False,
    )
    foreign_base_amount = fields.Monetary(
        string="Base (Ref. Divisa)",
        currency_field="foreign_currency_id",
        compute="_compute_foreign_amounts",
        store=True,
    )
    foreign_retention_amount = fields.Monetary(
        string="Retenido (Ref. Divisa)",
        currency_field="foreign_currency_id",
        compute="_compute_foreign_amounts",
        store=True,
    )

    @api.depends("contribution_type", "company_id")
    def _compute_default_rate(self):
        for line in self:
            if line.rate_percent:
                continue
            company = line.company_id or self.env.company
            if line.contribution_type == "timbre_fiscal":
                line.rate_percent = company.timbre_fiscal_rate or 0.10
            else:
                line.rate_percent = company.crs_rate or 3.00

    @api.depends("move_id")
    def _compute_invoice_amounts(self):
        for line in self:
            inv = line.move_id
            if not inv:
                line.invoice_total = 0.0
                line.base_amount = 0.0
                continue
            company_curr = line.company_id.currency_id
            if inv.currency_id == company_curr:
                line.invoice_total = abs(inv.amount_total)
                line.base_amount = abs(inv.amount_untaxed)
            else:
                line.invoice_total = abs(inv.amount_total_signed)
                line.base_amount = abs(inv.amount_untaxed_signed)

    @api.depends("base_amount", "rate_percent")
    def _compute_retention_amount(self):
        for line in self:
            precision = line.currency_id.decimal_places if line.currency_id else 2
            line.retention_amount = float_round(
                (line.base_amount or 0.0) * ((line.rate_percent or 0.0) / 100.0),
                precision_digits=precision,
            )

    @api.depends("base_amount", "retention_amount", "move_id", "contribution_id.date_accounting")
    def _compute_foreign_amounts(self):
        for line in self:
            f_curr = line.foreign_currency_id
            c_curr = line.currency_id
            if not f_curr or not c_curr or f_curr == c_curr:
                line.foreign_base_amount = line.base_amount
                line.foreign_retention_amount = line.retention_amount
                continue
            inv = line.move_id
            rate = (
                inv.foreign_rate
                if (inv and "foreign_rate" in inv._fields and inv.foreign_rate and inv.foreign_rate > 0)
                else 0.0
            )
            if rate:
                line.foreign_base_amount = float_round(
                    (line.base_amount or 0.0) / rate,
                    precision_digits=f_curr.decimal_places,
                )
                line.foreign_retention_amount = float_round(
                    (line.retention_amount or 0.0) / rate,
                    precision_digits=f_curr.decimal_places,
                )
            else:
                ref_date = line.contribution_id.date_accounting or fields.Date.context_today(line)
                line.foreign_base_amount = c_curr._convert(
                    line.base_amount or 0.0, f_curr, line.company_id, ref_date
                )
                line.foreign_retention_amount = c_curr._convert(
                    line.retention_amount or 0.0, f_curr, line.company_id, ref_date
                )
