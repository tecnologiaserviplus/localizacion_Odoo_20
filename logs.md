install.log
ERROR
2026-09-30 19:36:04,092 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:36:04,631 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-09-30 19:36:13,658 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:36:14,359 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-09-30 19:36:22,520 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:36:23,186 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: Error in the API response: Error en la petición 
None 

2026-09-30 19:37:17,273 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.tests.suite: ERROR: setUpClass (odoo.addons.l10n_ve_stock_reports.tests.test_wizards.TestWizardStockBookReport)
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock_reports/tests/test_wizards.py", line 30, in setUpClass
    tmpl = cls.env["product.template"].create({
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale_purchase/models/product_template.py", line 28, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/product_template.py", line 13, in create
    records = super(ProductTemplate, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/loyalty/models/product_template.py", line 16, in create
    templates = super().create(vals_list)
                ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/product.py", line 1121, in create
    product_templates = super().create(vals_list)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/product.py", line 185, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/product_barcodelookup/models/product_template.py", line 214, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/product_template.py", line 570, in create
    templates = super(ProductTemplate, self).create(vals_list)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4660, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'uom_po_id' in 'product.template'
 

2026-09-30 19:40:29,761 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_stock.tests.test_stock: ERROR: TestProductTemplate.test_check_taxes_id_multiple_taxes_same_company
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock/tests/test_stock.py", line 74, in test_check_taxes_id_multiple_taxes_same_company
    "product_tmpl_id": self.env["product.template"].create({
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale_purchase/models/product_template.py", line 28, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/product_template.py", line 13, in create
    records = super(ProductTemplate, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/loyalty/models/product_template.py", line 16, in create
    templates = super().create(vals_list)
                ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock/models/product.py", line 1121, in create
    product_templates = super().create(vals_list)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/product.py", line 185, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/product_barcodelookup/models/product_template.py", line 214, in create
    products = super().create(vals_list)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/product_template.py", line 570, in create
    templates = super(ProductTemplate, self).create(vals_list)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 329, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 369, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4660, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'uom_po_id' in 'product.template'
 

2026-09-30 19:40:29,815 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_stock.tests.test_stock_picking: ERROR: TestStockPickingActionPickingDeliveryType.test_action_no_pickings_raises
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock/tests/test_stock_picking.py", line 15, in setUp
    self.group = self.env['procurement.group'].create({'name': 'Grupo Test'})
                 ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 107, in __getitem__
    return self.registry[model_name](self, (), ())
           ~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 344, in __getitem__
    return self.models[model_name]
           ~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'procurement.group'
 

2026-09-30 19:40:29,862 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_stock.tests.test_stock_picking: ERROR: TestStockPickingActionPickingDeliveryType.test_action_with_multiple_pickings
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock/tests/test_stock_picking.py", line 15, in setUp
    self.group = self.env['procurement.group'].create({'name': 'Grupo Test'})
                 ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 107, in __getitem__
    return self.registry[model_name](self, (), ())
           ~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 344, in __getitem__
    return self.models[model_name]
           ~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'procurement.group'
 

2026-09-30 19:40:29,911 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.addons.l10n_ve_stock.tests.test_stock_picking: ERROR: TestStockPickingActionPickingDeliveryType.test_action_with_single_picking
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock/tests/test_stock_picking.py", line 15, in setUp
    self.group = self.env['procurement.group'].create({'name': 'Grupo Test'})
                 ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 107, in __getitem__
    return self.registry[model_name](self, (), ())
           ~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 344, in __getitem__
    return self.models[model_name]
           ~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'procurement.group'
 

2026-09-30 19:40:29,913 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 19:40:29,922 21 ERROR tecnologiaserviplus-test-19-main-38991595 odoo.tests.result: 0 failed, 5 error(s) of 204 tests when loading database 'tecnologiaserviplus-test-19-main-38991595' 

2026-09-30 19:41:07,052 29 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 19:41:07,175 29 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T19:40:38.626265\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 196, NULL, 2, \'0\', \'2026-09-30T19:41:07\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T19:40:38.626265\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".