import logging

from dateutil.relativedelta import relativedelta

from odoo import _, api, exceptions, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import float_is_zero

_logger = logging.getLogger(__name__)


class AccountFiscalyearClosingConfig(models.Model):
    _inherit = "account.fiscalyear.closing.config"

    l_map = fields.Boolean(string="Load Accounts")
    
    @api.onchange("l_map")
    def onchange_l_map(self):
        accounts = (
            self.env["account.account"]
            .sudo()
            .search(
                [
                    (
                        "account_type",
                        "in",
                        [
                            "income",
                            "expense",
                            "income_other",
                            "expense_depreciation",
                            "expense_direct_cost",
                        ],
                    ),
                    ("company_ids", "in", [self.env.company.id, False]),
                ]
            )
        )

        config_a = (
            self.env["account.account"]
            .sudo()
            .search(
                [
                    ("account_type", "=", "equity_unaffected"),
                    ("company_ids", "in", [self.env.company.id, False]),
                ],
                limit=1,
            )
        )  # esta es la de destino siempre es la misma preguntar cual es
        maps = []
        cont = 1
        if self.l_map:
            # sync
            for a in accounts:
                if len(a.code):
                    vals = {
                        "name": a.name,
                        "src_accounts": a.code,
                        "dest_account_id": config_a.id,
                        "fyc_config_id": self.id,
                    }
                    cont += 1
                    maps.append((0, 0, vals))
            if len(maps) > 0:
                # self.update({'mapping_ids':maps})
                return {"value": {"mapping_ids": maps}}
        else:
            return {"value": {"mapping_ids": [(5, 0, 0)]}}


    def move_prepare(self, move_lines, rate=0):
        self.ensure_one()
        description = self.name
        journal_id = self.journal_id.id
        return {
            "ref": description,
            "date": self.date,
            "fyc_id": self.fyc_id.id,
            "closing_type": self.move_type,
            "journal_id": journal_id,
            "line_ids": [(0, 0, m) for m in move_lines],
            "foreign_rate": rate,  # Aqui va la informacion la tasa de las lineas
        }

    def _mapping_move_lines_get(self, src, account_map):
        move_lines = []
        dest_totals = {}
        rate = 1.0

        dest = account_map.dest_account_id
        dest_totals.setdefault(dest, 0)
        # aqui filtrar si viene src usar solo esa
        if not src:
            src_accounts = self.env["account.account"].search(
                [
                    ("company_ids", "in", [self.fyc_id.company_id.id, False]),
                    ("code", "=ilike", account_map.src_accounts),
                ],
                order="code ASC",
            )
        else:
            src_accounts = (
                self.env["account.account"]
                .sudo()
                .search(
                    [
                        ("company_ids", "in", [self.fyc_id.company_id.id, False]),
                        ("code", "=ilike", src),
                    ]
                )
            )
        for account in src_accounts:
            closing_type = self.closing_type_get(account)
            balance = False
            if closing_type == "balance":
                # Get all lines
                lines = account_map.account_lines_get(account)

                balance, move_line, rate = account_map.move_line_prepare(account, lines)
                if move_line:
                    move_lines.append(move_line)
            elif closing_type == "unreconciled":
                continue
            else:
                # Account type has unsupported closing method
                continue
            if dest and balance:
                dest_totals[dest] -= balance
        # Add destination move lines, if any
        for account_map in self.mapping_ids.filtered("dest_account_id"):
            dest = account_map.dest_account_id
            balance = dest_totals.get(dest, 0)
            if not balance:
                continue
            dest_totals[dest] = 0
            move_line = account_map.dest_move_line_prepare(dest, balance)
            if move_line:
                move_lines.append(move_line)
        return move_lines, float(rate)


