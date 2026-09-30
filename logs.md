install.log
ERROR
2026-09-30 19:24:10,143 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_digital.models.account_move: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:24:10,577 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_digital.models.account_move: Error in the API response: Error en la petición 
None 

2026-09-30 19:24:18,718 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_digital.models.account_retention: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:24:19,367 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_digital.models.account_retention: Error in the API response: Error en la petición 
None 

2026-09-30 19:24:27,230 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: HTTP error 400: {"error": "Error 400 simulado"} 

2026-09-30 19:24:27,914 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_digital.models.stock_picking: Error in the API response: Error en la petición 
None 

2026-09-30 19:25:17,246 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_fiscal_lock_days.tests.test_fiscal_lock_days: ERROR: TestFiscalLockDays.test_invoice_blocked_by_lock_date
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/tests/test_fiscal_lock_days.py", line 77, in test_invoice_blocked_by_lock_date
    move = self.env['account.move'].create({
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
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 44, in create
    res._check_tax_lock_date()
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 37, in _check_tax_lock_date
    raise ValidationError(
odoo.exceptions.ValidationError: You must lock the previous fortnight or month before creating or posting invoices in a new fiscal period.
 

2026-09-30 19:25:20,904 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.tests.suite: ERROR: setUpClass (odoo.addons.l10n_ve_stock_reports.tests.test_wizards.TestWizardStockBookReport)
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_stock_reports/tests/test_wizards.py", line 19, in setUpClass
    cls.category_all = cls.env.ref("product.product_category_all")
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 166, in ref
    res_model, res_id = self['ir.model.data']._xmlid_to_res_model_res_id(
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2298, in _xmlid_to_res_model_res_id
    return self._xmlid_lookup(xmlid)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/cache.py", line 98, in lookup
    return self.lookup(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/cache.py", line 156, in lookup
    value = self.method(*args, **kwargs)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2291, in _xmlid_lookup
    raise ValueError('External ID not found in the system: %s' % xmlid)
ValueError: External ID not found in the system: product.product_category_all
 

2026-09-30 19:25:21,932 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_igtf.tests.test_igtf_international_exception: FAIL: TestIgtfInternationalException.test_02_igtf_applied_for_national_invoice
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_igtf/tests/test_igtf_international_exception.py", line 166, in test_02_igtf_applied_for_national_invoice
    self.assertTrue(
AssertionError: False is not true : IGTF should be True for a national-purchase invoice when the payment journal has is_igtf=True and partner is a special taxpayer.
 

2026-09-30 19:28:25,047 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_loyalty.tests.test_account_move: ERROR: TestAccountMove.test_discount_product_allows_zero_price
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4387, in write
    self._check_field_access(self._fields[field_name], 'write')
                             ~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'currency_foreign_id'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_loyalty/tests/test_account_move.py", line 20, in setUp
    self.company.write(
  File "/home/odoo/src/enterprise/account_reports/models/res_company.py", line 103, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/account_accountant/models/res_company.py", line 80, in write
    rslt = super(ResCompany, self).write(vals)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/company.py", line 761, in write
    companies = super().write(vals)
                ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/res_company.py", line 65, in write
    ).write(vals)
      ^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_rate/models/res_company.py", line 20, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/web/models/models.py", line 2243, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_company.py", line 365, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 392, in write
    result = super().write(vals)
             ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 57, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4389, in write
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}") from e
ValueError: Invalid field 'currency_foreign_id' in 'res.company'
 

2026-09-30 19:28:25,068 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.addons.l10n_ve_invoice_loyalty.tests.test_account_move: ERROR: TestAccountMove.test_loyalty_reward_allows_nonpositive_price
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4387, in write
    self._check_field_access(self._fields[field_name], 'write')
                             ~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'currency_foreign_id'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_loyalty/tests/test_account_move.py", line 20, in setUp
    self.company.write(
  File "/home/odoo/src/enterprise/account_reports/models/res_company.py", line 103, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/account_accountant/models/res_company.py", line 80, in write
    rslt = super(ResCompany, self).write(vals)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/company.py", line 761, in write
    companies = super().write(vals)
                ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/product/models/res_company.py", line 65, in write
    ).write(vals)
      ^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_rate/models/res_company.py", line 20, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/web/models/models.py", line 2243, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_company.py", line 365, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 392, in write
    result = super().write(vals)
             ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/ai_fields/models/models.py", line 57, in write
    res = super().write(vals)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4389, in write
    raise ValueError(f"Invalid field {field_name!r} in {self._name!r}") from e
ValueError: Invalid field 'currency_foreign_id' in 'res.company'
 

2026-09-30 19:28:25,070 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.tests.result: Test suite halted: max failed tests already reached (5). Remaining tests will be skipped. 

2026-09-30 19:28:25,077 21 ERROR tecnologiaserviplus-test-19-main-38990932 odoo.tests.result: 1 failed, 4 error(s) of 177 tests when loading database 'tecnologiaserviplus-test-19-main-38990932' 

2026-09-30 19:29:01,392 29 ERROR ? odoo.tools.convert.init: Could not eval([(6,0,[ref('point_of_sale.pos_config_main')])]) for pos_config_ids in {'install_demo': True, 'lang': None} 

2026-09-30 19:29:01,513 29 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-09-30T19:28:34.020555\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00055\', \'outgoing shipment\', 0, 173, NULL, 2, \'0\', \'2026-09-30T19:29:01\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-09-30T19:28:34.020555\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".
 