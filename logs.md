----------------------------- ERRORS -----------------------------------------
2026-06-23 19:01:25,039 21 INFO tecnologiaserviplus-test-19-main-33951738 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 19:02:33,864 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: <MagicMock name='post().text' id='138554079412048'> 

2026-06-23 19:02:34,241 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-06-23 19:02:36,231 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.sql_db: bad query: b'INSERT INTO "account_payment" ("block_change_partner_after_post", "company_id", "create_date", "create_uid", "currency_id", "date", "foreign_currency_id", "foreign_inverse_rate", "foreign_rate", "is_retention", "journal_id", "keep_alter_value_vef", "partner_id", "partner_type", "payment_method_id", "payment_type", "payment_type_retention", "retention_id", "state", "write_date", "write_uid") VALUES (false, 1, \'2026-06-23T19:02:35.388354\'::timestamp, 1, 2, \'2026-06-23\'::date, 1, \'0.000000000000000\', \'1.000000\', true, NULL, false, 23, \'supplier\', (2), \'outbound\', \'iva\', 1, \'draft\', \'2026-06-23T19:02:35.388354\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (1, null, null, null, 1, null, null, null, 2, 2, 23, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 1, iva, null, t, null).
 

2026-06-23 19:02:36,235 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_01_create_retention_iva_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 255, in test_01_create_retention_iva_success
    retention_iva = self._create_retention("iva", account_move)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 233, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 699, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 617, in _create_payments_for_iva_supplier
    payment = Payment.create(payment_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_payment.py", line 147, in create
    payments = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 906, in create
    payments = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (1, null, null, null, 1, null, null, null, 2, 2, 23, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 1, iva, null, t, null).

 

2026-06-23 19:02:36,546 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.sql_db: bad query: b'INSERT INTO "account_payment" ("block_change_partner_after_post", "company_id", "create_date", "create_uid", "currency_id", "date", "foreign_currency_id", "foreign_inverse_rate", "foreign_rate", "is_retention", "journal_id", "keep_alter_value_vef", "partner_id", "partner_type", "payment_method_id", "payment_type", "payment_type_retention", "state", "write_date", "write_uid") VALUES (false, 1, \'2026-06-23T19:02:35.388354\'::timestamp, 1, 2, \'2026-06-23\'::date, 1, \'0.000000000000000\', \'5.000000\', true, NULL, false, 24, \'supplier\', 2, \'outbound\', \'islr\', \'draft\', \'2026-06-23T19:02:35.388354\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (2, null, null, null, 1, null, null, null, 2, 2, 24, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 5.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, null, islr, null, t, null).
 

2026-06-23 19:02:36,549 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_02_create_retention_islr_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 264, in test_02_create_retention_islr_success
    retention_islr = self._create_retention("islr", account_move)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 233, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 716, in action_post
    payments = retention.create_payment_from_retention_form()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 938, in create_payment_from_retention_form
    payments += Payment.create(vals)
                ^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_payment.py", line 147, in create
    payments = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 906, in create
    payments = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (2, null, null, null, 1, null, null, null, 2, 2, 24, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 5.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, null, islr, null, t, null).

 

2026-06-23 19:02:36,865 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.sql_db: bad query: b'INSERT INTO "account_payment" ("block_change_partner_after_post", "company_id", "create_date", "create_uid", "currency_id", "date", "foreign_currency_id", "foreign_inverse_rate", "foreign_rate", "is_retention", "journal_id", "keep_alter_value_vef", "partner_id", "partner_type", "payment_method_id", "payment_type", "payment_type_retention", "retention_id", "state", "write_date", "write_uid") VALUES (false, 1, \'2026-06-23T19:02:35.388354\'::timestamp, 1, 2, \'2026-06-23\'::date, 1, \'0.000000000000000\', \'1.000000\', true, NULL, false, 25, \'supplier\', (2), \'outbound\', \'iva\', 3, \'draft\', \'2026-06-23T19:02:35.388354\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (3, null, null, null, 1, null, null, null, 2, 2, 25, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 3, iva, null, t, null).
 

2026-06-23 19:02:36,867 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_03_query_numbering_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 291, in test_03_query_numbering_success
    retention = self._create_retention("iva", account_move)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 233, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 699, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 617, in _create_payments_for_iva_supplier
    payment = Payment.create(payment_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_payment.py", line 147, in create
    payments = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 906, in create
    payments = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (3, null, null, null, 1, null, null, null, 2, 2, 25, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 3, iva, null, t, null).

 

2026-06-23 19:02:37,168 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.sql_db: bad query: b'INSERT INTO "account_payment" ("block_change_partner_after_post", "company_id", "create_date", "create_uid", "currency_id", "date", "foreign_currency_id", "foreign_inverse_rate", "foreign_rate", "is_retention", "journal_id", "keep_alter_value_vef", "partner_id", "partner_type", "payment_method_id", "payment_type", "payment_type_retention", "retention_id", "state", "write_date", "write_uid") VALUES (false, 1, \'2026-06-23T19:02:35.388354\'::timestamp, 1, 2, \'2026-06-23\'::date, 1, \'0.000000000000000\', \'1.000000\', true, NULL, false, 26, \'supplier\', (2), \'outbound\', \'iva\', 4, \'draft\', \'2026-06-23T19:02:35.388354\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (4, null, null, null, 1, null, null, null, 2, 2, 26, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 4, iva, null, t, null).
 

2026-06-23 19:02:37,170 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_04_get_last_document_number_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 310, in test_04_get_last_document_number_success
    retention = self._create_retention("iva", account_move)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 233, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 699, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 617, in _create_payments_for_iva_supplier
    payment = Payment.create(payment_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_payment.py", line 147, in create
    payments = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 906, in create
    payments = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (4, null, null, null, 1, null, null, null, 2, 2, 26, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 4, iva, null, t, null).

 

2026-06-23 19:02:37,496 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.sql_db: bad query: b'INSERT INTO "account_payment" ("block_change_partner_after_post", "company_id", "create_date", "create_uid", "currency_id", "date", "foreign_currency_id", "foreign_inverse_rate", "foreign_rate", "is_retention", "journal_id", "keep_alter_value_vef", "partner_id", "partner_type", "payment_method_id", "payment_type", "payment_type_retention", "retention_id", "state", "write_date", "write_uid") VALUES (false, 1, \'2026-06-23T19:02:35.388354\'::timestamp, 1, 2, \'2026-06-23\'::date, 1, \'0.000000000000000\', \'1.000000\', true, NULL, false, 27, \'supplier\', (2), \'outbound\', \'iva\', 5, \'draft\', \'2026-06-23T19:02:35.388354\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (5, null, null, null, 1, null, null, null, 2, 2, 27, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 5, iva, null, t, null).
 

2026-06-23 19:02:37,498 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_05_generate_document_data_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 342, in test_05_generate_document_data_success
    retention = self._create_retention("iva", account_move)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 233, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 699, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 617, in _create_payments_for_iva_supplier
    payment = Payment.create(payment_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_payment.py", line 147, in create
    payments = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 906, in create
    payments = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "journal_id" of relation "account_payment" violates not-null constraint
DETAIL:  Failing row contains (5, null, null, null, 1, null, null, null, 2, 2, 27, null, null, 1, 1, null, draft, outbound, supplier, null, null, 2026-06-23, null, null, null, null, null, 2026-06-23 19:02:35.388354, 2026-06-23 19:02:35.388354, null, null, null, null, null, null, 1, null, 1.000000, 0.000000000000000, null, null, null, null, f, null, null, null, null, f, null, null, 5, iva, null, t, null).

 

2026-06-23 19:02:37,499 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-06-23 19:02:37,695 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 5 errors of 21 tests 

2026-06-23 19:02:47,470 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.modules.loading: At least one test failed when loading the modules. 

2026-06-23 19:03:15,467 21 ERROR tecnologiaserviplus-test-19-main-33951738 odoo.tests.result: 0 failed, 5 error(s) of 22 tests when loading database 'tecnologiaserviplus-test-19-main-33951738' 

2026-06-23 19:03:48,327 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-06-23 19:03:48,438 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-23T19:03:23.691669\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 32, NULL, 2, \'0\', \'2026-06-23T19:03:48\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-23T19:03:23.691669\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".