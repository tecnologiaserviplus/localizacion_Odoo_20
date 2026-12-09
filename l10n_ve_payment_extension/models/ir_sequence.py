from odoo import models, _
from odoo.exceptions import ValidationError


RETENTION_SEQUENCE_CODES = {
    "retention.iva.control.number": "iva",
    "retention.islr.control.number": "islr",
    "retention.municipal.control.number": "municipal",
}


class IrSequence(models.Model):
    _inherit = "ir.sequence"

    def write(self, vals):
        if (
            ("number_next" in vals or "number_next_actual" in vals)
            and not self.env.context.get("skip_retention_sequence_check")
        ):
            new_next = vals.get("number_next_actual", vals.get("number_next"))
            Retention = self.env["account.retention"]
            for seq in self:
                type_retention = RETENTION_SEQUENCE_CODES.get(seq.code)
                if not type_retention or new_next is None:
                    continue
                company_id = seq.company_id.id if seq.company_id else self.env.company.id
                active_retentions = Retention.search(
                    [
                        ("company_id", "=", company_id),
                        ("type", "=", "in_invoice"),
                        ("type_retention", "=", type_retention),
                        ("state", "!=", "cancel"),
                        ("number", "!=", False),
                    ]
                )
                active_nums = {
                    int(r.number[6:])
                    for r in active_retentions
                    if r.number and len(r.number) > 6 and r.number[6:].isdigit()
                }
                if not active_nums:
                    continue
                max_active = max(active_nums)
                if new_next in active_nums:
                    raise ValidationError(
                        _(
                            "El correlativo %s ya está asignado a una retención activa (%s) en estado Emitido o Borrador. "
                            "Solo puede reutilizar un correlativo si el comprobante anterior se encuentra Anulado."
                        )
                        % (new_next, type_retention.upper())
                    )
                if new_next > max_active + 1:
                    raise ValidationError(
                        _(
                            "No puede establecer el próximo número en %s porque generaría un hueco en los correlativos de %s. "
                            "El próximo correlativo máximo permitido es %s."
                        )
                        % (new_next, type_retention.upper(), max_active + 1)
                    )
        return super().write(vals)
