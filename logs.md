Date	Level	Type	Message
23/06/2026 10:08:25	ERROR	server	bad query: b'INSERT INTO "account_move_line" ("account_id", "balance", "collapse_composition", "collapse_prices", "company_currency_id", "company_id", "create_date", "create_uid", "credit", "currency_id", "debit", "deductible_amount", "discount", "display_type", "extra_tax_data", "is_downpayment", "is_storno", "journal_id", "move_id", "name", "not_deductible_tax", "partner_id", "price_unit", "product_id", "product_uom_id", "quantity", "sequence", "tax_group_id", "tax_line_id", "write_date", "write_uid") VALUES (NULL, \'0.00\', false, false, 2, 1, \'2026-06-23T14:08:25.024889\'::timestamp, 1, \'0.00\', 2, \'0.00\', 100.0, \'0.00\', \'product\', NULL, false, false, 1, 1, \'Producto de Prueba\', false, 6, 1.0, 6, 1, \'10.00\', 0, NULL, NULL, \'2026-06-23T14:08:25.024889\'::timestamp, 1) RETURNING "id"'
ERROR: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (1, 1, 1, 1, 2, 0, null, 2, 6, null, null, null, null, null, null, null, null, null, 6, 1, 1, 1, null, null, null, Producto de Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 10.00, 1.0, null, null, 0.00, null, null, f, null, null, f, f, null, 2026-06-23 14:08:25.024889, 2026-06-23 14:08:25.024889, 100, null, null, null, f, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null).
23/06/2026 10:08:25	ERROR	server	ERROR: TestSaleOrderInvoiceStatus.test_01_partially_billed_status
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_sale/tests/test_sale_order_invoice_status.py", line 51, in test_01_partially_billed_status
    payment_wizard.create_invoices()
  File "/home/odoo/src/odoo/addons/sale/wizard/sale_make_invoice_advance.py", line 123, in create_invoices
    invoices = self._create_invoices(self.sale_order_ids)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/sale_account_accountant/wizard/sale_make_invoice_advance.py", line 8, in _create_invoices
    invoices = super()._create_invoices(sale_orders)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/wizard/sale_make_invoice_advance.py", line 141, in _create_invoices
    return sale_orders._create_invoices(final=self.deduct_down_payments, grouped=not self.consolidated_billing)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_sale/models/sale_order.py", line 413, in _create_invoices
    invoices |= super()._create_invoices(grouped, final, date)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1676, in _create_invoices
    moves = self._create_account_invoices(invoice_vals_list, final)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/sale/models/sale_order.py", line 1548, in _create_account_invoices
    return self.env['account.move'].sudo().with_context(default_move_type='out_invoice').create(invoice_vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4939, in _create
    field.create([
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 735, in create
    self.write_batch(record_values, True)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move_line.py", line 1747, in create
    lines = super().create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/analytic/models/analytic_mixin.py", line 180, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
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
psycopg2.errors.CheckViolation: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (1, 1, 1, 1, 2, 0, null, 2, 6, null, null, null, null, null, null, null, null, null, 6, 1, 1, 1, null, null, null, Producto de Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 10.00, 1.0, null, null, 0.00, null, null, f, null, null, f, f, null, 2026-06-23 14:08:25.024889, 2026-06-23 14:08:25.024889, 100, null, null, null, f, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null).

23/06/2026 10:08:29	ERROR	server	bad query: b'INSERT INTO "account_move_line" ("account_id", "balance", "company_currency_id", "company_id", "create_date", "create_uid", "credit", "currency_id", "debit", "deductible_amount", "discount", "display_type", "from_picking_line", "is_storno", "journal_id", "move_id", "name", "not_deductible_tax", "partner_id", "price_unit", "product_id", "product_uom_id", "quantity", "sequence", "tax_group_id", "tax_line_id", "write_date", "write_uid") VALUES (NULL, \'0.00\', 1, 1, \'2026-06-23T14:08:28.692347\'::timestamp, 1, \'0.00\', 1, \'0.00\', 100.0, \'0.00\', \'product\', false, false, 2, 2, \'Producto Prueba\', false, 7, 1.0, 7, 1, \'1.00\', 100, NULL, NULL, \'2026-06-23T14:08:28.692347\'::timestamp, 1) RETURNING "id"'
ERROR: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (2, 2, 2, 1, 1, 100, null, 1, 7, null, null, null, null, null, null, null, null, null, 7, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).
23/06/2026 10:08:29	ERROR	server	ERROR: TestAccountMoveApiCalls.test_01_query_numbering_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 346, in test_01_query_numbering_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 257, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4939, in _create
    field.create([
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 735, in create
    self.write_batch(record_values, True)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move_line.py", line 1747, in create
    lines = super().create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/analytic/models/analytic_mixin.py", line 180, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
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
psycopg2.errors.CheckViolation: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (2, 2, 2, 1, 1, 100, null, 1, 7, null, null, null, null, null, null, null, null, null, 7, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).

23/06/2026 10:08:29	ERROR	server	bad query: b'INSERT INTO "account_move_line" ("account_id", "balance", "company_currency_id", "company_id", "create_date", "create_uid", "credit", "currency_id", "debit", "deductible_amount", "discount", "display_type", "from_picking_line", "is_storno", "journal_id", "move_id", "name", "not_deductible_tax", "partner_id", "price_unit", "product_id", "product_uom_id", "quantity", "sequence", "tax_group_id", "tax_line_id", "write_date", "write_uid") VALUES (NULL, \'0.00\', 1, 1, \'2026-06-23T14:08:28.692347\'::timestamp, 1, \'0.00\', 1, \'0.00\', 100.0, \'0.00\', \'product\', false, false, 6, 3, \'Producto Prueba\', false, 8, 1.0, 8, 1, \'1.00\', 100, NULL, NULL, \'2026-06-23T14:08:28.692347\'::timestamp, 1) RETURNING "id"'
ERROR: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (3, 3, 6, 1, 1, 100, null, 1, 8, null, null, null, null, null, null, null, null, null, 8, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).
23/06/2026 10:08:25	ERROR	server	Module l10n_ve_sale: 0 failures, 1 errors of 1 tests
23/06/2026 10:08:29	ERROR	server	Module l10n_ve_invoice_digital: 0 failures, 4 errors of 4 tests
23/06/2026 10:08:29	ERROR	server	ERROR: TestAccountMoveApiCalls.test_02_get_last_document_number_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 372, in test_02_get_last_document_number_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 257, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4939, in _create
    field.create([
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 735, in create
    self.write_batch(record_values, True)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move_line.py", line 1747, in create
    lines = super().create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/analytic/models/analytic_mixin.py", line 180, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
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
psycopg2.errors.CheckViolation: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (3, 3, 6, 1, 1, 100, null, 1, 8, null, null, null, null, null, null, null, null, null, 8, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).

23/06/2026 10:08:29	ERROR	server	bad query: b'INSERT INTO "account_move_line" ("account_id", "balance", "company_currency_id", "company_id", "create_date", "create_uid", "credit", "currency_id", "debit", "deductible_amount", "discount", "display_type", "from_picking_line", "is_storno", "journal_id", "move_id", "name", "not_deductible_tax", "partner_id", "price_unit", "product_id", "product_uom_id", "quantity", "sequence", "tax_group_id", "tax_line_id", "write_date", "write_uid") VALUES (NULL, \'0.00\', 1, 1, \'2026-06-23T14:08:28.692347\'::timestamp, 1, \'0.00\', 1, \'0.00\', 100.0, \'0.00\', \'product\', false, false, 10, 4, \'Producto Prueba\', false, 9, 1.0, 9, 1, \'1.00\', 100, NULL, NULL, \'2026-06-23T14:08:28.692347\'::timestamp, 1) RETURNING "id"'
ERROR: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (4, 4, 10, 1, 1, 100, null, 1, 9, null, null, null, null, null, null, null, null, null, 9, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).
23/06/2026 10:08:29	ERROR	server	ERROR: TestAccountMoveApiCalls.test_03_generate_document_data_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 412, in test_03_generate_document_data_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 257, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4939, in _create
    field.create([
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 735, in create
    self.write_batch(record_values, True)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move_line.py", line 1747, in create
    lines = super().create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/analytic/models/analytic_mixin.py", line 180, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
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
psycopg2.errors.CheckViolation: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (4, 4, 10, 1, 1, 100, null, 1, 9, null, null, null, null, null, null, null, null, null, 9, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).

23/06/2026 10:08:29	ERROR	server	bad query: b'INSERT INTO "account_move_line" ("account_id", "balance", "company_currency_id", "company_id", "create_date", "create_uid", "credit", "currency_id", "debit", "deductible_amount", "discount", "display_type", "from_picking_line", "is_storno", "journal_id", "move_id", "name", "not_deductible_tax", "partner_id", "price_unit", "product_id", "product_uom_id", "quantity", "sequence", "tax_group_id", "tax_line_id", "write_date", "write_uid") VALUES (NULL, \'0.00\', 1, 1, \'2026-06-23T14:08:28.692347\'::timestamp, 1, \'0.00\', 1, \'0.00\', 100.0, \'0.00\', \'product\', false, false, 14, 5, \'Producto Prueba\', false, 10, 1.0, 10, 1, \'1.00\', 100, NULL, NULL, \'2026-06-23T14:08:28.692347\'::timestamp, 1) RETURNING "id"'
ERROR: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (5, 5, 14, 1, 1, 100, null, 1, 10, null, null, null, null, null, null, null, null, null, 10, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).
23/06/2026 10:08:29	ERROR	server	ERROR: TestAccountMoveApiCalls.test_04_generate_document_digital_success
Traceback (most recent call last):
  File "/usr/lib/python3.12/unittest/mock.py", line 1390, in patched
    return func(*newargs, **newkeywargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 435, in test_04_generate_document_digital_success
    self.invoice = self._create_invoice(
                   ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 257, in _create_invoice
    invoice = self.env["account.move"].create(invoice_vals)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 133, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_fiscal_lock_days/models/account_move.py", line 43, in create
    res = super().create(vals_list)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_accountant/models/account_move.py", line 506, in create
    moves = super().create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 174, in create
    moves = super(AccountMove, self).create(vals_list)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3871, in create
    moves = super().create(vals_list)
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4939, in _create
    field.create([
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 735, in create
    self.write_batch(record_values, True)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 761, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1045, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1001, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move_line.py", line 1747, in create
    lines = super().create([self._sanitize_vals(vals) for vals in vals_list])
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/analytic/models/analytic_mixin.py", line 180, in create
    return super().create(vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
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
psycopg2.errors.CheckViolation: new row for relation "account_move_line" violates check constraint "account_move_line_check_accountable_required_fields"
DETAIL:  Failing row contains (5, 5, 14, 1, 1, 100, null, 1, 10, null, null, null, null, null, null, null, null, null, 10, 1, 1, 1, null, null, null, Producto Prueba, null, product, null, null, null, null, null, null, 0.00, 0.00, 0.00, null, null, null, null, 1.00, 1.0, null, null, 0.00, null, null, f, null, null, null, null, null, 2026-06-23 14:08:28.692347, 2026-06-23 14:08:28.692347, 100, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, f, null, null, f).

23/06/2026 10:08:29	ERROR	server	Test suite halted: max failed tests already reached (5). Remaining tests will be skipped.