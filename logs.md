22/06/2026 16:37:57	ERROR	server	ERROR: TestSaleOrderInvoiceStatus.test_01_partially_billed_status
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_sale/tests/test_sale_order_invoice_status.py", line 44, in test_01_partially_billed_status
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4657, in create
    new_vals_list = self._prepare_create_values(vals_list)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4810, in _prepare_create_values
    self._add_precomputed_values(result_vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4845, in _add_precomputed_values
    vals[fname] = field.convert_to_write(record[fname], self)
                                         ~~~~~~^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6688, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1744, in __get__
    self.compute_value(recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1915, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4954, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 886, in _compute_journal_id
    move.journal_id = move._search_default_journal()
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 922, in _search_default_journal
    raise UserError(error_msg)
odoo.exceptions.UserError: No journal could be found in company My Company for any of those types: sale
22/06/2026 16:37:57	ERROR	server	Module l10n_ve_sale: 0 failures, 1 errors of 1 tests
22/06/2026 16:38:00	ERROR	server	bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:38:00.107880\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 1, \'sale\', \'2026-06-22T20:38:00.107880\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (1, 1, 1, 1, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).
22/06/2026 16:38:00	ERROR	server	ERROR: TestAccountMoveApiCalls.test_01_query_numbering_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 177, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 668, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (1, 1, 1, 1, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).

22/06/2026 16:38:00	ERROR	server	bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:38:00.107880\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 2, \'sale\', \'2026-06-22T20:38:00.107880\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (2, 1, 1, 2, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).
22/06/2026 16:38:00	ERROR	server	ERROR: TestAccountMoveApiCalls.test_02_get_last_document_number_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 177, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 668, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (2, 1, 1, 2, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).

22/06/2026 16:38:00	ERROR	server	bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:38:00.107880\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 3, \'sale\', \'2026-06-22T20:38:00.107880\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (3, 1, 1, 3, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).
22/06/2026 16:38:00	ERROR	server	ERROR: TestAccountMoveApiCalls.test_03_generate_document_data_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 177, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 668, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (3, 1, 1, 3, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).

22/06/2026 16:38:00	ERROR	server	bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:38:00.107880\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 4, \'sale\', \'2026-06-22T20:38:00.107880\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (4, 1, 1, 4, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).
22/06/2026 16:38:00	ERROR	server	ERROR: TestAccountMoveApiCalls.test_04_generate_document_digital_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 177, in setUp
    self.tax_iva16 = self.env['account.tax'].create({
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_tax.py", line 668, in create
    taxes = super(AccountTax, self.with_context(context)).create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (4, 1, 1, 4, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:38:00.10788, 2026-06-22 20:38:00.10788, null, null, 0).

22/06/2026 16:38:00	ERROR	server	Test suite halted: max failed tests already reached (5). Remaining tests will be skipped.
22/06/2026 16:38:01	ERROR	server	Module l10n_ve_invoice_digital: 0 failures, 4 errors of 4 tests
22/06/2026 16:38:10	ERROR	server	At least one test failed when loading the modules.
22/06/2026 16:38:39	ERROR	server	0 failed, 5 error(s) of 5 tests when loading database 'tecnologiaserviplus-test-19-main-33895326'