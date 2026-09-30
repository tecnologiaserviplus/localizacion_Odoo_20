
ERROR
2026-09-30 19:02:01,704 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:02:02,200 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-09-30 19:02:10,563 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:02:11,216 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-09-30 19:02:18,983 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:02:19,687 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: Error in the API response: Error en la petición 
None 

2026-09-30 19:03:04,141 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_accountant.tests.test_foreign_balance: ERROR: TestForeignBalance.test_invoice_multiple_payment_terms_residue
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_foreign_balance.py", line 947, in test_invoice_multiple_payment_terms_residue
    invoice.with_context(move_action_post_alert=True).action_post()
  File "/home/odoo/src/odoo/addons/pos_sale/models/account_move.py", line 24, in action_post
    res = super().action_post()
          ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_donation/models/account_move.py", line 53, in action_post
    res = super().action_post()
          ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_move.py", line 223, in action_post
    res = super().action_post()
          ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 128, in action_post
    raise ValidationError(_("Add a tax to each product line. You cannot confirm the invoice if any product line is missing a tax."))
odoo.exceptions.ValidationError: Add a tax to each product line. You cannot confirm the invoice if any product line is missing a tax.
 

2026-09-30 19:03:04,974 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_accountant.tests.test_foreign_balance: ERROR: TestForeignBalance.test_invoice_pricelist_vef_two_products
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_foreign_balance.py", line 813, in test_invoice_pricelist_vef_two_products
    invoice.with_context(move_action_post_alert=True).action_post()
  File "/home/odoo/src/odoo/addons/pos_sale/models/account_move.py", line 24, in action_post
    res = super().action_post()
          ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_donation/models/account_move.py", line 53, in action_post
    res = super().action_post()
          ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_move.py", line 223, in action_post
    res = super().action_post()
          ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 128, in action_post
    raise ValidationError(_("Add a tax to each product line. You cannot confirm the invoice if any product line is missing a tax."))
odoo.exceptions.ValidationError: Add a tax to each product line. You cannot confirm the invoice if any product line is missing a tax.
 

