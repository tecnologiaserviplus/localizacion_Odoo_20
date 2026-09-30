2026-09-30 20:13:10,991 21 ERROR tecnologiaserviplus-test-19-main-38993467 odoo.addons.l10n_ve_stock_account.tests.test_create_invoice: ERROR: TestCreateInvoiceFromPicking.test_create_invoice_with_usd_pricelist
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock_account/tests/test_create_invoice.py", line 141, in test_create_invoice_with_usd_pricelist
    invoice.pricelist_id, self.pricelist_usd,
    ^^^^^^^^^^^^^^^^^^^^
AttributeError: 'account.move' object has no attribute 'pricelist_id'
 

2026-09-30 20:13:11,382 21 ERROR tecnologiaserviplus-test-19-main-38993467 odoo.addons.l10n_ve_stock_account.tests.test_create_invoice: ERROR: TestCreateInvoiceFromPicking.test_create_invoice_with_ves_pricelist
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock_account/tests/test_create_invoice.py", line 152, in test_create_invoice_with_ves_pricelist
    invoice.pricelist_id, self.pricelist_ves,
    ^^^^^^^^^^^^^^^^^^^^
AttributeError: 'account.move' object has no attribute 'pricelist_id'
 

2026-09-30 20:13:11,647 21 ERROR tecnologiaserviplus-test-19-main-38993467 odoo.addons.l10n_ve_stock_account.tests.test_create_invoice: ERROR: TestCreateInvoiceFromPicking.test_create_multi_invoice_basic
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock_account/tests/test_create_invoice.py", line 214, in test_create_multi_invoice_basic
    invoice = picking1.create_multi_invoice(pickings)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 287, in create_multi_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3905, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4660, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'pricelist_id' in 'account.move'
 

2026-09-30 20:13:12,871 21 ERROR tecnologiaserviplus-test-19-main-38993467 odoo.addons.l10n_ve_stock_account.tests.test_create_invoice: ERROR: TestCreateInvoiceFromPicking.test_create_multi_invoice_origin_contains_all_names
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock_account/tests/test_create_invoice.py", line 262, in test_create_multi_invoice_origin_contains_all_names
    invoice = picking1.create_multi_invoice(pickings)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 287, in create_multi_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3905, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4660, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'pricelist_id' in 'account.move'
 

2026-09-30 20:13:13,088 21 ERROR tecnologiaserviplus-test-19-main-38993467 odoo.addons.l10n_ve_stock_account.tests.test_create_invoice: ERROR: TestCreateInvoiceFromPicking.test_create_multi_invoice_same_pricelist
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock_account/tests/test_create_invoice.py", line 227, in test_create_multi_invoice_same_pricelist
    invoice = picking1.create_multi_invoice(pickings)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_stock_account/models/stock_picking.py", line 287, in create_multi_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3905, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4660, in create
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}")
ValueError: Invalid field 'pricelist_id' in 'account.move'
 

2026-09-30 20:13:13,090 21 ERROR tecnologiaserviplus-test-19-main-38993467 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 20:13:13,098 21 ERROR tecnologiaserviplus-test-19-main-38993467 odoo.tests.result: 0 failed, 5 error(s) of 225 tests when loading database 'tecnologiaserviplus-test-19-main-38993467' 

2026-09-30 20:13:48,732 29 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 20:13:48,856 29 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T20:13:21.492621\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00078\', \'outgoing shipment\', 0, 199, NULL, 2, \'0\', \'2026-09-30T20:13:48\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T20:13:21.492621\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".
 