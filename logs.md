log
ERROR
2026-09-30 19:14:30,106 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:14:30,557 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-09-30 19:14:38,973 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:14:39,626 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-09-30 19:14:47,242 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:14:47,924 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: Error in the API response: Error en la petición 
None 

2026-09-30 19:15:37,559 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_fiscal_lock_days.tests.test_fiscal_lock_days: ERROR: TestFiscalLockDays.test_company_fields
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/tests/test_fiscal_lock_days.py", line 26, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 666, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 265, in validate_tax_group_id
    raise ValidationError(_("The tax group must have the same country_id as the tax using it."))
odoo.exceptions.ValidationError: The tax group must have the same country_id as the tax using it.
 

2026-09-30 19:15:37,645 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_fiscal_lock_days.tests.test_fiscal_lock_days: ERROR: TestFiscalLockDays.test_invoice_allowed_when_lock_date_matches
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/tests/test_fiscal_lock_days.py", line 26, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 666, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 265, in validate_tax_group_id
    raise ValidationError(_("The tax group must have the same country_id as the tax using it."))
odoo.exceptions.ValidationError: The tax group must have the same country_id as the tax using it.
 

2026-09-30 19:15:37,732 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_fiscal_lock_days.tests.test_fiscal_lock_days: ERROR: TestFiscalLockDays.test_invoice_blocked_by_lock_date
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/tests/test_fiscal_lock_days.py", line 26, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 666, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 265, in validate_tax_group_id
    raise ValidationError(_("The tax group must have the same country_id as the tax using it."))
odoo.exceptions.ValidationError: The tax group must have the same country_id as the tax using it.
 

2026-09-30 19:15:37,826 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_fiscal_lock_days.tests.test_fiscal_lock_days: ERROR: TestFiscalLockDays.test_lock_date_with_pending_sale_orders
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/tests/test_fiscal_lock_days.py", line 26, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 666, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 265, in validate_tax_group_id
    raise ValidationError(_("The tax group must have the same country_id as the tax using it."))
odoo.exceptions.ValidationError: The tax group must have the same country_id as the tax using it.
 

2026-09-30 19:15:40,450 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.addons.l10n_ve_invoice.tests.test_tax_action_post: FAIL: TestInvoiceTaxConstraint.test_invoice_with_section_and_note_lines_but_product_without_tax
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice/tests/test_tax_action_post.py", line 117, in test_invoice_with_section_and_note_lines_but_product_without_tax
    with self.assertRaises(ValidationError):
  File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
    next(self.gen)
  File "/home/odoo/src/odoo/odoo/tests/common.py", line 514, in _assertRaises
    with ExitStack() as inner:
  File "/usr/lib/python3.12/contextlib.py", line 610, in __exit__
    raise exc_details[1]
  File "/usr/lib/python3.12/contextlib.py", line 595, in __exit__
    if cb(*exc_details):
       ^^^^^^^^^^^^^^^^
AssertionError: ValidationError not raised
 

2026-09-30 19:15:40,452 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 19:15:40,460 21 ERROR tecnologiaserviplus-test-19-main-38990428 odoo.tests.result: 1 failed, 4 error(s) of 84 tests when loading database 'tecnologiaserviplus-test-19-main-38990428' 

2026-09-30 19:16:16,867 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 19:16:17,000 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T19:15:49.219486\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 92, NULL, 2, \'0\', \'2026-09-30T19:16:16\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T19:15:49.219486\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".
 