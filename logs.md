--------------------------------------- ERRORS -----------------------------------------

2026-06-23 19:59:44,421 21 INFO tecnologiaserviplus-test-19-main-33954070 odoo.models: Prepare computation of res.partner.email_normalized 
<string>:38: (ERROR/3) Unexpected indentation.
<string>:43: (WARNING/2) Block quote ends without a blank line; unexpected unindent.

2026-06-23 20:00:54,881 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: <MagicMock name='post().text' id='130432742517904'> 

2026-06-23 20:00:55,301 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-06-23 20:01:02,277 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: <MagicMock name='post().text' id='130432695734048'> 

2026-06-23 20:01:02,837 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-06-23 20:01:03,577 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_01_query_numbering_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 54, in setUp
    self.product_consumable = self.ProductProduct.create({
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/product_product.py", line 26, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock_account/models/product.py", line 279, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/product_product.py", line 678, in create
    products = super(ProductProduct, self.with_context(create_product_product=False)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4654, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'uom_po_id' in 'product.product'
 

2026-06-23 20:01:03,625 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_02_get_last_document_number_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 54, in setUp
    self.product_consumable = self.ProductProduct.create({
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/product_product.py", line 26, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock_account/models/product.py", line 279, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/product_product.py", line 678, in create
    products = super(ProductProduct, self.with_context(create_product_product=False)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4654, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'uom_po_id' in 'product.product'
 

2026-06-23 20:01:03,670 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_03_generate_document_data_success
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 54, in setUp
    self.product_consumable = self.ProductProduct.create({
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/product_product.py", line 26, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock_account/models/product.py", line 279, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/product_product.py", line 678, in create
    products = super(ProductProduct, self.with_context(create_product_product=False)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4654, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'uom_po_id' in 'product.product'
 

2026-06-23 20:01:03,718 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_04_create_stock_picking
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 54, in setUp
    self.product_consumable = self.ProductProduct.create({
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/product_product.py", line 26, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock_account/models/product.py", line 279, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/product_product.py", line 678, in create
    products = super(ProductProduct, self.with_context(create_product_product=False)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4654, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'uom_po_id' in 'product.product'
 

2026-06-23 20:01:03,764 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.addons.l10n_ve_invoice_digital.tests.test_stock_picking: ERROR: TestStockPickingApiCalls.test_05_create_stock_picking
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_stock_picking.py", line 54, in setUp
    self.product_consumable = self.ProductProduct.create({
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock/models/product_product.py", line 26, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock_account/models/product.py", line 279, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/product_product.py", line 678, in create
    products = super(ProductProduct, self.with_context(create_product_product=False)).create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4654, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'uom_po_id' in 'product.product'
 

2026-06-23 20:01:03,766 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-06-23 20:01:03,956 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.modules.loading: Module l10n_ve_invoice_digital: 0 failures, 5 errors of 37 tests 

2026-06-23 20:01:13,341 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.modules.loading: At least one test failed when loading the modules. 

2026-06-23 20:01:42,026 21 ERROR tecnologiaserviplus-test-19-main-33954070 odoo.tests.result: 0 failed, 5 error(s) of 38 tests when loading database 'tecnologiaserviplus-test-19-main-33954070' 

2026-06-23 20:02:16,156 28 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-06-23 20:02:16,273 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-23T20:01:50.453017\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 38, NULL, 2, \'0\', \'2026-06-23T20:02:16\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-23T20:01:50.453017\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".
 