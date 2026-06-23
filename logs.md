----------------------------- ERRORS -----------------------------------------

2026-06-23 17:49:20,311 21 INFO tecnologiaserviplus-test-19-main-33948917 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 17:50:22,196 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.sql_db: bad query: b'INSERT INTO "account_move_line" ("account_id", "amount_currency", "balance", "company_currency_id", "company_id", "create_date", "create_uid", "credit", "currency_id", "date_maturity", "debit", "deductible_amount", "discount", "discount_amount_currency", "discount_balance", "discount_date", "display_type", "foreign_balance", "is_storno", "journal_id", "move_id", "name", "not_deductible_tax", "partner_id", "price_unit", "product_uom_id", "quantity", "sequence", "tax_group_id", "tax_line_id", "write_date", "write_uid") VALUES (NULL, \'10.00\', \'10.00\', 2, 1, \'2026-06-23T17:50:21.407931\'::timestamp, 1, \'0.00\', 2, \'2026-06-23\'::date, \'10.00\', 100.0, \'0.00\', \'0.00\', \'0.00\', NULL, \'payment_term\', 0.0, false, 1, 1, NULL, false, 6, 0.0, NULL, \'0.00\', 12000, NULL, NULL, \'2026-06-23T17:50:21.407931\'::timestamp, 1) RETURNING "id"'
ERROR: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (2, 1, 1, 1, 2, 12000, null, 2, 6, null, null, null, null, null, null, null, null, null, null, null, 1, 1, null, null, null, null, null, payment_term, null, null, 2026-06-23, null, null, null, 10.00, 0.00, 10.00, 10.00, null, null, null, 0.00, 0.0, null, null, 0.00, 0.00, 0.00, f, null, null, null, null, null, 2026-06-23 17:50:21.407931, 2026-06-23 17:50:21.407931, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 0.0, null, null, null, null, null, f, null, null).
 