class AccountFiscalyearClosing(models.Model):
    _inherit = "account.fiscalyear.closing"

    def draft_moves_check(self):
        for closing in self:
            draft_moves = self.env["account.move"].search(
                [
                    ("company_id", "=", closing.company_id.id),
                    ("state", "=", "draft"),
                    ("date", ">=", closing.date_start),
                    ("date", "<=", closing.date_end),
                ]
            )
            if draft_moves:
                msg = _("Se encontraron uno o más movimientos sin asentar: \n")
                for move in draft_moves:
                    msg += "ID: %s, Date: %s, Number: %s, Ref: %s\n" % (
                        move.id,
                        move.date,
                        move.name,
                        move.ref,
                    )
                raise ValidationError(msg)
        return True

    def button_post(self):
        for closing in self:
            closing.move_ids.action_post()
        return super().button_post()

    # Todo el registro de las cuentas esta en esta funcion
    def calculate(self):
        dest_account = (
            self.env["account.account"]
            .sudo()
            .search(
                [
                    ("account_type", "=", "equity_unaffected"),
                    ("company_ids", "in", [self.company_id.id, False]),
                ],
                limit=1,
            )
        )
        currencies = {
            "bsd_id": self.env.ref("base.VES"),
            "foreign_currency": self.env.company.foreign_currency_id,
        }

        for closing in self:
            # Perform checks, raise exception if check fails
            if closing.check_draft_moves:
                closing.draft_moves_check()

            for config in closing.move_config_ids.filtered("enabled"):
                balances = self._get_balances(config)
                self._create_closing_moves(config, balances, dest_account, currencies)

        return True

    def _get_balances(self, config):
        src_accounts = self.env["account.account"].search(
            [
                ("company_ids", "in", [self.company_id.id, False]),
                ("code", "in", config.mapping_ids.mapped("src_accounts")),
            ],
            order="code ASC",
        )

        domain = [
            ("company_id", "=", self.company_id.id),
            ("account_id", "in", src_accounts.ids),
            ("date", ">=", self.date_start),
            ("date", "<=", self.date_end),
            ("move_id.state", "!=", "cancel"),
        ]

        groups = self.env["account.move.line"]._read_group(
            domain=domain,
            groupby=["account_id"],
            aggregates=["balance:sum", "foreign_balance:sum"],
        )
        return [
            {
                "account_id": (acc.id, acc.display_name) if acc else False,
                "balance": balance,
                "foreign_balance": foreign_balance,
            }
            for acc, balance, foreign_balance in groups
        ]

    def _create_closing_moves(self, config, balances, dest_account, currencies):
        vals = []

        for balance_dict in balances:
            balance = balance_dict.get("balance", 0)
            foreign_balance = balance_dict.get("foreign_balance", 0)
            if balance == 0 and foreign_balance == 0:
                continue

            if balance != 0 and foreign_balance == 0:
                # Cuentas con saldo solo en moneda funcional (ej. diferencial cambiario)
                rate = 1.0
                inverse_rate = 1.0
                line_extra = {
                    "not_foreign_recalculate": True,
                    "foreign_debit": 0.0,
                    "foreign_credit": 0.0,
                }
                dest_extra = dict(line_extra)
            elif balance == 0 and foreign_balance != 0:
                # Cuentas con saldo solo en moneda alterna
                rate = 1.0
                inverse_rate = 1.0
                line_extra = {
                    "not_foreign_recalculate": True,
                    "foreign_debit": abs(foreign_balance) if foreign_balance < 0 else 0.0,
                    "foreign_credit": foreign_balance if foreign_balance > 0 else 0.0,
                }
                dest_extra = {
                    "not_foreign_recalculate": True,
                    "foreign_debit": foreign_balance if foreign_balance > 0 else 0.0,
                    "foreign_credit": abs(foreign_balance) if foreign_balance < 0 else 0.0,
                }
            else:
                rate = abs(
                    foreign_balance / balance
                    if currencies["bsd_id"] == currencies["foreign_currency"]
                    else balance / foreign_balance
                )
                inverse_rate = (
                    rate if currencies["bsd_id"] == currencies["foreign_currency"] else (1 / rate if rate else 1.0)
                )
                line_extra = {}
                dest_extra = {}

            vals.append(
                {
                    "ref": config.name,
                    "date": config.date,
                    "fyc_id": self.id,
                    "closing_type": config.move_type,
                    "journal_id": config.journal_id.id,
                    "manually_set_rate": True,
                    "foreign_rate": rate,
                    "foreign_inverse_rate": inverse_rate,
                    "line_ids": [
                        (
                            0,
                            0,
                            {
                                "account_id": balance_dict["account_id"][0],
                                "balance": -balance,
                                "name": config.name,
                                "date": config.date,
                                **line_extra,
                            },
                        ),
                        (
                            0,
                            0,
                            {
                                "account_id": dest_account.id,
                                "balance": balance,
                                "name": _("Result"),
                                "date": config.date,
                                **dest_extra,
                            },
                        ),
                    ],
                }
            )
        self.env["account.move"].create(vals)


