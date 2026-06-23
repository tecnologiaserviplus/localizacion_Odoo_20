----------------------------- ERRORS -----------------------------------------
2026-06-23 18:51:21,082 21 INFO tecnologiaserviplus-test-19-main-33951360 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 18:52:33,268 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: <MagicMock name='post().text' id='129665110952512'> 

2026-06-23 18:52:33,683 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-06-23 18:52:35,223 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:52:35.057238\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 17, \'sale\', \'2026-06-23T18:52:35.057238\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (17, 1, 1, 17, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).
 

2026-06-23 18:52:35,231 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_01_create_retention_iva_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 143, in setUp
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
DETAIL:  Failing row contains (17, 1, 1, 17, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).

 

2026-06-23 18:52:35,339 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:52:35.057238\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 18, \'sale\', \'2026-06-23T18:52:35.057238\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (18, 1, 1, 18, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).
 

2026-06-23 18:52:35,341 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_02_create_retention_islr_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 143, in setUp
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
DETAIL:  Failing row contains (18, 1, 1, 18, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).

 

2026-06-23 18:52:35,434 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:52:35.057238\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 19, \'sale\', \'2026-06-23T18:52:35.057238\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (19, 1, 1, 19, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).
 

2026-06-23 18:52:35,437 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_03_query_numbering_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 143, in setUp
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
DETAIL:  Failing row contains (19, 1, 1, 19, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).

 

2026-06-23 18:52:35,531 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:52:35.057238\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 20, \'sale\', \'2026-06-23T18:52:35.057238\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (20, 1, 1, 20, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).
 

2026-06-23 18:52:35,535 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_04_get_last_document_number_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 143, in setUp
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
DETAIL:  Failing row contains (20, 1, 1, 20, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).

 

2026-06-23 18:52:35,640 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.sql_db: bad query: b'INSERT INTO "account_tax" ("active", "amount", "amount_type", "company_id", "country_id", "create_date", "create_uid", "fiscal_code", "include_base_amount", "is_base_affected", "is_domestic", "name", "sequence", "tax_exigibility", "tax_group_id", "type_tax_use", "write_date", "write_uid") VALUES (true, \'16.0000\', \'percent\', 1, NULL, \'2026-06-23T18:52:35.057238\'::timestamp, 1, 0, false, true, true, \'{"en_US": "IVA 16%"}\', 1, \'on_invoice\', 21, \'sale\', \'2026-06-23T18:52:35.057238\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "country_id" of relation "account_tax" violates not-null constraint
DETAIL:  Failing row contains (21, 1, 1, 21, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).
 

2026-06-23 18:52:35,643 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_05_generate_document_data_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 143, in setUp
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
DETAIL:  Failing row contains (21, 1, 1, 21, null, null, 1, 1, sale, null, percent, null, on_invoice, {"en_US": "IVA 16%"}, null, null, null, 16.0000, t, t, f, t, null, 2026-06-23 18:52:35.057238, 2026-06-23 18:52:35.057238, null, null, 0).

 

2026-06-23 18:52:35,644 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-06-23 18:52:35,841 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 5 errors of 21 tests 

2026-06-23 18:52:46,150 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.modules.loading: At least one test failed when loading the modules. 

2026-06-23 18:53:14,750 21 ERROR tecnologiaserviplus-test-19-main-33951360 odoo.tests.result: 0 failed, 5 error(s) of 22 tests when loading database 'tecnologiaserviplus-test-19-main-33951360' 

2026-06-23 18:53:48,617 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-06-23 18:53:48,739 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-23T18:53:23.067915\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 32, NULL, 2, \'0\', \'2026-06-23T18:53:48\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-23T18:53:23.067915\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".