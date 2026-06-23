----------------------------- ERRORS -----------------------------------------
2026-06-23 18:45:11,697 21 INFO tecnologiaserviplus-test-19-main-33951109 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 18:46:24,137 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: <MagicMock name='post().text' id='136034014494448'> 

2026-06-23 18:46:24,535 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-06-23 18:46:25,875 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:46:25.705853\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-23T18:46:25.705853\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (17, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).
 

2026-06-23 18:46:25,878 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_01_create_retention_iva_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 139, in setUp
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
DETAIL:  Failing row contains (17, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).

 

2026-06-23 18:46:25,969 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:46:25.705853\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-23T18:46:25.705853\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (18, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).
 

2026-06-23 18:46:25,971 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_02_create_retention_islr_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 139, in setUp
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
DETAIL:  Failing row contains (18, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).

 

2026-06-23 18:46:26,063 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:46:25.705853\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-23T18:46:25.705853\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (19, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).
 

2026-06-23 18:46:26,066 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_03_query_numbering_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 139, in setUp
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
DETAIL:  Failing row contains (19, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).

 

2026-06-23 18:46:26,158 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:46:25.705853\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-23T18:46:25.705853\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (20, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).
 

2026-06-23 18:46:26,163 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_04_get_last_document_number_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 139, in setUp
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
DETAIL:  Failing row contains (20, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).

 

2026-06-23 18:46:26,253 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:46:25.705853\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', NULL, \'sale\', \'2026-06-23T18:46:25.705853\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "tax_group_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (21, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).
 

2026-06-23 18:46:26,255 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_05_generate_document_data_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 139, in setUp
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
DETAIL:  Failing row contains (21, 1, 1, null, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:46:25.705853, 2026-06-23 18:46:25.705853, null, null, 0).

 

2026-06-23 18:46:26,257 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-06-23 18:46:26,450 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 5 errors of 21 tests 

2026-06-23 18:46:36,461 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.modules.loading: At least one test failed when loading the modules. 

2026-06-23 18:47:04,963 21 ERROR tecnologiaserviplus-test-19-main-33951109 odoo.tests.result: 0 failed, 5 error(s) of 22 tests when loading database 'tecnologiaserviplus-test-19-main-33951109' 

2026-06-23 18:47:39,374 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-06-23 18:47:39,489 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-23T18:47:13.473732\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 32, NULL, 2, \'0\', \'2026-06-23T18:47:39\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-23T18:47:13.473732\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".