class AccountFiscalyearClosingMapping(models.Model):
    _inherit = "account.fiscalyear.closing.mapping"

    def move_line_prepare(self, account, account_lines, partner_id=False):
        self.ensure_one()
        move_line = {}
        balance = 0
        precision = self.env["decimal.precision"].precision_get("Account")
        description = self.name or account.name
        date = self.fyc_config_id.fyc_id.date_end
        rate = 1.0
        bsd_id = self.env.ref("base.VES").id
        if self.fyc_config_id.move_type == "opening":
            date = self.fyc_config_id.fyc_id.date_opening
        if account_lines:
            debits = sum(account_lines.mapped("debit"))
            credits = sum(account_lines.mapped("credit"))
            foreign_debits = sum(account_lines.mapped("foreign_debit"))
            foreign_credits = sum(account_lines.mapped("foreign_credit"))

            balance = debits - credits
            foreign_balance = foreign_debits - foreign_credits
            # balance = sum(account_lines.mapped("debit")) - sum(account_lines.mapped("credit"))

            # foreign_balance = sum(account_lines.mapped("foreign_debit")) - sum(
            #     account_lines.mapped("foreign_credit")
            # )
            foreign_currency = account_lines[0].foreign_currency_id
            if not float_is_zero(balance, precision_digits=precision):
                if not float_is_zero(foreign_balance, precision_digits=precision):
                    rate = (
                        foreign_balance / balance
                        if balance > foreign_balance
                        else balance / foreign_balance
                    )
                else:
                    rate = 1.0
                # for line in account_lines:
                # _logger.warning("NO ENTIENDO")
                #
                # line.move_id.write(
                #     {
                #         "manually_set_rate": True,
                #         "foreign_inverse_rate": rate
                #         if bsd_id == foreign_currency.id
                #         else 1 / rate,
                #         "foreign_rate": rate,
                #     }
                # )
                move_line = {
                    "account_id": account.id,
                    "debit": balance < 0 and -balance,
                    "credit": balance > 0 and balance,
                    "name": description,
                    "date": date,
                    "partner_id": partner_id,
                    "foreign_rate": rate,
                    "foreign_inverse_rate": (rate if bsd_id == foreign_currency.id else (1 / rate if rate else 1.0)),
                }
            else:
                balance = 0
        return balance, move_line, float(abs(rate))

    def account_lines_get(self, account):
        self.ensure_one()
        start = self.fyc_config_id.fyc_id.date_start
        end = self.fyc_config_id.fyc_id.date_end
        company_id = self.fyc_config_id.fyc_id.company_id.id
        domain = [
            ("company_id", "=", company_id),
            ("account_id", "=", account.id),
            ("date", ">=", start),
            ("date", "<=", end),
            ("move_id.state", "!=", "cancel"),
        ]
        groups = self.env["account.move.line"]._read_group(
            domain=domain,
            groupby=["account_id"],
            aggregates=[
                "debit:sum",
                "credit:sum",
                "foreign_debit:sum",
                "foreign_credit:sum",
            ],
        )
        return [
            {
                "account_id": (acc.id, acc.display_name) if acc else False,
                "debit": debit,
                "credit": credit,
                "foreign_debit": foreign_debit,
                "foreign_credit": foreign_credit,
            }
            for acc, debit, credit, foreign_debit, foreign_credit in groups
        ]

    def account_partners_get(self, account):
        self.ensure_one()
        start = self.fyc_config_id.fyc_id.date_start
        end = self.fyc_config_id.fyc_id.date_end
        company_id = self.fyc_config_id.fyc_id.company_id.id
        groups = self.env["account.move.line"]._read_group(
            [
                ("company_id", "=", company_id),
                ("account_id", "=", account.id),
                ("date", ">=", start),
                ("date", "<=", end),
            ],
            groupby=["partner_id"],
            aggregates=["credit:sum", "debit:sum"],
        )
        return [
            {
                "partner_id": (partner.id, partner.display_name) if partner else False,
                "credit": credit,
                "debit": debit,
            }
            for partner, credit, debit in groups
        ]
