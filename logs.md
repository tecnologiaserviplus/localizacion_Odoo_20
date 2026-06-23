--------------------------------------- ERRORS -----------------------------------------


2026-06-23 19:48:24,395 21 INFO tecnologiaserviplus-test-19-main-33953595 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 19:49:36,531 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: <MagicMock name='post().text' id='133646500771168'> 

2026-06-23 19:49:36,925 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-06-23 19:49:38,230 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_01_create_retention_iva_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 915, in __get_field
    field = model._fields[field_name]
            ~~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'company_id'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 55, in setUp
    outstanding_account = self.env['account.account'].search([
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1378, in search
    return self.search_fetch(domain, [], offset=offset, limit=limit, order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1408, in search_fetch
    query = self._search(domain, offset=offset, limit=limit, order=order or self._order)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5366, in _search
    domain = domain.optimize_full(self)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 446, in optimize_full
    return self._optimize(model, OptimizationLevel.FULL)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in _optimize_step
    children = self._flatten(child._optimize(model, level) for child in self.children)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 609, in _flatten
    for child in children:
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in <genexpr>
    children = self._flatten(child._optimize(model, level) for child in self.children)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 939, in _optimize_step
    field, property_name = self.__get_field(model)
                           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 917, in __get_field
    self._raise("Invalid field %s.%s", model._name, field_name)
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 902, in _raise
    raise error(message % (*args, self.field_expr, self.operator, self.value))
ValueError: Invalid field account.account.company_id in condition ('company_id', '=', 1)
 

2026-06-23 19:49:38,297 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_02_create_retention_islr_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 915, in __get_field
    field = model._fields[field_name]
            ~~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'company_id'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 55, in setUp
    outstanding_account = self.env['account.account'].search([
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1378, in search
    return self.search_fetch(domain, [], offset=offset, limit=limit, order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1408, in search_fetch
    query = self._search(domain, offset=offset, limit=limit, order=order or self._order)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5366, in _search
    domain = domain.optimize_full(self)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 446, in optimize_full
    return self._optimize(model, OptimizationLevel.FULL)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in _optimize_step
    children = self._flatten(child._optimize(model, level) for child in self.children)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 609, in _flatten
    for child in children:
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in <genexpr>
    children = self._flatten(child._optimize(model, level) for child in self.children)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 939, in _optimize_step
    field, property_name = self.__get_field(model)
                           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 917, in __get_field
    self._raise("Invalid field %s.%s", model._name, field_name)
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 902, in _raise
    raise error(message % (*args, self.field_expr, self.operator, self.value))
ValueError: Invalid field account.account.company_id in condition ('company_id', '=', 1)
 

2026-06-23 19:49:38,363 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_03_query_numbering_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 915, in __get_field
    field = model._fields[field_name]
            ~~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'company_id'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 55, in setUp
    outstanding_account = self.env['account.account'].search([
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1378, in search
    return self.search_fetch(domain, [], offset=offset, limit=limit, order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1408, in search_fetch
    query = self._search(domain, offset=offset, limit=limit, order=order or self._order)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5366, in _search
    domain = domain.optimize_full(self)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 446, in optimize_full
    return self._optimize(model, OptimizationLevel.FULL)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in _optimize_step
    children = self._flatten(child._optimize(model, level) for child in self.children)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 609, in _flatten
    for child in children:
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in <genexpr>
    children = self._flatten(child._optimize(model, level) for child in self.children)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 939, in _optimize_step
    field, property_name = self.__get_field(model)
                           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 917, in __get_field
    self._raise("Invalid field %s.%s", model._name, field_name)
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 902, in _raise
    raise error(message % (*args, self.field_expr, self.operator, self.value))
ValueError: Invalid field account.account.company_id in condition ('company_id', '=', 1)
 

2026-06-23 19:49:38,427 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_04_get_last_document_number_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 915, in __get_field
    field = model._fields[field_name]
            ~~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'company_id'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 55, in setUp
    outstanding_account = self.env['account.account'].search([
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1378, in search
    return self.search_fetch(domain, [], offset=offset, limit=limit, order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1408, in search_fetch
    query = self._search(domain, offset=offset, limit=limit, order=order or self._order)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5366, in _search
    domain = domain.optimize_full(self)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 446, in optimize_full
    return self._optimize(model, OptimizationLevel.FULL)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in _optimize_step
    children = self._flatten(child._optimize(model, level) for child in self.children)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 609, in _flatten
    for child in children:
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in <genexpr>
    children = self._flatten(child._optimize(model, level) for child in self.children)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 939, in _optimize_step
    field, property_name = self.__get_field(model)
                           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 917, in __get_field
    self._raise("Invalid field %s.%s", model._name, field_name)
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 902, in _raise
    raise error(message % (*args, self.field_expr, self.operator, self.value))
ValueError: Invalid field account.account.company_id in condition ('company_id', '=', 1)
 

2026-06-23 19:49:38,494 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.addons.l10n_ve_invoice_digital.tests.test_account_retention: ERROR: TestAccumulatedRate.test_05_generate_document_data_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 915, in __get_field
    field = model._fields[field_name]
            ~~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'company_id'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_retention.py", line 55, in setUp
    outstanding_account = self.env['account.account'].search([
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1378, in search
    return self.search_fetch(domain, [], offset=offset, limit=limit, order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1408, in search_fetch
    query = self._search(domain, offset=offset, limit=limit, order=order or self._order)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5366, in _search
    domain = domain.optimize_full(self)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 446, in optimize_full
    return self._optimize(model, OptimizationLevel.FULL)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in _optimize_step
    children = self._flatten(child._optimize(model, level) for child in self.children)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 609, in _flatten
    for child in children:
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 654, in <genexpr>
    children = self._flatten(child._optimize(model, level) for child in self.children)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 460, in _optimize
    previous, domain = domain, domain._optimize_step(model, next_level)
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 939, in _optimize_step
    field, property_name = self.__get_field(model)
                           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 917, in __get_field
    self._raise("Invalid field %s.%s", model._name, field_name)
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 902, in _raise
    raise error(message % (*args, self.field_expr, self.operator, self.value))
ValueError: Invalid field account.account.company_id in condition ('company_id', '=', 1)
 

2026-06-23 19:49:38,496 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-06-23 19:49:38,706 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 5 errors of 21 tests 

2026-06-23 19:49:48,373 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.modules.loading: At least one test failed when loading the modules. 

2026-06-23 19:50:16,661 21 ERROR tecnologiaserviplus-test-19-main-33953595 odoo.tests.result: 0 failed, 5 error(s) of 22 tests when loading database 'tecnologiaserviplus-test-19-main-33953595' 

2026-06-23 19:50:50,421 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-06-23 19:50:50,537 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-23T19:50:24.679098\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 27, NULL, 2, \'0\', \'2026-06-23T19:50:50\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-23T19:50:24.679098\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".