2026-06-23 17:50:22,202 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_sale.tests.test_sale_order_invoice_status: ERROR: TestSaleOrderInvoiceStatus.test_01_partially_billed_status
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_sale/tests/test_sale_order_invoice_status.py", line 59, in test_01_partially_billed_status
    payment_wizard.create_invoices()
  File "/home/odoo/src/odoo/addons/sale/wizard/sale_make_invoice_advance.py", line 123, in create_invoices
    invoices = self._create_invoices(self.sale_order_ids)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/sale_account_accountant/wizard/sale_make_invoice_advance.py", line 8, in _create_invoices
    invoices = super()._create_invoices(sale_orders)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/wizard/sale_make_invoice_advance.py", line 141, in _create_invoices
    return sale_orders._create_invoices(final=self.deduct_down_payments, grouped=not self.consolidated_billing)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 413, in _create_invoices
    invoices |= super()._create_invoices(grouped, final, date)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1676, in _create_invoices
    moves = self._create_account_invoices(invoice_vals_list, final)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1548, in _create_account_invoices
    return self.env['account.move'].sudo().with_context(default_move_type='out_invoice').create(invoice_vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3867, in create
    with ExitStack() as exit_stack, self._sync_dynamic_lines(container):
  File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
    next(self.gen)
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3745, in _sync_dynamic_lines
    with ExitStack() as stack:
  File "/usr/lib/python3.12/contextlib.py", line 610, in __exit__
    raise exc_details[1]
  File "/usr/lib/python3.12/contextlib.py", line 595, in __exit__
    if cb(*exc_details):
       ^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
    next(self.gen)
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3659, in _sync_dynamic_line
    self.env['account.move.line'].with_context(clean_context(self.env.context)).create([
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move_line.py", line 1747, in create
    lines = super().create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/analytic/models/analytic_mixin.py", line 180, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.CheckViolation: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (2, 1, 1, 1, 2, 12000, null, 2, 6, null, null, null, null, null, null, null, null, null, null, null, 1, 1, null, null, null, null, null, payment_term, null, null, 2026-06-23, null, null, null, 10.00, 0.00, 10.00, 10.00, null, null, null, 0.00, 0.0, null, null, 0.00, 0.00, 0.00, f, null, null, null, null, null, 2026-06-23 17:50:21.407931, 2026-06-23 17:50:21.407931, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, 0.0, null, null, null, null, null, f, null, null).

 

2026-06-23 17:50:22,417 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.modules.loading: Module l10n_ve_sale: 0 failures, 1 errors of 1 tests 

2026-06-23 17:50:25,973 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_01_query_numbering_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 348, in test_01_query_numbering_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 259, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4949, in _create
    records._validate_fields(name for data in data_list for name in data['stored'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 2851, in _validate_taxes_country
    raise ValidationError(_("This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration."))
odoo.exceptions.ValidationError: This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration.
 

2026-06-23 17:50:26,205 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_02_get_last_document_number_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 374, in test_02_get_last_document_number_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 259, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4949, in _create
    records._validate_fields(name for data in data_list for name in data['stored'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 2851, in _validate_taxes_country
    raise ValidationError(_("This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration."))
odoo.exceptions.ValidationError: This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration.
 

2026-06-23 17:50:26,447 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_03_generate_document_data_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 414, in test_03_generate_document_data_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 259, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4949, in _create
    records._validate_fields(name for data in data_list for name in data['stored'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 2851, in _validate_taxes_country
    raise ValidationError(_("This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration."))
odoo.exceptions.ValidationError: This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration.
 

2026-06-23 17:50:26,693 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_04_generate_document_digital_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 437, in test_04_generate_document_digital_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 259, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4949, in _create
    records._validate_fields(name for data in data_list for name in data['stored'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1268, in _validate_fields
    check(records)
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 2851, in _validate_taxes_country
    raise ValidationError(_("This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration."))
odoo.exceptions.ValidationError: This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration.
 

2026-06-23 17:50:26,695 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-06-23 17:50:26,902 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 4 errors of 4 tests 

2026-06-23 17:50:36,713 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.modules.loading: At least one test failed when loading the modules. 

2026-06-23 17:51:05,046 21 ERROR tecnologiaserviplus-test-19-main-33948917 odoo.tests.result: 0 failed, 5 error(s) of 5 tests when loading database 'tecnologiaserviplus-test-19-main-33948917' 

2026-06-23 17:51:38,800 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-23T17:51:13.252252\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 15, NULL, 2, \'0\', \'2026-06-23T17:51:38\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-23T17:51:13.252252\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".
 




----------------------------- WARNINGS -----------------------------------------





 2026-06-23 17:49:02,273 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `author` key in manifest for 'l10n_serviplus', defaulting to '' 

2026-06-23 17:49:02,287 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `author` key in manifest for 'l10n_serviplus', defaulting to '' 

2026-06-23 17:49:02,406 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `author` key in manifest for 'l10n_ve_donation', defaulting to '' 

2026-06-23 17:49:02,406 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `license` key in manifest for 'l10n_ve_donation', defaulting to LGPL-3 

2026-06-23 17:49:02,408 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `author` key in manifest for 'l10n_ve_donation', defaulting to '' 

2026-06-23 17:49:02,408 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `license` key in manifest for 'l10n_ve_donation', defaulting to LGPL-3 

2026-06-23 17:49:02,418 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: The module l10n_ve_invoice_loyalty has an incompatible version, setting installable=False 

2026-06-23 17:49:02,419 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: The module l10n_ve_invoice_loyalty has an incompatible version, setting installable=False 

2026-06-23 17:49:11,591 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `author` key in manifest for 'l10n_serviplus', defaulting to '' 

2026-06-23 17:49:11,701 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `author` key in manifest for 'l10n_ve_donation', defaulting to '' 

2026-06-23 17:49:11,704 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: Missing `license` key in manifest for 'l10n_ve_donation', defaulting to LGPL-3 

2026-06-23 17:49:11,712 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.modules.module: The module l10n_ve_invoice_loyalty has an incompatible version, setting installable=False 

2026-06-23 17:49:14,860 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule filter_partner_mixin_manager has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:49:18,880 21 INFO tecnologiaserviplus-test-19-main-33948917 odoo.registry: module l10n_ve_rate: creating or updating database tables 
<string>:1: (WARNING/2) Title overline too short.

=======================
Serviplus Tasa de Cambio
=======================

2026-06-23 17:49:20,311 21 INFO tecnologiaserviplus-test-19-main-33948917 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 17:49:28,392 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:49:30,894 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view Extension de cliente (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:49:30,897 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view Extension de cliente (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:49:49,234 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.tools.translate: no translation language detected, skipping translation <frame at 0x7b727bcb2f60, file '/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py', line 381, code AccountFiscalyearClosingConfig> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/__init__.py", line 3, in <module>
    from . import account_fiscalyear_closing
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 348, in <module>
    class AccountFiscalyearClosingConfig(models.Model):
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 381, in AccountFiscalyearClosingConfig
    _("Code must be unique per fiscal year closing!"),
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:49:49,238 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:49:49,240 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:49:49,258 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,260 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,261 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,262 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,263 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,264 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,266 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,268 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:49,269 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,693 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,697 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,698 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,700 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,701 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,702 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,703 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,704 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:49:58,705 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:06,948 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.tools.translate: no translation language detected, skipping translation <frame at 0x7b727ab2e8e0, file '/home/odoo/src/user/l10n_ve_accountant/wizard/account_payment_register.py', line 39, code AccountPaymentRegister> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_accountant/__init__.py", line 2, in <module>
    from . import wizard
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_accountant/wizard/__init__.py", line 1, in <module>
    from . import account_payment_register
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_accountant/wizard/account_payment_register.py", line 5, in <module>
    class AccountPaymentRegister(models.TransientModel):
  File "/home/odoo/src/user/l10n_ve_accountant/wizard/account_payment_register.py", line 39, in AccountPaymentRegister
    string=_("Foreign Rate Display"),
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:50:06,969 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:50:06,971 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model payment.report has no _description 

2026-06-23 17:50:06,973 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.report_account_invoices_details has no _description 

2026-06-23 17:50:06,974 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.financial_all_payments has no _description 

2026-06-23 17:50:06,975 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_report_call has no _description 

2026-06-23 17:50:06,976 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_related_report_call has no _description 

2026-06-23 17:50:07,215 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (credit_move_foreign_inverse_rate, debit_move_foreign_inverse_rate) of account.partial.reconcile() have the same label: Foreign Inverse Rate. [Modules: l10n_ve_accountant and l10n_ve_accountant] 

2026-06-23 17:50:07,576 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule access_account_invoices_details has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:07,578 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule access_payment_report has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:07,747 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view view.account.move.form.l10n.ve.invoice (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:08,148 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view l10n_ve_accountant_report_invoice_document (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:12,220 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:12,599 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:12,709 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:12,711 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (currency_system, show_field_currency_system) of wizard.accounting.reports() have the same label: Report in currency system. [Modules: l10n_ve_invoice and l10n_ve_invoice] 

2026-06-23 17:50:12,713 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:12,912 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view view.account.move.form.l10n.ve.invoice (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:13,232 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule wizard_stock_book_report has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:13,595 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:13,733 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:13,735 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:15,066 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:15,068 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:15,466 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/osv/__init__.py:4: DeprecationWarning: Since 19.0, odoo.osv is deprecated use odoo.fields.Domain
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "/home/odoo/src/user/l10n_ve_igtf/__init__.py", line 2, in <module>
    from . import wizard
  File "/home/odoo/src/user/l10n_ve_igtf/wizard/__init__.py", line 3, in <module>
    from . import accounting_reports
  File "/home/odoo/src/user/l10n_ve_igtf/wizard/accounting_reports.py", line 5, in <module>
    from odoo.osv import expression
  File "/home/odoo/src/odoo/odoo/osv/__init__.py", line 4, in <module>
    warnings.warn("Since 19.0, odoo.osv is deprecated use odoo.fields.Domain", DeprecationWarning)
 

2026-06-23 17:50:15,493 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:15,719 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:15,721 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (igtf_to_show, amount_with_igtf) of account.payment.register() have the same label: Amount with IGTF. [Modules: l10n_ve_igtf and l10n_ve_igtf] 

2026-06-23 17:50:15,722 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (currency_system, show_field_currency_system) of wizard.accounting.reports() have the same label: Report in currency system. [Modules: l10n_ve_invoice and l10n_ve_invoice] 

2026-06-23 17:50:15,724 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 
<string>:7: (WARNING/2) Title underline too short.

Características principales:
---------------------------

2026-06-23 17:50:16,061 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view account.move.serviplus.advance.payment (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:16,063 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view account.move.serviplus.advance.payment (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:16,064 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view account.move.serviplus.advance.payment (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:16,065 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view account.move.serviplus.advance.payment (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:16,066 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view account.move.serviplus.advance.payment (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:16,307 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/user/l10n_ve_igtf/tests/test_common_purchase_book_igtf_usd_provider_formal.py:3: DeprecationWarning: Since 18.0: odoo.tests.common.Form is deprecated, use odoo.tests.Form
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 282, in load_module_graph
    suite = loader.make_suite([module_name], 'at_install')
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 107, in make_suite
    return OdooSuite(sorted(tests, key=lambda t: getattr(t, 'test_sequence', 0)))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 103, in <genexpr>
    for m in get_test_modules(module_name)
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 50, in get_test_modules
    results = _get_tests_modules(importlib.util.find_spec(f'odoo.addons.{module}'))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 61, in _get_tests_modules
    tests_mod = importlib.import_module(spec.name)
  File "/home/odoo/src/user/l10n_ve_igtf/tests/__init__.py", line 13, in <module>
    from . import test_common_purchase_book_igtf_usd_provider_formal
  File "/home/odoo/src/user/l10n_ve_igtf/tests/test_common_purchase_book_igtf_usd_provider_formal.py", line 3, in <module>
    from odoo.tests.common import Form
 

2026-06-23 17:50:16,311 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/user/l10n_ve_igtf/tests/test_purchase_book_igtf_usd_provider_formal.py:2: DeprecationWarning: Since 18.0: odoo.tests.common.Form is deprecated, use odoo.tests.Form
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 282, in load_module_graph
    suite = loader.make_suite([module_name], 'at_install')
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 107, in make_suite
    return OdooSuite(sorted(tests, key=lambda t: getattr(t, 'test_sequence', 0)))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 103, in <genexpr>
    for m in get_test_modules(module_name)
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 50, in get_test_modules
    results = _get_tests_modules(importlib.util.find_spec(f'odoo.addons.{module}'))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 61, in _get_tests_modules
    tests_mod = importlib.import_module(spec.name)
  File "/home/odoo/src/user/l10n_ve_igtf/tests/__init__.py", line 14, in <module>
    from . import test_purchase_book_igtf_usd_provider_formal
  File "/home/odoo/src/user/l10n_ve_igtf/tests/test_purchase_book_igtf_usd_provider_formal.py", line 2, in <module>
    from odoo.tests.common import Form
 

2026-06-23 17:50:16,315 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/user/l10n_ve_igtf/tests/test_common_sale_book_igtf_usd_partner_formal.py:2: DeprecationWarning: Since 18.0: odoo.tests.common.Form is deprecated, use odoo.tests.Form
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 282, in load_module_graph
    suite = loader.make_suite([module_name], 'at_install')
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 107, in make_suite
    return OdooSuite(sorted(tests, key=lambda t: getattr(t, 'test_sequence', 0)))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 103, in <genexpr>
    for m in get_test_modules(module_name)
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 50, in get_test_modules
    results = _get_tests_modules(importlib.util.find_spec(f'odoo.addons.{module}'))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 61, in _get_tests_modules
    tests_mod = importlib.import_module(spec.name)
  File "/home/odoo/src/user/l10n_ve_igtf/tests/__init__.py", line 15, in <module>
    from . import test_common_sale_book_igtf_usd_partner_formal
  File "/home/odoo/src/user/l10n_ve_igtf/tests/test_common_sale_book_igtf_usd_partner_formal.py", line 2, in <module>
    from odoo.tests.common import Form
 

2026-06-23 17:50:16,318 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/user/l10n_ve_igtf/tests/test_sale_book_igtf_usd_partner_formal.py:2: DeprecationWarning: Since 18.0: odoo.tests.common.Form is deprecated, use odoo.tests.Form
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 282, in load_module_graph
    suite = loader.make_suite([module_name], 'at_install')
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 107, in make_suite
    return OdooSuite(sorted(tests, key=lambda t: getattr(t, 'test_sequence', 0)))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 103, in <genexpr>
    for m in get_test_modules(module_name)
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 50, in get_test_modules
    results = _get_tests_modules(importlib.util.find_spec(f'odoo.addons.{module}'))
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 61, in _get_tests_modules
    tests_mod = importlib.import_module(spec.name)
  File "/home/odoo/src/user/l10n_ve_igtf/tests/__init__.py", line 16, in <module>
    from . import test_sale_book_igtf_usd_partner_formal
  File "/home/odoo/src/user/l10n_ve_igtf/tests/test_sale_book_igtf_usd_partner_formal.py", line 2, in <module>
    from odoo.tests.common import Form
 

2026-06-23 17:50:17,181 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:50:17,183 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:50:17,185 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:50:17,186 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:50:17,188 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model municipal.retention.xlsx has no _description 

2026-06-23 17:50:17,190 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_payment_extension.retention_voucher_template has no _description 

2026-06-23 17:50:17,211 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:17,257 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:17,264 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:17,266 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:17,267 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:17,268 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:17,269 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:17,270 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:17,620 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:17,622 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_invoice_amount, total_invoice_amount) of account.retention() have the same label: Taxable Income. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:17,624 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_iva_amount, total_iva_amount) of account.retention() have the same label: Total IVA. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:17,626 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (igtf_to_show, amount_with_igtf) of account.payment.register() have the same label: Amount with IGTF. [Modules: l10n_ve_igtf and l10n_ve_igtf] 

2026-06-23 17:50:17,627 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (currency_system, show_field_currency_system) of wizard.accounting.reports() have the same label: Report in currency system. [Modules: l10n_ve_invoice and l10n_ve_invoice] 

2026-06-23 17:50:17,628 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (state_show, state) of retention.line.report() have the same label: State. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:17,630 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (type_show, type) of retention.line.report() have the same label: Type. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:17,631 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:18,093 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.models: Creating record account.access_account_invoice in module l10n_ve_payment_extension. 

2026-06-23 17:50:18,094 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.models: Creating record account.access_payment_concept in module l10n_ve_payment_extension. 

2026-06-23 17:50:18,095 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.models: Creating record account.access_payment_concept_line in module l10n_ve_payment_extension. 

2026-06-23 17:50:18,097 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule id_type_withholdind has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,098 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule Tarifas has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,099 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule Tarifas Acumulada has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,100 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule Configuraciones de firma has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,101 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule l10n_ve_wizard_accounting_reports_islr has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,102 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule l10n_ve_wizard_accounting_reports_iva has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,103 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule municipal_retention_xlsx_report has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,104 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule municipal_retention_patent_report has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,105 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule retention_line_report has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,106 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule arcv_report has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:18,751 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:18,767 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:19,028 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:19,051 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:19,174 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (priority_location, priority) of stock.move() have the same label: Priority. [Modules: l10n_ve_stock and stock] 

2026-06-23 17:50:19,355 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule stock_location_manager has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:19,444 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view product.template.kanban.view.serviplus.stock (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:19,515 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view product.template.form.view.procurement.button.serviplus.stock (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:19,528 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view product.product.form.view.procurement.button.serviplus.stock (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:19,939 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view stock.picking.relations (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:20,230 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/user/l10n_ve_pos/controllers/controller.py:11: DeprecationWarning: Since 19.0, @route(type='json') is a deprecated alias to @route(type='jsonrpc')
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "/home/odoo/src/user/l10n_ve_pos/__init__.py", line 3, in <module>
    from . import controllers
  File "/home/odoo/src/user/l10n_ve_pos/controllers/__init__.py", line 1, in <module>
    from . import controller
  File "/home/odoo/src/user/l10n_ve_pos/controllers/controller.py", line 11, in <module>
    class ValidateQtyProducts(http.Controller):
 

2026-06-23 17:50:20,250 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_pos.payment_report_pos has no _description 

2026-06-23 17:50:20,266 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:20,301 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:20,496 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:20,500 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (credit_move_foreign_inverse_rate, debit_move_foreign_inverse_rate) of account.partial.reconcile() have the same label: Foreign Inverse Rate. [Modules: l10n_ve_accountant and l10n_ve_accountant] 

2026-06-23 17:50:20,502 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:20,697 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule access_pos_payment_report has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:20,918 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:20,934 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:21,029 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoiced, qty_invoiced_at_date) of sale.order.line() have the same label: Invoiced. [Modules: l10n_ve_sale and sale] 

2026-06-23 17:50:21,179 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view report_sale_document_l10n_ve_sale (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:21,181 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view report_sale_document_l10n_ve_sale (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:21,273 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view view.sale.order.form (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:21,664 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/user/l10n_ve_sale/models/sale_order.py:391: DeprecationWarning: Deprecated since 19.0, use self.env.context directly
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 289, in load_module_graph
    test_results = loader.run_suite(suite, global_report=report)
  File "/home/odoo/src/odoo/odoo/tests/loader.py", line 116, in run_suite
    suite(results)
  File "/usr/lib/python3.12/unittest/suite.py", line 84, in __call__
    return self.run(*args, **kwds)
  File "/home/odoo/src/odoo/odoo/tests/suite.py", line 76, in run
    test(result)
  File "/usr/lib/python3.12/unittest/case.py", line 690, in __call__
    return self.run(*args, **kwds)
  File "/home/odoo/src/odoo/odoo/tests/case.py", line 216, in run
    self._callTestMethod(testMethod)
  File "/home/odoo/src/odoo/odoo/tests/case.py", line 184, in _callTestMethod
    method()
  File "/home/odoo/src/user/l10n_ve_sale/tests/test_sale_order_invoice_status.py", line 59, in test_01_partially_billed_status
    payment_wizard.create_invoices()
  File "/home/odoo/src/odoo/addons/sale/wizard/sale_make_invoice_advance.py", line 123, in create_invoices
    invoices = self._create_invoices(self.sale_order_ids)
  File "/home/odoo/src/enterprise/sale_account_accountant/wizard/sale_make_invoice_advance.py", line 8, in _create_invoices
    invoices = super()._create_invoices(sale_orders)
  File "/home/odoo/src/odoo/addons/sale/wizard/sale_make_invoice_advance.py", line 141, in _create_invoices
    return sale_orders._create_invoices(final=self.deduct_down_payments, grouped=not self.consolidated_billing)
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 411, in _create_invoices
    invoiceable_lines = order._get_invoiceable_lines(final)
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 391, in _get_invoiceable_lines
    if self._context.get("ignore_limit", False):
 

2026-06-23 17:50:22,153 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.models: method account.move._check_correlative: @constrains parameter 'is_contingency' is not writeable 

2026-06-23 17:50:22,155 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 1 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:50:22,228 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:22,326 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:22,333 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,335 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,336 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,337 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,338 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,339 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,340 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,342 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,343 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,352 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,354 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,355 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,356 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,357 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,358 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:22,440 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:22,469 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:22,610 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:22,613 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (priority_location, priority) of stock.move() have the same label: Priority. [Modules: l10n_ve_stock and stock] 

2026-06-23 17:50:22,615 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:23,222 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.tools.translate: no translation language detected, skipping translation <frame at 0x7b7277fe9900, file '/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py', line 29, code ResCompany> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/__init__.py", line 1, in <module>
    from . import (
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 8, in <module>
    class ResCompany(models.Model):
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 29, in ResCompany
    [("last_business_day", _("Last Business Day")), ("last_day", _("Last Day"))],
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:50:23,224 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.tools.translate: no translation language detected, skipping translation <frame at 0x7b7277fe9900, file '/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py', line 29, code ResCompany> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/__init__.py", line 1, in <module>
    from . import (
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 8, in <module>
    class ResCompany(models.Model):
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 29, in ResCompany
    [("last_business_day", _("Last Business Day")), ("last_day", _("Last Day"))],
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:50:23,267 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:23,300 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:23,555 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoiced, qty_invoiced_at_date) of sale.order.line() have the same label: Invoiced. [Modules: l10n_ve_sale and sale] 

2026-06-23 17:50:23,556 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (priority_location, priority) of stock.move() have the same label: Priority. [Modules: l10n_ve_stock and stock] 

2026-06-23 17:50:23,557 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_ids, invoice_count) of stock.picking() have the same label: Invoices. [Modules: l10n_ve_stock_account and l10n_ve_stock_account] 

2026-06-23 17:50:23,559 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (operation_code, picking_type_code) of stock.picking() have the same label: Type of Operation. [Modules: l10n_ve_stock_account and stock] 

2026-06-23 17:50:23,560 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:23,561 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:23,715 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 60, in mark_modified
    records.modified(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:50:23,717 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_dest_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 60, in mark_modified
    records.modified(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:50:24,184 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_ui_view: Error-prone use of @class in view free_form_l10_ve_stock_account (): use the hasclass(*classes) function to filter elements by their classes 

2026-06-23 17:50:24,270 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model iot.port has no _description 

2026-06-23 17:50:24,281 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:24,300 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:24,306 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:24,431 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:24,433 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (currency_system, show_field_currency_system) of wizard.accounting.reports() have the same label: Report in currency system. [Modules: l10n_ve_invoice and l10n_ve_invoice] 

2026-06-23 17:50:24,434 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:24,594 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Rule iot_port has no group, this is a deprecated feature. Every access-granting rule should specify a group. 

2026-06-23 17:50:24,822 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:24,841 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:24,846 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:24,851 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:24,852 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:24,853 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:24,854 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:24,855 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:24,856 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:24,962 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:24,964 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_invoice_amount, total_invoice_amount) of account.retention() have the same label: Taxable Income. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:24,965 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_iva_amount, total_iva_amount) of account.retention() have the same label: Total IVA. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:24,966 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (show_digital_retention_islr, show_digital_retention_iva) of account.retention() have the same label: Show Digital Retention. [Modules: l10n_ve_invoice_digital and l10n_ve_invoice_digital] 

2026-06-23 17:50:24,967 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_ids, invoice_count) of stock.picking() have the same label: Invoices. [Modules: l10n_ve_stock_account and l10n_ve_stock_account] 

2026-06-23 17:50:24,968 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (operation_code, picking_type_code) of stock.picking() have the same label: Type of Operation. [Modules: l10n_ve_stock_account and stock] 

2026-06-23 17:50:24,969 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:25,052 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 60, in mark_modified
    records.modified(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:50:25,955 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.models: method account.move._check_correlative: @constrains parameter 'is_contingency' is not writeable 

2026-06-23 17:50:25,957 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.models: method account.move._check_partner_donation: @constrains parameter 'line_ids.partner_id' is not a field name 

2026-06-23 17:50:25,959 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 2 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:50:26,193 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 3 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:50:26,434 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 4 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:50:26,676 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 5 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:50:26,724 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:26,823 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:26,831 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:26,838 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,839 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,840 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,841 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,842 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,843 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,844 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,845 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,846 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,854 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,855 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,856 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,857 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,858 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,859 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:26,920 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:26,944 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:27,028 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:27,037 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:27,141 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 60, in mark_modified
    records.modified(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:50:27,397 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model payment.report has no _description 

2026-06-23 17:50:27,399 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.report_account_invoices_details has no _description 

2026-06-23 17:50:27,400 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.financial_all_payments has no _description 

2026-06-23 17:50:27,401 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_report_call has no _description 

2026-06-23 17:50:27,402 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_related_report_call has no _description 

2026-06-23 17:50:27,405 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_related_report_call has no _description 

2026-06-23 17:50:27,406 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model municipal.retention.xlsx has no _description 

2026-06-23 17:50:27,407 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_payment_extension.retention_voucher_template has no _description 

2026-06-23 17:50:27,408 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_pos.payment_report_pos has no _description 

2026-06-23 17:50:27,410 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model iot.port has no _description 

2026-06-23 17:50:27,527 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:27,614 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:27,622 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:27,629 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,631 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,632 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,633 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,635 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,636 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,637 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,638 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,639 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,647 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,649 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,650 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,651 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,652 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:27,654 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:28,913 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:28,916 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (credit_move_foreign_inverse_rate, debit_move_foreign_inverse_rate) of account.partial.reconcile() have the same label: Foreign Inverse Rate. [Modules: l10n_ve_accountant and l10n_ve_accountant] 

2026-06-23 17:50:28,917 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:28,918 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (igtf_to_show, amount_with_igtf) of account.payment.register() have the same label: Amount with IGTF. [Modules: l10n_ve_igtf and l10n_ve_igtf] 

2026-06-23 17:50:28,920 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (priority_location, priority) of stock.move() have the same label: Priority. [Modules: l10n_ve_stock and stock] 

2026-06-23 17:50:28,921 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_ids, invoice_count) of stock.picking() have the same label: Invoices. [Modules: l10n_ve_stock_account and l10n_ve_stock_account] 

2026-06-23 17:50:28,922 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (operation_code, picking_type_code) of stock.picking() have the same label: Type of Operation. [Modules: l10n_ve_stock_account and stock] 

2026-06-23 17:50:28,925 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoiced, qty_invoiced_at_date) of sale.order.line() have the same label: Invoiced. [Modules: l10n_ve_sale and sale] 

2026-06-23 17:50:28,927 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (currency_system, show_field_currency_system) of wizard.accounting.reports() have the same label: Report in currency system. [Modules: l10n_ve_invoice and l10n_ve_invoice] 

2026-06-23 17:50:28,928 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_invoice_amount, total_invoice_amount) of account.retention() have the same label: Taxable Income. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:28,930 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_iva_amount, total_iva_amount) of account.retention() have the same label: Total IVA. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:28,931 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (show_digital_retention_islr, show_digital_retention_iva) of account.retention() have the same label: Show Digital Retention. [Modules: l10n_ve_invoice_digital and l10n_ve_invoice_digital] 

2026-06-23 17:50:28,932 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (state_show, state) of retention.line.report() have the same label: State. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:28,933 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (type_show, type) of retention.line.report() have the same label: Type. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:29,441 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/registry.py:537: UserWarning: stock.picking: inconsistent 'precompute' for computed fields location_id, location_dest_id. Either set all fields as precompute=True (if possible), or use distinct compute methods for precomputed and non-precomputed fields.
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2055, in _reflect_relation
    self.env.invalidate_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 365, in invalidate_all
    self.flush_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 383, in flush_all
    self._recompute_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 376, in _recompute_all
    self[field.model_name]._recompute_field(field)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6960, in _recompute_field
    field.recompute(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1902, in compute_value
    fields = records.pool.field_computed[self]
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 537, in field_computed
    warnings.warn(
 

2026-06-23 17:50:29,535 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 60, in mark_modified
    records.modified(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:50:30,092 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model payment.report has no _description 

2026-06-23 17:50:30,095 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.report_account_invoices_details has no _description 

2026-06-23 17:50:30,096 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.financial_all_payments has no _description 

2026-06-23 17:50:30,097 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_report_call has no _description 

2026-06-23 17:50:30,098 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_related_report_call has no _description 

2026-06-23 17:50:30,099 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_accountant.account_related_report_call has no _description 

2026-06-23 17:50:30,100 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model municipal.retention.xlsx has no _description 

2026-06-23 17:50:30,101 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_payment_extension.retention_voucher_template has no _description 

2026-06-23 17:50:30,102 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model report.l10n_ve_pos.payment_report_pos has no _description 

2026-06-23 17:50:30,103 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.registry: The model iot.port has no _description 

2026-06-23 17:50:30,212 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:30,303 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:30,312 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:30,319 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,321 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,322 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,323 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,324 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,325 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,326 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,327 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,328 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,336 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,337 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,338 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,339 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,340 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:30,341 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:31,472 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:31,474 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (credit_move_foreign_inverse_rate, debit_move_foreign_inverse_rate) of account.partial.reconcile() have the same label: Foreign Inverse Rate. [Modules: l10n_ve_accountant and l10n_ve_accountant] 

2026-06-23 17:50:31,476 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:31,477 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (igtf_to_show, amount_with_igtf) of account.payment.register() have the same label: Amount with IGTF. [Modules: l10n_ve_igtf and l10n_ve_igtf] 

2026-06-23 17:50:31,478 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (priority_location, priority) of stock.move() have the same label: Priority. [Modules: l10n_ve_stock and stock] 

2026-06-23 17:50:31,480 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_ids, invoice_count) of stock.picking() have the same label: Invoices. [Modules: l10n_ve_stock_account and l10n_ve_stock_account] 

2026-06-23 17:50:31,481 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (operation_code, picking_type_code) of stock.picking() have the same label: Type of Operation. [Modules: l10n_ve_stock_account and stock] 

2026-06-23 17:50:31,484 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoiced, qty_invoiced_at_date) of sale.order.line() have the same label: Invoiced. [Modules: l10n_ve_sale and sale] 

2026-06-23 17:50:31,485 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (currency_system, show_field_currency_system) of wizard.accounting.reports() have the same label: Report in currency system. [Modules: l10n_ve_invoice and l10n_ve_invoice] 

2026-06-23 17:50:31,487 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_invoice_amount, total_invoice_amount) of account.retention() have the same label: Taxable Income. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:31,488 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (foreign_total_iva_amount, total_iva_amount) of account.retention() have the same label: Total IVA. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:31,489 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (show_digital_retention_islr, show_digital_retention_iva) of account.retention() have the same label: Show Digital Retention. [Modules: l10n_ve_invoice_digital and l10n_ve_invoice_digital] 

2026-06-23 17:50:31,490 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (state_show, state) of retention.line.report() have the same label: State. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:31,491 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (type_show, type) of retention.line.report() have the same label: Type. [Modules: l10n_ve_payment_extension and l10n_ve_payment_extension] 

2026-06-23 17:50:32,672 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/registry.py:537: UserWarning: stock.picking: inconsistent 'precompute' for computed fields location_id, location_dest_id. Either set all fields as precompute=True (if possible), or use distinct compute methods for precomputed and non-precomputed fields.
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2055, in _reflect_relation
    self.env.invalidate_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 365, in invalidate_all
    self.flush_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 383, in flush_all
    self._recompute_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 376, in _recompute_all
    self[field.model_name]._recompute_field(field)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6960, in _recompute_field
    field.recompute(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1902, in compute_value
    fields = records.pool.field_computed[self]
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 537, in field_computed
    warnings.warn(
 

2026-06-23 17:50:32,833 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 60, in mark_modified
    records.modified(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:50:33,489 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:33,505 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:33,599 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoiced, qty_invoiced_at_date) of sale.order.line() have the same label: Invoiced. [Modules: l10n_ve_sale and sale] 

2026-06-23 17:50:33,962 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:33,997 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:34,166 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.move() have the same label: Invoice Date. [Modules: l10n_ve_accountant and l10n_ve_invoice] 

2026-06-23 17:50:34,169 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoiced, qty_invoiced_at_date) of sale.order.line() have the same label: Invoiced. [Modules: l10n_ve_sale and sale] 

2026-06-23 17:50:34,170 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_ids, invoice_count) of stock.picking() have the same label: Invoices. [Modules: l10n_ve_stock_account and l10n_ve_stock_account] 

2026-06-23 17:50:34,171 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (operation_code, picking_type_code) of stock.picking() have the same label: Type of Operation. [Modules: l10n_ve_stock_account and stock] 

2026-06-23 17:50:34,173 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoice_date_display, invoice_date) of account.bank.statement.line() have the same label: Invoice Date. [Modules: None and None] 

2026-06-23 17:50:34,335 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 194, in load_module_graph
    registry.init_models(env.cr, model_names, {'module': package.name}, update_operation == 'install')
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 764, in init_models
    func()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 60, in mark_modified
    records.modified(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:50:34,735 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.addons.base.models.ir_model: Two fields (invoiced, qty_invoiced_at_date) of sale.order.line() have the same label: Invoiced. [Modules: l10n_ve_sale and sale] 

2026-06-23 17:50:35,434 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:50:35,552 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:50:35,571 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:50:35,579 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,580 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,581 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,582 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,583 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,584 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,585 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,586 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,587 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,598 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,600 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,601 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,602 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,604 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,605 21 WARNING tecnologiaserviplus-test-19-main-33948917 odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:50:35,968 21 WARNING tecnologiaserviplus-test-19-main-33948917 py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1636, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 691, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 528, in load_modules
    vacuum_cron._trigger(at=datetime.datetime.now() + datetime.timedelta(minutes=1))
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_cron.py", line 762, in _trigger
    return self._trigger_list(at_list)
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_cron.py", line 781, in _trigger_list
    triggers = self.env['ir.cron.trigger'].sudo().create([
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 43, in _create
    return super()._create(data_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4933, in _create
    records.modified(self._fields, create=True)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:51:09,141 28 WARNING ? odoo.modules.module: Missing `author` key in manifest for 'l10n_serviplus', defaulting to '' 

2026-06-23 17:51:09,149 28 WARNING ? odoo.modules.module: Missing `author` key in manifest for 'l10n_ve_donation', defaulting to '' 

2026-06-23 17:51:09,149 28 WARNING ? odoo.modules.module: Missing `license` key in manifest for 'l10n_ve_donation', defaulting to LGPL-3 

2026-06-23 17:51:10,057 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:10,926 28 WARNING ? odoo.tools.translate: no translation language detected, skipping translation <frame at 0x77d785f113c0, file '/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py', line 381, code AccountFiscalyearClosingConfig> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 137, in __enter__
    return next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/__init__.py", line 3, in <module>
    from . import account_fiscalyear_closing
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 348, in <module>
    class AccountFiscalyearClosingConfig(models.Model):
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 381, in AccountFiscalyearClosingConfig
    _("Code must be unique per fiscal year closing!"),
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:51:10,928 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:10,928 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:11,502 28 WARNING ? odoo.tools.translate: no translation language detected, skipping translation <frame at 0x77d785679080, file '/home/odoo/src/user/l10n_ve_accountant/wizard/account_payment_register.py', line 39, code AccountPaymentRegister> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 137, in __enter__
    return next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_accountant/__init__.py", line 2, in <module>
    from . import wizard
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_accountant/wizard/__init__.py", line 1, in <module>
    from . import account_payment_register
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_accountant/wizard/account_payment_register.py", line 5, in <module>
    class AccountPaymentRegister(models.TransientModel):
  File "/home/odoo/src/user/l10n_ve_accountant/wizard/account_payment_register.py", line 39, in AccountPaymentRegister
    string=_("Foreign Rate Display"),
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:51:11,506 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:11,507 28 WARNING ? odoo.registry: The model payment.report has no _description 

2026-06-23 17:51:11,507 28 WARNING ? odoo.registry: The model report.l10n_ve_accountant.report_account_invoices_details has no _description 

2026-06-23 17:51:11,507 28 WARNING ? odoo.registry: The model report.l10n_ve_accountant.financial_all_payments has no _description 

2026-06-23 17:51:11,507 28 WARNING ? odoo.registry: The model report.l10n_ve_accountant.account_report_call has no _description 

2026-06-23 17:51:11,507 28 WARNING ? odoo.registry: The model report.l10n_ve_accountant.account_related_report_call has no _description 

2026-06-23 17:51:11,747 28 WARNING ? py.warnings: /home/odoo/src/odoo/odoo/osv/__init__.py:4: DeprecationWarning: Since 19.0, odoo.osv is deprecated use odoo.fields.Domain
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 137, in __enter__
    return next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "/home/odoo/src/user/l10n_ve_igtf/__init__.py", line 2, in <module>
    from . import wizard
  File "/home/odoo/src/user/l10n_ve_igtf/wizard/__init__.py", line 3, in <module>
    from . import accounting_reports
  File "/home/odoo/src/user/l10n_ve_igtf/wizard/accounting_reports.py", line 5, in <module>
    from odoo.osv import expression
  File "/home/odoo/src/odoo/odoo/osv/__init__.py", line 4, in <module>
    warnings.warn("Since 19.0, odoo.osv is deprecated use odoo.fields.Domain", DeprecationWarning)
 

2026-06-23 17:51:12,784 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:12,784 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:12,785 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:12,785 28 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-23 17:51:12,786 28 WARNING ? odoo.registry: The model municipal.retention.xlsx has no _description 

2026-06-23 17:51:12,786 28 WARNING ? odoo.registry: The model report.l10n_ve_payment_extension.retention_voucher_template has no _description 

2026-06-23 17:51:12,810 28 WARNING ? py.warnings: /home/odoo/src/user/l10n_ve_pos/controllers/controller.py:11: DeprecationWarning: Since 19.0, @route(type='json') is a deprecated alias to @route(type='jsonrpc')
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 137, in __enter__
    return next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "/home/odoo/src/user/l10n_ve_pos/__init__.py", line 3, in <module>
    from . import controllers
  File "/home/odoo/src/user/l10n_ve_pos/controllers/__init__.py", line 1, in <module>
    from . import controller
  File "/home/odoo/src/user/l10n_ve_pos/controllers/controller.py", line 11, in <module>
    class ValidateQtyProducts(http.Controller):
 

2026-06-23 17:51:12,812 28 WARNING ? odoo.registry: The model report.l10n_ve_pos.payment_report_pos has no _description 

2026-06-23 17:51:12,830 28 WARNING ? odoo.tools.translate: no translation language detected, skipping translation <frame at 0x77d781467ac0, file '/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py', line 29, code ResCompany> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 137, in __enter__
    return next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/__init__.py", line 1, in <module>
    from . import (
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 8, in <module>
    class ResCompany(models.Model):
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 29, in ResCompany
    [("last_business_day", _("Last Business Day")), ("last_day", _("Last Day"))],
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:51:12,831 28 WARNING ? odoo.tools.translate: no translation language detected, skipping translation <frame at 0x77d781467ac0, file '/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py', line 29, code ResCompany> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 137, in __enter__
    return next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/__init__.py", line 1, in <module>
    from . import (
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 8, in <module>
    class ResCompany(models.Model):
  File "/home/odoo/src/user/l10n_ve_stock_account/models/res_company.py", line 29, in ResCompany
    [("last_business_day", _("Last Business Day")), ("last_day", _("Last Day"))],
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-23 17:51:12,853 28 WARNING ? odoo.registry: The model iot.port has no _description 

2026-06-23 17:51:12,937 28 WARNING ? odoo.fields: res.config.settings.tax_period: selection attribute will be ignored as the field is related 

2026-06-23 17:51:13,018 28 WARNING ? odoo.fields: Redundant default on account.move.iot_box 

2026-06-23 17:51:13,026 28 WARNING ? odoo.fields: Redundant default on account.payment.register.company_currency_id 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,032 28 WARNING ? odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,041 28 WARNING ? odoo.fields: Field account.retention.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,041 28 WARNING ? odoo.fields: Field account.retention.code: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,041 28 WARNING ? odoo.fields: Field account.retention.partner_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,041 28 WARNING ? odoo.fields: Field account.retention.date: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,041 28 WARNING ? odoo.fields: Field account.retention.date_accounting: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,041 28 WARNING ? odoo.fields: Field account.retention.retention_line_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-23 17:51:13,342 28 WARNING ? py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 189, in _force_demo
    force_demo(env)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 103, in force_demo
    load_demo(env, package, {}, 'init')
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 460, in _tag_record
    record = model._load_records([data], self.mode == 'update')
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5196, in _load_records
    records = self._load_records_create([data['values'] for data in to_create])
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_partner.py", line 965, in _load_records_create
    partners = super(ResPartner, self.with_context(_partners_skip_fields_sync=True))._load_records_create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5103, in _load_records_create
    records = self.create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/user/l10n_ve_contact/models/res_partner.py", line 152, in create
    return super(ResPartner, self).create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/addons/account/models/partner.py", line 784, in create
    return super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_partner.py", line 933, in create
    partners = super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/addons/base/models/properties_base_definition_mixin.py", line 47, in create
    return super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 43, in _create
    return super()._create(data_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4933, in _create
    records.modified(self._fields, create=True)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:51:13,342 28 WARNING ? py.warnings: /home/odoo/src/odoo/odoo/orm/fields.py:837: UserWarning: Field stock.picking.location_dest_id cannot be precomputed as it depends on non-precomputed field stock.picking.sale_id
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 189, in _force_demo
    force_demo(env)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 103, in force_demo
    load_demo(env, package, {}, 'init')
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 460, in _tag_record
    record = model._load_records([data], self.mode == 'update')
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5196, in _load_records
    records = self._load_records_create([data['values'] for data in to_create])
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_partner.py", line 965, in _load_records_create
    partners = super(ResPartner, self.with_context(_partners_skip_fields_sync=True))._load_records_create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5103, in _load_records_create
    records = self.create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/user/l10n_ve_contact/models/res_partner.py", line 152, in create
    return super(ResPartner, self).create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/addons/account/models/partner.py", line 784, in create
    return super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_partner.py", line 933, in create
    partners = super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/addons/base/models/properties_base_definition_mixin.py", line 47, in create
    return super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 43, in _create
    return super()._create(data_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4933, in _create
    records.modified(self._fields, create=True)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6804, in modified
    todo = [self._modified([self._fields[fname] for fname in fnames], create)]
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6856, in _modified
    tree = self.pool.get_trigger_tree(fields, select=select)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 563, in get_trigger_tree
    if field in self._field_triggers
  File "/usr/lib/python3.12/functools.py", line 995, in __get__
    val = self.func(instance)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 658, in _field_triggers
    dependencies = list(field.resolve_depends(self))
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 837, in resolve_depends
    warnings.warn(f"Field {self} cannot be precomputed as it depends on non-precomputed field {field}", stacklevel=1)
 

2026-06-23 17:51:16,500 28 WARNING ? odoo.modules.loading: Module analytic demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 460, in _tag_record
    record = model._load_records([data], self.mode == 'update')
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5196, in _load_records
    records = self._load_records_create([data['values'] for data in to_create])
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5103, in _load_records_create
    records = self.create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4744, in create
    records._check_company()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4097, in _check_company
    raise UserError("\n".join(lines))
odoo.exceptions.UserError: Uh-oh! You’ve got some company inconsistencies here:
- “Our Super Product - Acme Corporation” belongs to company “” while “Customer” (partner_id: 'Acme Corporation') belongs to another company.
To avoid a mess, no company crossover is allowed!

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/analytic/data/analytic_account_demo.xml:24, somewhere inside
<record id="analytic_our_super_product" model="account.analytic.account">
            <field name="name">Our Super Product</field>
            <field name="partner_id" ref="base.res_partner_2"/>
            <field name="plan_id" ref="analytic.analytic_plan_projects"/>
            <field name="company_id" eval="False"/>
        </record>

2026-06-23 17:51:24,159 28 WARNING ? odoo.models: method account.move._check_correlative: @constrains parameter 'is_contingency' is not writeable 

2026-06-23 17:51:24,159 28 WARNING ? odoo.models: method account.move._check_partner_donation: @constrains parameter 'line_ids.partner_id' is not a field name 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 6 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 7 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 8 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 9 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 10 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 11 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 12 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 13 with move_type in_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 14 with move_type in_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 15 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 16 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 17 with move_type out_refund and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 18 with move_type out_refund and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 19 with move_type in_refund and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 20 with move_type out_refund and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 21 with move_type out_refund and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 22 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:24,159 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 23 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,235 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 24 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,235 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 25 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,235 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 26 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,235 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 27 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,373 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 24 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,373 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 25 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,373 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 26 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,373 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 27 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,534 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 28 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,534 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 29 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,534 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 30 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,534 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 31 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,534 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 32 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,534 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 33 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,679 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 28 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,679 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 29 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,679 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 30 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,679 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 31 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,679 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 32 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:25,679 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 33 with move_type entry and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:26,656 28 WARNING ? odoo.modules.loading: Module account demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 387, in _tag_record
    raise Exception("Cannot update missing record %r" % xid)
Exception: Cannot update missing record 'analytic.analytic_plan_internal'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/account/demo/account_demo.xml:76, somewhere inside
<record id="analytic.analytic_plan_internal" model="account.analytic.plan">
            <field name="applicability_ids" eval="[                 Command.create({                     'business_domain': 'invoice',                     'account_prefix': '450000',                     'applicability': 'mandatory'})]"/>
        </record>

2026-06-23 17:51:26,707 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,715 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,723 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,731 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,739 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,746 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,754 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,762 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,770 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,777 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,785 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,794 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,802 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,811 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,820 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,830 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,839 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,847 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,855 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,862 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,869 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,876 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,883 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,891 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,900 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:26,909 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:27,130 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:28,070 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:28,106 28 WARNING ? odoo.models: method stock.picking._check_transfer_reason_required: @constrains parameter 'operation_code' is not writeable 

2026-06-23 17:51:30,008 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 34 with move_type out_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:30,008 28 WARNING ? odoo.addons.l10n_ve_invoice.models.account_move: Checking invoice_date_display constraint for move 35 with move_type in_invoice and company setting block_invoice_display_date_upper_than_date False 

2026-06-23 17:51:31,553 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_2172003 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,553 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_2172003 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,554 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_2172003 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,555 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_2172003 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,556 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_2172003 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,556 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_2172003 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,557 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_1151004 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,557 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_1151004 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,558 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_1151004 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,558 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_1151004 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,559 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_1151004 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:31,559 28 WARNING ? odoo.addons.account.models.chart_template: Failed when trying to recover account_activa_account_1151004 for field=account.tax.repartition.line.account_id 

2026-06-23 17:51:34,758 28 WARNING ? odoo.modules.loading: Module point_of_sale demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 273, in _tag_function
    _eval_xml(self, rec, env)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 197, in _eval_xml
    result = method(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/pos_sale/models/pos_config.py", line 30, in load_onboarding_furniture_scenario
    res = super().load_onboarding_furniture_scenario(with_demo_data)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/point_of_sale/models/pos_config.py", line 1187, in load_onboarding_furniture_scenario
    convert.convert_file(self._env_with_clean_context(), 'point_of_sale', 'data/orders_demo.xml', idref=None, mode='init', noupdate=True)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 616, in _tag_root
    raise ParseError(msg) from None  # Restart with "--log-handler odoo.tools.convert:DEBUG" for complete traceback
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/point_of_sale/data/orders_demo.xml:11
You have the IGTF configuration turned on, first configure the account and the percentage

View error context:
'-no context-'

2026-06-23 17:51:34,981 28 WARNING ? odoo.addons.l10n_ve_stock.models.stock_quant: Entering _apply_inventory method. 

2026-06-23 17:51:37,143 28 WARNING ? py.warnings: /home/odoo/src/user/l10n_ve_stock_account/models/sale_order.py:47: DeprecationWarning: Deprecated since 19.0, use self.env.context directly
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 189, in _force_demo
    force_demo(env)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 103, in force_demo
    load_demo(env, package, {}, 'init')
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 460, in _tag_record
    record = model._load_records([data], self.mode == 'update')
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5196, in _load_records
    records = self._load_records_create([data['values'] for data in to_create])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5103, in _load_records_create
    records = self.create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 443, in create
    res = super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1013, in create
    return super().create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4657, in create
    new_vals_list = self._prepare_create_values(vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4796, in _prepare_create_values
    vals = self._add_missing_default_values(vals)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1579, in _add_missing_default_values
    defaults = self.default_get(missing_defaults)
  File "/home/odoo/src/odoo/addons/utm/models/utm_mixin.py", line 27, in default_get
    values = super(UtmMixin, self).default_get(fields)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1307, in default_get
    defaults[name] = field.default(self)
  File "/home/odoo/src/user/l10n_ve_stock_account/models/sale_order.py", line 18, in <lambda>
    default=lambda self: self._default_document(),
  File "/home/odoo/src/user/l10n_ve_stock_account/models/sale_order.py", line 47, in _default_document
    partner = self.env["res.partner"].browse(self._context.get("default_partner_id"))
 

2026-06-23 17:51:38,560 28 WARNING ? odoo.modules.loading: Module sale demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5939, in ensure_one
    _id, = self._ids
    ^^^^
ValueError: not enough values to unpack (expected 1, got 0)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 273, in _tag_function
    _eval_xml(self, rec, env)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 197, in _eval_xml
    result = method(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 611, in action_confirm
    res = super().action_confirm()
          ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale_management/models/sale_order.py", line 129, in action_confirm
    res = super().action_confirm()
          ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1190, in action_confirm
    self.with_context(context)._action_confirm()
  File "/home/odoo/src/odoo/addons/sale_stock/models/sale_order.py", line 214, in _action_confirm
    self.order_line._action_launch_stock_rule()
  File "/home/odoo/src/odoo/addons/sale_stock/models/sale_order_line.py", line 413, in _action_launch_stock_rule
    pickings_to_confirm.action_confirm()
  File "/home/odoo/src/odoo/addons/stock/models/stock_picking.py", line 1192, in action_confirm
    self.move_ids.filtered(lambda move: move.state not in ('draft', 'cancel', 'done'))._trigger_scheduler()
  File "/home/odoo/src/odoo/addons/stock/models/stock_move.py", line 2493, in _trigger_scheduler
    orderpoints.with_context(origins=orderpoints_context_by_company[company])._procure_orderpoint_confirm(
  File "/home/odoo/src/odoo/addons/stock/models/stock_orderpoint.py", line 744, in _procure_orderpoint_confirm
    with self.env.cr.savepoint():
         ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 224, in savepoint
    return _FlushingSavepoint(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 134, in __init__
    cr.flush()
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 182, in flush
    self.transaction.flush()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 592, in flush
    self.default_env.flush_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 383, in flush_all
    self._recompute_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 376, in _recompute_all
    self[field.model_name]._recompute_field(field)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6960, in _recompute_field
    field.recompute(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 650, in _compute_amounts
    order.amount_untaxed = order.tax_totals['base_amount_currency']
                           ^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1744, in __get__
    self.compute_value(recs)
  File "/home/odoo/src/odoo/odoo/orm/fields_binary.py", line 142, in compute_value
    super().compute_value(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 317, in _compute_tax_totals
    order.with_context(ctx)._compute_tax_totals_base()
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 320, in _compute_tax_totals_base
    return super()._compute_tax_totals()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 808, in _compute_tax_totals
    order.tax_totals = AccountTax._get_tax_totals_summary(
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_igtf/models/account_tax.py", line 38, in _get_tax_totals_summary
    res = super()._get_tax_totals_summary(base_lines, currency, company, cash_rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_tax.py", line 105, in _get_tax_totals_summary
    self._round_base_lines_tax_details(foreign_lines, company_id)
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 2248, in _round_base_lines_tax_details
    tax_details[total_excluded_field] = currency.round(tax_details[f'raw_{total_excluded_field}'])
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_currency.py", line 222, in round
    self.ensure_one()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5942, in ensure_one
    raise ValueError("Expected singleton: %s" % self)
ValueError: Expected singleton: res.currency()

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/sale/data/sale_demo.xml:579, somewhere inside
<function model="sale.order" name="action_confirm" eval="[[         ref('sale_order_4'),         ref('sale_order_6'),         ref('sale_order_7'),         ref('sale_order_8'),         ref('sale_order_9'),         ref('sale_order_10'),         ref('sale_order_11'),         ref('sale_order_12'),         ref('sale_order_13'),         ref('sale_order_14'),         ref('sale_order_15'),         ref('sale_order_16'),         ref('sale_order_17'),         ref('sale_order_18'),         ref('portal_sale_order_2'),     ]]"/>

2026-06-23 17:51:38,684 28 WARNING ? odoo.modules.loading: Module delivery demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5939, in ensure_one
    _id, = self._ids
    ^^^^
ValueError: not enough values to unpack (expected 1, got 0)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 273, in _tag_function
    _eval_xml(self, rec, env)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 197, in _eval_xml
    result = method(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_default.py", line 118, in set
    self.create({
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_default.py", line 47, in create
    self.env.invalidate_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 365, in invalidate_all
    self.flush_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 383, in flush_all
    self._recompute_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 376, in _recompute_all
    self[field.model_name]._recompute_field(field)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6960, in _recompute_field
    field.recompute(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 661, in _compute_amount_signed
    order.amount_untaxed,
    ^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1665, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 650, in _compute_amounts
    order.amount_untaxed = order.tax_totals['base_amount_currency']
                           ^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1744, in __get__
    self.compute_value(recs)
  File "/home/odoo/src/odoo/odoo/orm/fields_binary.py", line 142, in compute_value
    super().compute_value(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 317, in _compute_tax_totals
    order.with_context(ctx)._compute_tax_totals_base()
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 320, in _compute_tax_totals_base
    return super()._compute_tax_totals()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 808, in _compute_tax_totals
    order.tax_totals = AccountTax._get_tax_totals_summary(
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_igtf/models/account_tax.py", line 38, in _get_tax_totals_summary
    res = super()._get_tax_totals_summary(base_lines, currency, company, cash_rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_tax.py", line 105, in _get_tax_totals_summary
    self._round_base_lines_tax_details(foreign_lines, company_id)
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 2248, in _round_base_lines_tax_details
    tax_details[total_excluded_field] = currency.round(tax_details[f'raw_{total_excluded_field}'])
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_currency.py", line 222, in round
    self.ensure_one()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5942, in ensure_one
    raise ValueError("Expected singleton: %s" % self)
ValueError: Expected singleton: res.currency()

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/delivery/data/delivery_demo.xml:66, somewhere inside
<function model="ir.default" name="set" eval="('res.partner', 'property_delivery_carrier_id', obj().env.ref('delivery.delivery_local_delivery').id)"/>

2026-06-23 17:51:38,695 28 WARNING ? odoo.modules.loading: Module sale_management demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5939, in ensure_one
    _id, = self._ids
    ^^^^
ValueError: not enough values to unpack (expected 1, got 0)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 460, in _tag_record
    record = model._load_records([data], self.mode == 'update')
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5173, in _load_records
    data['record']._load_records_write(data['values'])
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5094, in _load_records_write
    self.write(values)
  File "/home/odoo/src/odoo/addons/mail/models/discuss/res_groups.py", line 10, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_groups.py", line 193, in write
    self.env['ir.model.access'].call_cache_clearing_methods()
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2191, in call_cache_clearing_methods
    self.env.invalidate_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 365, in invalidate_all
    self.flush_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 383, in flush_all
    self._recompute_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 376, in _recompute_all
    self[field.model_name]._recompute_field(field)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6960, in _recompute_field
    field.recompute(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/pos_sale/models/sale_order.py", line 80, in _compute_amount_unpaid
    sale_order.amount_unpaid = max(sale_order.amount_total - total_invoices_paid - total_pos_paid - sale_order.amount_paid, 0.0)
                                   ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1665, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 650, in _compute_amounts
    order.amount_untaxed = order.tax_totals['base_amount_currency']
                           ^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1744, in __get__
    self.compute_value(recs)
  File "/home/odoo/src/odoo/odoo/orm/fields_binary.py", line 142, in compute_value
    super().compute_value(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 317, in _compute_tax_totals
    order.with_context(ctx)._compute_tax_totals_base()
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 320, in _compute_tax_totals_base
    return super()._compute_tax_totals()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 808, in _compute_tax_totals
    order.tax_totals = AccountTax._get_tax_totals_summary(
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_igtf/models/account_tax.py", line 38, in _get_tax_totals_summary
    res = super()._get_tax_totals_summary(base_lines, currency, company, cash_rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_tax.py", line 105, in _get_tax_totals_summary
    self._round_base_lines_tax_details(foreign_lines, company_id)
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 2248, in _round_base_lines_tax_details
    tax_details[total_excluded_field] = currency.round(tax_details[f'raw_{total_excluded_field}'])
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_currency.py", line 222, in round
    self.ensure_one()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5942, in ensure_one
    raise ValueError("Expected singleton: %s" % self)
ValueError: Expected singleton: res.currency()

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/sale_management/data/sale_order_template_demo.xml:4, somewhere inside
<record id="base.group_user" model="res.groups">
            <field name="implied_ids" eval="[(4, ref('sale_management.group_sale_order_template'))]"/>
        </record>

2026-06-23 17:51:38,704 28 WARNING ? odoo.modules.loading: Module sale_stock demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 387, in _tag_record
    raise Exception("Cannot update missing record %r" % xid)
Exception: Cannot update missing record 'sale.sale_order_1'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/sale_stock/data/sale_order_demo.xml:5, somewhere inside
<record id="sale.sale_order_1" model="sale.order">
            <field name="warehouse_id" ref="stock.warehouse0"/>
        </record>

2026-06-23 17:51:38,766 28 WARNING ? odoo.modules.loading: Module sale_pdf_quote_builder demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 387, in _tag_record
    raise Exception("Cannot update missing record %r" % xid)
Exception: Cannot update missing record 'sale_management.sale_order_template_1'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/sale_pdf_quote_builder/data/sale_pdf_quote_builder_demo.xml:61, somewhere inside
<record id="sale_management.sale_order_template_1" model="sale.order.template">
        <field name="quotation_document_ids" eval="[                 Command.link(ref('sale_pdf_header_demo_page')),                 Command.link(ref('sale_pdf_header_project_description_demo_page')),                 Command.link(ref('sale_pdf_footer_testimonials_demo_page')),                 Command.link(ref('sale_pdf_footer_terms_demo_page')),             ]"/>
    </record>

2026-06-23 17:51:38,790 28 WARNING ? odoo.modules.loading: Module spreadsheet_sale_management demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 387, in _tag_record
    raise Exception("Cannot update missing record %r" % xid)
Exception: Cannot update missing record 'sale_management.sale_order_template_1'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/enterprise/spreadsheet_sale_management/demo/sale_order_template_demo.xml:4, somewhere inside
<record id="sale_management.sale_order_template_1" model="sale.order.template">
        <field name="spreadsheet_template_id" ref="sale_order_spreadsheet_shipping_assembly_calculation"/>
    </record>

2026-06-23 17:51:38,801 28 WARNING ? odoo.modules.loading: Module stock_delivery demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 460, in _tag_record
    record = model._load_records([data], self.mode == 'update')
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5196, in _load_records
    records = self._load_records_create([data['values'] for data in to_create])
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5103, in _load_records_create
    records = self.create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 1339, in create
    records = super().create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/stock_picking.py", line 165, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/stock_picking.py", line 1129, in create
    pickings = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 43, in _create
    return super()._create(data_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.ForeignKeyViolation: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".


The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/stock_delivery/data/delivery_demo.xml:6, somewhere inside
<record id="outgoing_shipment_with_carrier_confirmed" model="stock.picking">
            <field name="picking_type_id" ref="stock.picking_type_out"/>
            <field name="origin">outgoing shipment</field>
            <field name="user_id"/>
            <field name="carrier_id" ref="delivery.delivery_carrier"/>
            <field name="partner_id" ref="base.res_partner_1"/>
            <field name="scheduled_date" eval="DateTime.today() - timedelta(days=3)"/>
            <field name="location_id" ref="stock.stock_location_stock"/>
            <field name="location_dest_id" ref="stock.stock_location_customers"/>
            <field name="move_ids" model="stock.move" eval="[(0, 0, {                 'product_id': ref('product.product_product_6'),                 'product_uom': ref('uom.product_uom_unit'),                 'product_uom_qty': 1.0,                 'picking_type_id': ref('stock.picking_type_out'),                 'location_id': ref('stock.stock_location_stock'),                 'location_dest_id': ref('stock.stock_location_customers'),             })]"/>
        </record>
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5939, in ensure_one
    _id, = self._ids
    ^^^^
ValueError: not enough values to unpack (expected 1, got 0)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 144, in __exit__
    next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 243, in __exit__
    self.commit()
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 562, in commit
    self.flush()
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 182, in flush
    self.transaction.flush()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 592, in flush
    self.default_env.flush_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 383, in flush_all
    self._recompute_all()
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 376, in _recompute_all
    self[field.model_name]._recompute_field(field)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6960, in _recompute_field
    field.recompute(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1891, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1861, in apply_except_missing
    func(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 203, in _compute_foreign_total_billed
    move.foreign_total_billed = move.tax_totals.get("total_amount_foreign_currency",0)
                                ^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1744, in __get__
    self.compute_value(recs)
  File "/home/odoo/src/odoo/odoo/orm/fields_binary.py", line 142, in compute_value
    super().compute_value(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1966, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 317, in _compute_tax_totals
    order.with_context(ctx)._compute_tax_totals_base()
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 320, in _compute_tax_totals_base
    return super()._compute_tax_totals()
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 808, in _compute_tax_totals
    order.tax_totals = AccountTax._get_tax_totals_summary(
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_igtf/models/account_tax.py", line 38, in _get_tax_totals_summary
    res = super()._get_tax_totals_summary(base_lines, currency, company, cash_rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_tax.py", line 105, in _get_tax_totals_summary
    self._round_base_lines_tax_details(foreign_lines, company_id)
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 2248, in _round_base_lines_tax_details
    tax_details[total_excluded_field] = currency.round(tax_details[f'raw_{total_excluded_field}'])
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_currency.py", line 222, in round
    self.ensure_one()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5942, in ensure_one
    raise ValueError("Expected singleton: %s" % self)
ValueError: Expected singleton: res.currency()
odoo-bin process returned error code 1. Please check install.log