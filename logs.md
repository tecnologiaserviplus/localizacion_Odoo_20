2026-06-22 20:17:34,503 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: Starting TestAccountMoveApiCalls.test_01_query_numbering_success ... 

2026-06-22 20:17:34,744 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:17:34.503617\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-22T20:17:34.503617\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (1, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).
 

2026-06-22 20:17:34,756 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ====================================================================== 

2026-06-22 20:17:34,756 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_01_query_numbering_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 173, in setUp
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
psycopg2.errors.NotNullViolation: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (1, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).

 

2026-06-22 20:17:34,759 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: Starting TestAccountMoveApiCalls.test_02_get_last_document_number_success ... 

2026-06-22 20:17:34,981 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:17:34.503617\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-22T20:17:34.503617\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (2, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).
 

2026-06-22 20:17:34,983 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ====================================================================== 

2026-06-22 20:17:34,983 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_02_get_last_document_number_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 173, in setUp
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
psycopg2.errors.NotNullViolation: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (2, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).

 

2026-06-22 20:17:34,985 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: Starting TestAccountMoveApiCalls.test_03_generate_document_data_success ... 

2026-06-22 20:17:35,169 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:17:34.503617\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-22T20:17:34.503617\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (3, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).
 

2026-06-22 20:17:35,172 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ====================================================================== 

2026-06-22 20:17:35,172 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_03_generate_document_data_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 173, in setUp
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
psycopg2.errors.NotNullViolation: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (3, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).

 

2026-06-22 20:17:35,174 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: Starting TestAccountMoveApiCalls.test_04_generate_document_digital_success ... 

2026-06-22 20:17:35,360 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-22T20:17:34.503617\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-22T20:17:34.503617\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (4, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).
 

2026-06-22 20:17:35,366 21 INFO tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ====================================================================== 

2026-06-22 20:17:35,366 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_04_generate_document_digital_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 173, in setUp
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
psycopg2.errors.NotNullViolation: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (4, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-22 20:17:34.503617, 2026-06-22 20:17:34.503617, null, null, 0).

 

2026-06-22 20:17:35,368 21 ERROR tecnologiaserviplus-test-19-main-33894437 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 