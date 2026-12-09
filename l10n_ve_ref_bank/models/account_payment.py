from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError

import logging

_logger = logging.getLogger(__name__)


class AccountPayment(models.Model):
    _inherit = "account.payment"

    def action_post(self):
        res = super().action_post()
        for payment in self:
            if payment.company_id.ref_required and payment.journal_id.ref_length_required > 0:
                payment.validate_bank_payment_reference_length()
                found_pay = self.env["account.payment"].search(
                    [
                        ("id", "!=", payment.id),
                        ("memo", "=", payment.memo),
                        ("company_id", "=", payment.company_id.id),
                        ("move_id.state", "=", "posted"),
                        ("journal_id.type", "=", "bank"),
                    ]
                )
                if found_pay:
                    raise ValidationError(
                        _("A payment already exists with the same reference (memo)")
                    )

        return res

    def validate_bank_payment_reference_length(self):
        for payment in self:
            if (
                payment.journal_id.ref_length_required > 0
                and payment.journal_id.type == "bank"
            ):
                memo_val = (payment.memo or "").strip()
                if len(memo_val) != payment.journal_id.ref_length_required:
                    raise ValidationError(
                        _(
                            f"No cumple con la condición de longitud bancaria de { payment.journal_id.ref_length_required} caracteres en el campo memo"
                        )
                    )
