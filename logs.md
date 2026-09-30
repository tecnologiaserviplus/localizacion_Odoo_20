2026-09-30 18:25:43,554 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:25:44,064 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-09-30 18:25:52,511 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 18:25:53,204 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-09-30 18:25:54,957 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_01_query_numbering_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6088, in _update_cache
    field_values = [(fields[name], value) for name, value in values.items() if name != 'id']
                     ~~~~~~^^^^^^
KeyError: 'name'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 190, in test_01_query_numbering_success
    outgoing_int_picking = self.create_picking()
                           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 130, in create_picking
    return self.StockPicking.create({
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 1339, in create
    records = super().create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/stock_picking.py", line 165, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/stock_picking.py", line 1137, in create
    pickings = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4663, in create
    new_vals_list = self._prepare_create_values(vals_list)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4816, in _prepare_create_values
    self._add_precomputed_values(result_vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in _add_precomputed_values
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in <genexpr>
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
                                     ^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6094, in _update_cache
    value = field.convert_to_cache(value, self, validate)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 615, in convert_to_cache
    ids.add(comodel.new(command[2], ref=command[1]).id)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6090, in _update_cache
    raise ValueError("Invalid field %r on model %r" % (e.args[0], self._name))
ValueError: Invalid field 'name' on model 'stock.move'
 

2026-09-30 18:25:55,576 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_02_get_last_document_number_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6088, in _update_cache
    field_values = [(fields[name], value) for name, value in values.items() if name != 'id']
                     ~~~~~~^^^^^^
KeyError: 'name'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 205, in test_02_get_last_document_number_success
    outgoing_int_picking = self.create_picking()
                           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 130, in create_picking
    return self.StockPicking.create({
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 1339, in create
    records = super().create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/stock_picking.py", line 165, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/stock_picking.py", line 1137, in create
    pickings = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4663, in create
    new_vals_list = self._prepare_create_values(vals_list)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4816, in _prepare_create_values
    self._add_precomputed_values(result_vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in _add_precomputed_values
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in <genexpr>
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
                                     ^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6094, in _update_cache
    value = field.convert_to_cache(value, self, validate)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 615, in convert_to_cache
    ids.add(comodel.new(command[2], ref=command[1]).id)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6090, in _update_cache
    raise ValueError("Invalid field %r on model %r" % (e.args[0], self._name))
ValueError: Invalid field 'name' on model 'stock.move'
 

2026-09-30 18:25:56,178 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_03_generate_document_data_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6088, in _update_cache
    field_values = [(fields[name], value) for name, value in values.items() if name != 'id']
                     ~~~~~~^^^^^^
KeyError: 'name'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 234, in test_03_generate_document_data_success
    outgoing_int_picking = self.create_picking()
                           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 130, in create_picking
    return self.StockPicking.create({
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 1339, in create
    records = super().create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/stock_picking.py", line 165, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/stock_picking.py", line 1137, in create
    pickings = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4663, in create
    new_vals_list = self._prepare_create_values(vals_list)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4816, in _prepare_create_values
    self._add_precomputed_values(result_vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in _add_precomputed_values
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in <genexpr>
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
                                     ^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6094, in _update_cache
    value = field.convert_to_cache(value, self, validate)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 615, in convert_to_cache
    ids.add(comodel.new(command[2], ref=command[1]).id)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6090, in _update_cache
    raise ValueError("Invalid field %r on model %r" % (e.args[0], self._name))
ValueError: Invalid field 'name' on model 'stock.move'
 

2026-09-30 18:25:56,786 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_04_create_stock_picking
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6088, in _update_cache
    field_values = [(fields[name], value) for name, value in values.items() if name != 'id']
                     ~~~~~~^^^^^^
KeyError: 'name'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 243, in test_04_create_stock_picking
    outgoing_int_picking = self.create_picking()
                           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 130, in create_picking
    return self.StockPicking.create({
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 1339, in create
    records = super().create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/stock_picking.py", line 165, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/stock_picking.py", line 1137, in create
    pickings = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4663, in create
    new_vals_list = self._prepare_create_values(vals_list)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4816, in _prepare_create_values
    self._add_precomputed_values(result_vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in _add_precomputed_values
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in <genexpr>
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
                                     ^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6094, in _update_cache
    value = field.convert_to_cache(value, self, validate)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 615, in convert_to_cache
    ids.add(comodel.new(command[2], ref=command[1]).id)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6090, in _update_cache
    raise ValueError("Invalid field %r on model %r" % (e.args[0], self._name))
ValueError: Invalid field 'name' on model 'stock.move'
 

2026-09-30 18:25:57,356 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_05_create_stock_picking
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6088, in _update_cache
    field_values = [(fields[name], value) for name, value in values.items() if name != 'id']
                     ~~~~~~^^^^^^
KeyError: 'name'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 253, in test_05_create_stock_picking
    outgoing_out_picking = self.create_picking()
                           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 130, in create_picking
    return self.StockPicking.create({
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 1339, in create
    records = super().create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/stock_picking.py", line 165, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/stock_picking.py", line 1137, in create
    pickings = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4663, in create
    new_vals_list = self._prepare_create_values(vals_list)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4816, in _prepare_create_values
    self._add_precomputed_values(result_vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in _add_precomputed_values
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4842, in <genexpr>
    records = self.browse().concat(*(self.new(vals) for vals in vals_list_todo))
                                     ^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6094, in _update_cache
    value = field.convert_to_cache(value, self, validate)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 615, in convert_to_cache
    ids.add(comodel.new(command[2], ref=command[1]).id)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6471, in new
    record._update_cache(values, validate=False)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6090, in _update_cache
    raise ValueError("Invalid field %r on model %r" % (e.args[0], self._name))
ValueError: Invalid field 'name' on model 'stock.move'
 

2026-09-30 18:25:57,360 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 18:25:57,586 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 5 errors of 37 tests 

2026-09-30 18:26:07,211 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.modules.loading: At least one test failed when loading the modules. 

2026-09-30 18:26:35,923 21 ERROR tecnologiaserviplus-test-19-main-38987650 odoo.tests.result: 0 failed, 5 error(s) of 38 tests when loading database 'tecnologiaserviplus-test-19-main-38987650' 

2026-09-30 18:27:11,643 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 18:27:11,765 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T18:26:44.253064\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 48, NULL, 2, \'0\', \'2026-09-30T18:27:11\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T18:26:44.253064\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".
 