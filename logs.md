
ERROR
2026-09-30 18:46:08,559 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:46:09,046 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-09-30 18:46:17,504 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:46:18,115 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-09-30 18:46:25,800 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:46:26,457 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: Error in the API response: Error en la petición 
None 

2026-09-30 18:47:06,445 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_account_fiscalyear_closing.tests.test_account_fiscalyear_closing: FAIL: TestAccountFiscalyearClosing.test_mapping_move_lines_get
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_account_fiscalyear_closing/tests/test_account_fiscalyear_closing.py", line 69, in test_mapping_move_lines_get
    self.assertIsInstance(rate, float)
AssertionError: 1 is not an instance of <class 'float'>
 

2026-09-30 18:47:06,604 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_account_fiscalyear_closing.tests.test_account_fiscalyear_closing: ERROR: TestAccountFiscalyearClosing.test_move_line_prepare
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_account_fiscalyear_closing/tests/test_account_fiscalyear_closing.py", line 134, in test_move_line_prepare
    balance, move_line, rate = self.mapping.move_line_prepare(self.account_income, line)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_account_fiscalyear_closing/models/account_fiscalyear_closing.py", line 338, in move_line_prepare
    "foreign_inverse_rate": (rate if bsd_id == foreign_currency.id else 1 / rate),
                                                                        ~~^~~~~~
ZeroDivisionError: float division by zero
 

2026-09-30 18:47:08,666 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_accountant.tests.test_accountant: ERROR: TestAccountant.test_foreign_rate_editable_only_on_in_invoice
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_accountant.py", line 47, in setUp
    ) or self.env["account.journal"].create(
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
 

2026-09-30 18:47:08,744 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_accountant.tests.test_accountant: ERROR: TestAccountant.test_foreign_rate_editable_only_on_in_invoice_case_customer
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_accountant.py", line 47, in setUp
    ) or self.env["account.journal"].create(
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
 

2026-09-30 18:47:08,823 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.addons.l10n_ve_accountant.tests.test_accountant: ERROR: TestAccountant.test_payment_method_line_assigned_account_validation_cash_journal
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_accountant/tests/test_accountant.py", line 47, in setUp
    ) or self.env["account.journal"].create(
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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

2026-09-30 18:47:08,825 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 18:47:08,830 21 ERROR tecnologiaserviplus-test-19-main-38988788 odoo.tests.result: 1 failed, 4 error(s) of 63 tests when loading database 'tecnologiaserviplus-test-19-main-38988788' 

2026-09-30 18:47:43,046 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 18:47:43,164 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T18:47:17.015460\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 68, NULL, 2, \'0\', \'2026-09-30T18:47:43\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T18:47:17.015460\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".