2026-09-30 19:03:05,146 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_accountant.tests.test_foreign_balance: ERROR: TestForeignBalance.test_payment_foreign_balance_eur
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_foreign_balance.py", line 561, in test_payment_foreign_balance_eur
    bank_journal = self.env['account.journal'].sudo().create({
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_journal.py", line 21, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/od_journal_sequence/models/account_journal.py", line 101, in create
    return super(AccountJournal, self).create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 1028, in create
    journals = super(AccountJournal, self.with_context(mail_create_nolog=True)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_alias_mixin_optional.py", line 92, in create
    records = super().create(valid_vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4750, in create
    records._check_company()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4064, in _check_company
    corecords = record.sudo()[name]
                ~~~~~~~~~~~~~^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6701, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 938, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1666, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1892, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1862, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1916, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 485, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4961, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 478, in _compute_inbound_payment_method_line_ids
    journal.inbound_payment_method_line_ids = pay_method_line_ids_commands
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1824, in __set__
    self.write(protected_records, value)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 740, in write
    self.write_batch([(records, value)])
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4717, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 43, in _create
    return super()._create(data_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4956, in _create
    records._validate_fields(name for data in data_list for name in data['stored'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/odoo/addons/account/models/account_payment_method.py", line 148, in _ensure_unique_name_for_journal
    self.journal_id._check_payment_method_line_ids_multiplicity()
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 631, in _check_payment_method_line_ids_multiplicity
    lines = journal[f'{payment_type}_payment_method_line_ids']
            ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6701, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 938, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1666, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1892, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1862, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1916, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 485, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4966, in _compute_field_value
    self.filtered('id')._validate_fields(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_journal.py", line 37, in _check_payment_method_line_accounts
    raise UserError(_("All payment methods must have an assigned account."))
odoo.exceptions.UserError: All payment methods must have an assigned account.
 

2026-09-30 19:03:05,311 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_accountant.tests.test_foreign_balance: ERROR: TestForeignBalance.test_payment_foreign_balance_usd
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_foreign_balance.py", line 359, in test_payment_foreign_balance_usd
    bank_journal = self.env['account.journal'].sudo().create({
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_journal.py", line 21, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/od_journal_sequence/models/account_journal.py", line 101, in create
    return super(AccountJournal, self).create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 1028, in create
    journals = super(AccountJournal, self.with_context(mail_create_nolog=True)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_alias_mixin_optional.py", line 92, in create
    records = super().create(valid_vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4750, in create
    records._check_company()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4064, in _check_company
    corecords = record.sudo()[name]
                ~~~~~~~~~~~~~^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6701, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 938, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1666, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1892, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1862, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1916, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 485, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4961, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 478, in _compute_inbound_payment_method_line_ids
    journal.inbound_payment_method_line_ids = pay_method_line_ids_commands
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1824, in __set__
    self.write(protected_records, value)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 740, in write
    self.write_batch([(records, value)])
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4717, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 43, in _create
    return super()._create(data_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4956, in _create
    records._validate_fields(name for data in data_list for name in data['stored'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/odoo/addons/account/models/account_payment_method.py", line 148, in _ensure_unique_name_for_journal
    self.journal_id._check_payment_method_line_ids_multiplicity()
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 631, in _check_payment_method_line_ids_multiplicity
    lines = journal[f'{payment_type}_payment_method_line_ids']
            ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6701, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 938, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1666, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1892, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1862, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1916, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 485, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4966, in _compute_field_value
    self.filtered('id')._validate_fields(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_journal.py", line 37, in _check_payment_method_line_accounts
    raise UserError(_("All payment methods must have an assigned account."))
odoo.exceptions.UserError: All payment methods must have an assigned account.
 

2026-09-30 19:03:05,485 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.addons.l10n_ve_accountant.tests.test_foreign_balance: ERROR: TestForeignBalance.test_payment_foreign_balance_vef
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_foreign_balance.py", line 458, in test_payment_foreign_balance_vef
    bank_journal = self.env['account.journal'].sudo().create({
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_journal.py", line 21, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/od_journal_sequence/models/account_journal.py", line 101, in create
    return super(AccountJournal, self).create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 1028, in create
    journals = super(AccountJournal, self.with_context(mail_create_nolog=True)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_alias_mixin_optional.py", line 92, in create
    records = super().create(valid_vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4750, in create
    records._check_company()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4064, in _check_company
    corecords = record.sudo()[name]
                ~~~~~~~~~~~~~^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6701, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 938, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1666, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1892, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1862, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1916, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 485, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4961, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 478, in _compute_inbound_payment_method_line_ids
    journal.inbound_payment_method_line_ids = pay_method_line_ids_commands
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1824, in __set__
    self.write(protected_records, value)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 740, in write
    self.write_batch([(records, value)])
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4717, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 43, in _create
    return super()._create(data_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4956, in _create
    records._validate_fields(name for data in data_list for name in data['stored'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/odoo/addons/account/models/account_payment_method.py", line 148, in _ensure_unique_name_for_journal
    self.journal_id._check_payment_method_line_ids_multiplicity()
  File "/home/odoo/src/odoo/addons/account/models/account_journal.py", line 631, in _check_payment_method_line_ids_multiplicity
    lines = journal[f'{payment_type}_payment_method_line_ids']
            ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6701, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 938, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1666, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1892, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1862, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1916, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 485, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4966, in _compute_field_value
    self.filtered('id')._validate_fields(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_journal.py", line 37, in _check_payment_method_line_accounts
    raise UserError(_("All payment methods must have an assigned account."))
odoo.exceptions.UserError: All payment methods must have an assigned account.
 

2026-09-30 19:03:05,487 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 19:03:05,495 21 ERROR tecnologiaserviplus-test-19-main-38989694 odoo.tests.result: 0 failed, 5 error(s) of 72 tests when loading database 'tecnologiaserviplus-test-19-main-38989694' 

2026-09-30 19:03:40,665 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 19:03:40,784 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T19:03:14.166454\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 80, NULL, 2, \'0\', \'2026-09-30T19:03:40\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T19:03:14.166454\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".