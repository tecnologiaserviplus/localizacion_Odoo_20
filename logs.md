2026-06-19 18:34:00,233 21 CRITICAL tecnologiaserviplus-test-19-main-33793632 odoo.service.server: Failed to initialize database `tecnologiaserviplus-test-19-main-33793632`. 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1544, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 199, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 217, in load_module_graph
    load_data(env, idref, 'init', kind='data', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 616, in _tag_root
    raise ParseError(msg) from None  # Restart with "--log-handler odoo.tools.convert:DEBUG" for complete traceback
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
odoo.tools.convert.ParseError: while parsing /home/odoo/src/user/l10n_ve_pos_mf/views/pos_config.xml:2
Error while parsing or validating view:

Element '<xpath expr="//div[@class=&#39;row&#39;][1]/label[@class=&#39;col-lg-4 o_light_label&#39;][1]">' cannot be located in parent view

View error context:
{'file': '/home/odoo/src/user/l10n_ve_pos_mf/views/pos_config.xml',
 'line': 1,
 'name': 'pos.config.form.inherit',
 'view': ir.ui.view(1920,),
 'view.model': 'pos.config',
 'view.parent': ir.ui.view(1654,),
 'xmlid': 'pos_config_view_form_inherit'}

 2026-06-19 18:33:59,777 21 ERROR tecnologiaserviplus-test-19-main-33793632 odoo.addons.l10n_ve_invoice_digital.tests.test_account_move: ERROR: TestAccountMoveApiCalls.test_04_generate_document_digital_success
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/orm/domains.py", line 915, in __get_field
    field = model._fields[field_name]
            ~~~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'company_id'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 50, in setUp
    self.acc_receivable = acc("1101", "asset_receivable", "CxC", True)
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/tests/test_account_move.py", line 34, in acc
    a = Account.search(
        ^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1378, in search
    return self.search_fetch(domain, [], offset=offset, limit=limit, order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 1408, in search_fetch
    query = self._search(domain, offset=offset, limit=limit, order=order or self._order)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5364, in _search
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

2026-06-19 18:33:56,763 21 ERROR tecnologiaserviplus-test-19-main-33793632 odoo.addons.l10n_ve_sale.tests.test_sale_order_invoice_status: ERROR: TestSaleOrderInvoiceStatus.test_01_partially_billed_status
Traceback (most recent call last):
  File "/home/odoo/src/user/l10n_ve_sale/tests/test_sale_order_invoice_status.py", line 44, in test_01_partially_billed_status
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
  File "/home/odoo/src/user/l10n_ve_invoice/models/account_move.py", line 129, in create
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4657, in create
    new_vals_list = self._prepare_create_values(vals_list)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4808, in _prepare_create_values
    self._add_precomputed_values(result_vals_list)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4843, in _add_precomputed_values
    vals[fname] = field.convert_to_write(record[fname], self)
                                         ~~~~~~^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6686, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 45, in __get__
    return super().__get__(records, owner)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1746, in __get__
    self.compute_value(recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1917, in compute_value
    records._compute_field_value(self)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 484, in _compute_field_value
    return super()._compute_field_value(field)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4952, in _compute_field_value
    determine(field.compute, self)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 81, in determine
    return needle(*args)
           ^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 886, in _compute_journal_id
    move.journal_id = move._search_default_journal()
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 922, in _search_default_journal
    raise UserError(error_msg)
odoo.exceptions.UserError: No journal could be found in company My Company for any of those types: sale

2026-06-19 18:34:21,606 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking" ("carrier_id", "create_date", "create_uid", "has_deadline_issue", "is_consignment_readonly", "is_digitalized", "is_locked", "location_dest_id", "location_id", "move_type", "name", "origin", "package_qty", "partner_id", "picking_properties", "picking_type_id", "priority", "scheduled_date", "state_guide_dispatch", "type_of_return", "user_id", "write_date", "write_uid") VALUES (2, \'2026-06-19T18:34:07.517116\'::timestamp, 1, false, false, false, true, 2, 5, \'direct\', \'WH/OUT/00002\', \'outgoing shipment\', 0, 9, NULL, 2, \'0\', \'2026-06-19T18:34:21\'::timestamp, \'to_invoice\', \'n/a\', NULL, \'2026-06-19T18:34:07.517116\'::timestamp, 1) RETURNING "id"'
ERROR: insert or update on table "stock_picking" violates foreign key constraint "stock_picking_carrier_id_fkey"
DETAIL:  Key (carrier_id)=(2) is not present in table "delivery_carrier".

2026-06-19 18:34:21,585 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "stock_picking_transfer_reason_rel" ("stock_picking_id", "transfer_reason_id") VALUES (5, 1), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7), (5, 8), (5, 9) ON CONFLICT DO NOTHING'
ERROR: insert or update on table "stock_picking_transfer_reason_rel" violates foreign key constraint "stock_picking_transfer_reason_rel_stock_picking_id_fkey"
DETAIL:  Key (stock_picking_id)=(5) is not present in table "stock_picking".

2026-06-19 18:34:21,469 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "purchase_order_stock_picking_rel" ("purchase_order_id", "stock_picking_id") VALUES (11, 5) ON CONFLICT DO NOTHING'
ERROR: insert or update on table "purchase_order_stock_picking_rel" violates foreign key constraint "purchase_order_stock_picking_rel_purchase_order_id_fkey"
DETAIL:  Key (purchase_order_id)=(11) is not present in table "purchase_order".

2026-06-19 18:34:20,345 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "product_taxes_rel" ("prod_id", "tax_id") VALUES (14, 1) ON CONFLICT DO NOTHING'
ERROR: insert or update on table "product_taxes_rel" violates foreign key constraint "product_taxes_rel_tax_id_fkey"
DETAIL:  Key (tax_id)=(1) is not present in table "account_tax".

2026-06-19 18:34:20,208 28 ERROR ? odoo.addons.account.models.chart_template: Error while loading accounting demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 250, in _load
    self._install_demo(company.with_env(self.env))
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 262, in _install_demo
    self.with_context(install_mode=True).sudo().with_context(skip_pdf_attachment_generation=True)._load_data(self._get_demo_data(company))
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 697, in _load_data
    created_records[model] = self.with_context(lang='en_US').env[model]._load_records(all_records_vals)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5194, in _load_records
    records = self._load_records_create([data['values'] for data in to_create])
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5101, in _load_records_create
    records = self.create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_activity.py", line 293, in create
    other.action_notify()
  File "/home/odoo/src/odoo/addons/mail/models/mail_activity.py", line 439, in action_notify
    record.message_notify(
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 2840, in message_notify
    self._fallback_lang()._notify_thread(new_message, msg_values, **notif_kwargs)
  File "/home/odoo/src/odoo/addons/sms/models/mail_thread.py", line 141, in _notify_thread
    recipients_data = super()._notify_thread(message, msg_vals=msg_vals, **kwargs)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/mail_mobile/models/mail_thread.py", line 27, in _notify_thread
    recipients_data = super()._notify_thread(message, msg_vals=msg_vals, **kwargs)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 3318, in _notify_thread
    self._notify_thread_by_email(message, recipients_data, msg_vals=msg_vals, **kwargs)
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 3437, in _notify_thread_by_email
    for _lang, render_values, recipients_group in self._notify_get_classified_recipients_iterator(
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 3580, in _notify_get_classified_recipients_iterator
    recipients_groups_list = record_wlang._notify_get_recipients_classify(
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 4297, in _notify_get_recipients_classify
    self._notify_get_recipients_groups(
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 6300, in _notify_get_recipients_groups
    groups = super()._notify_get_recipients_groups(message, model_description, msg_vals=msg_vals)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/portal/models/mail_thread.py", line 43, in _notify_get_recipients_groups
    access_link = self._notify_get_action_link('view', **local_msg_vals)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/mail_mobile/models/mail_thread.py", line 176, in _notify_get_action_link
    original_link = super(MailThread, self)._notify_get_action_link(link_type, **kwargs)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 4364, in _notify_get_action_link
    link = self[0].get_base_url() + link
           ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_invoice_digital/models/account_move.py", line 63, in get_base_url
    raise UserError(_("The URL is not configured in the company settings."))
odoo.exceptions.UserError: The URL is not configured in the company settings.