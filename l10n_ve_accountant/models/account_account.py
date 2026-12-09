from odoo import models


class AccountAccount(models.Model):
    _inherit = "account.account"

    def _create_default_journals(self):
        if self.env.context.get("import_file"):
            return
        return super()._create_default_journals()
