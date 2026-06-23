--------------------------------------- ERRORS -----------------------------------------


2026-06-23 19:40:53,806 21 INFO tecnologiaserviplus-test-19-main-33953268 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 19:42:03,848 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: <MagicMock name='post().text' id='134090849704688'> 

2026-06-23 19:42:04,219 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-06-23 19:42:06,238 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_01_create_retention_iva_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 277, in test_01_create_retention_iva_success
    retention_iva = self._create_retention("iva", account_move)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 255, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 711, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 623, in _create_payments_for_iva_supplier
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
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 914, in create
    outstanding_account = pay._get_outstanding_account(pay.payment_type)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 944, in _get_outstanding_account
    raise UserError(_("No outstanding account could be found to make the payment"))
odoo.exceptions.UserError: No outstanding account could be found to make the payment
 

2026-06-23 19:42:06,587 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_02_create_retention_islr_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 286, in test_02_create_retention_islr_success
    retention_islr = self._create_retention("islr", account_move)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 255, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 728, in action_post
    payments = retention.create_payment_from_retention_form()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 960, in create_payment_from_retention_form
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
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 914, in create
    outstanding_account = pay._get_outstanding_account(pay.payment_type)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 944, in _get_outstanding_account
    raise UserError(_("No outstanding account could be found to make the payment"))
odoo.exceptions.UserError: No outstanding account could be found to make the payment
 

2026-06-23 19:42:06,943 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_03_query_numbering_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 313, in test_03_query_numbering_success
    retention = self._create_retention("iva", account_move)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 255, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 711, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 623, in _create_payments_for_iva_supplier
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
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 914, in create
    outstanding_account = pay._get_outstanding_account(pay.payment_type)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 944, in _get_outstanding_account
    raise UserError(_("No outstanding account could be found to make the payment"))
odoo.exceptions.UserError: No outstanding account could be found to make the payment
 

2026-06-23 19:42:07,319 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_04_get_last_document_number_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 332, in test_04_get_last_document_number_success
    retention = self._create_retention("iva", account_move)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 255, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 711, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 623, in _create_payments_for_iva_supplier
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
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 914, in create
    outstanding_account = pay._get_outstanding_account(pay.payment_type)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 944, in _get_outstanding_account
    raise UserError(_("No outstanding account could be found to make the payment"))
odoo.exceptions.UserError: No outstanding account could be found to make the payment
 

2026-06-23 19:42:07,676 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_05_generate_document_data_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 364, in test_05_generate_document_data_success
    retention = self._create_retention("iva", account_move)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 255, in _create_retention
    retention.action_post()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 711, in action_post
    self._create_payments_from_retention_lines()
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 557, in _create_payments_from_retention_lines
    self._create_payments_for_iva_supplier(
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/account_retention.py", line 623, in _create_payments_for_iva_supplier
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
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 914, in create
    outstanding_account = pay._get_outstanding_account(pay.payment_type)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_payment.py", line 944, in _get_outstanding_account
    raise UserError(_("No outstanding account could be found to make the payment"))
odoo.exceptions.UserError: No outstanding account could be found to make the payment
 

2026-06-23 19:42:07,678 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-06-23 19:42:07,876 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 5 errors of 21 tests 

2026-06-23 19:42:17,508 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.modules.loading: At least one test failed when loading the modules. 

2026-06-23 19:42:45,439 21 ERROR tecnologiaserviplus-test-19-main-33953268 odoo.tests.result: 0 failed, 5 error(s) of 22 tests when loading database 'tecnologiaserviplus-test-19-main-33953268' 

2026-06-23 19:43:18,631 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-06-23 19:43:18,739 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-23T19:42:53.674424\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 32, NULL, 2, \'0\', \'2026-06-23T19:43:18\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-23T19:42:53.674424\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".