install.log
ERROR
2026-09-30 18:37:05,032 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:37:05,551 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-09-30 18:37:13,596 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:37:14,241 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-09-30 18:37:17,189 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_03_generate_document_data_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 234, in test_03_generate_document_data_success
    response = outgoing_int_picking.generate_document_data(document_number, document_type)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 98, in generate_document_data
    details_items = self.get_item_details()
                    ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 234, in get_item_details
    for line in record.move_ids_without_package:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'stock.picking' object has no attribute 'move_ids_without_package'
 

2026-09-30 18:37:17,870 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_04_create_stock_picking
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 243, in test_04_create_stock_picking
    outgoing_int_picking.button_validate()
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 31, in button_validate
    record.generate_document_digital()
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 50, in generate_document_digital
    self.generate_document_data(document_number, DOCUMENT_TYPE)
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 98, in generate_document_data
    details_items = self.get_item_details()
                    ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 234, in get_item_details
    for line in record.move_ids_without_package:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'stock.picking' object has no attribute 'move_ids_without_package'
 

2026-09-30 18:37:18,551 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_05_create_stock_picking
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 253, in test_05_create_stock_picking
    outgoing_out_picking.button_validate()
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 31, in button_validate
    record.generate_document_digital()
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 50, in generate_document_digital
    self.generate_document_data(document_number, DOCUMENT_TYPE)
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 98, in generate_document_data
    details_items = self.get_item_details()
                    ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/stock_picking.py", line 234, in get_item_details
    for line in record.move_ids_without_package:
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'stock.picking' object has no attribute 'move_ids_without_package'
 

2026-09-30 18:37:21,965 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:37:22,586 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: Error in the API response: Error en la petición 
None 

2026-09-30 18:37:22,822 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 3 errors of 43 tests 

2026-09-30 18:37:32,812 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.modules.loading: At least one test failed when loading the modules. 

2026-09-30 18:38:02,061 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_account_fiscalyear_closing.tests.test_account_fiscalyear_closing: ERROR: TestAccountFiscalyearClosing.test_calculate
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_account_fiscalyear_closing/tests/test_account_fiscalyear_closing.py", line 83, in test_calculate
    move = self.env["account.move"].create({
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3898, in create
    raise UserError(_('You cannot create a move already in the posted state. Please create a draft move and post it after.'))
odoo.exceptions.UserError: You cannot create a move already in the posted state. Please create a draft move and post it after.
 

2026-09-30 18:38:02,641 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.addons.l10n_ve_account_fiscalyear_closing.tests.test_account_fiscalyear_closing: ERROR: TestAccountFiscalyearClosing.test_mapping_move_lines_get
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 915, in __get_field
    field = model._fields[field_name]
            ~~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'company_id'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_account_fiscalyear_closing/tests/test_account_fiscalyear_closing.py", line 67, in test_mapping_move_lines_get
    move_lines, rate = self.config._mapping_move_lines_get(self.account_income.code, self.mapping)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_account_fiscalyear_closing/models/account_fiscalyear_closing.py", line 108, in _mapping_move_lines_get
    .search(
     ^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1391, in search
    return self.search_fetch(domain, [], offset=offset, limit=limit, order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1421, in search_fetch
    query = self._search(domain, offset=offset, limit=limit, order=order or self._order)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5379, in _search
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
 

2026-09-30 18:38:02,643 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 18:38:02,649 21 ERROR tecnologiaserviplus-test-19-main-38988256 odoo.tests.result: 0 failed, 5 error(s) of 53 tests when loading database 'tecnologiaserviplus-test-19-main-38988256' 

2026-09-30 18:38:38,312 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 18:38:38,427 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T18:38:11.284767\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 64, NULL, 2, \'0\', \'2026-09-30T18:38:38\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T18:38:11.284767\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".