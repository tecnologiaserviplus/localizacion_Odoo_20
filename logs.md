2026-06-19 17:04:33,644 27 ERROR ? odoo.addons.account.models.chart_template: Error while loading accounting demo data 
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
  File "/home/odoo/src/enterprise/account_accountant/models/account_bank_statement.py", line 66, in create
    statements = super().create(vals_list)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 324, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_bank_statement.py", line 363, in create
    container['records'] = stmts = super().create(vals_list)
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4709, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4937, in _create
    field.create([
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 728, in create
    self.write_batch(record_values, True)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 754, in write_batch
    self.write_real(records_commands_list, create)
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 1038, in write_real
    flush()
  File "/home/odoo/src/odoo/odoo/orm/fields_relational.py", line 994, in flush
    comodel.create(to_create)
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/account_online_synchronization/models/account_bank_statement.py", line 33, in create
    bank_statement_lines = super().create(vals_list)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/account_accountant/models/account_bank_statement.py", line 1852, in create
    statement_lines = super().create(vals_list)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_bank_statement_line.py", line 420, in create
    st_lines.move_id.action_post()
  File "/home/odoo/src/odoo/addons/sale/models/account_move.py", line 85, in action_post
    res = super(AccountMove, self).action_post()
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 6105, in action_post
    self._post(soft=False)
  File "/home/odoo/src/odoo/addons/sale/models/account_move.py", line 119, in _post
    posted = super()._post(soft)
             ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/purchase_stock/models/account_invoice.py", line 117, in _post
    return super()._post(soft)
           ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/account_reports/models/account_move.py", line 41, in _post
    posted_moves = super()._post(soft)
                   ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/stock_account/models/account_move.py", line 40, in _post
    res = super()._post(soft)
          ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/account_accountant/models/account_move.py", line 114, in _post
    posted = super()._post(soft)
             ^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 5700, in _post
    to_post.write({
  File "/home/odoo/src/odoo/addons/purchase/models/account_invoice.py", line 189, in write
    res = super(AccountMove, self).write(vals)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/account_move.py", line 3969, in write
    self.flush_recordset()  # Ensure that the name is correctly computed
    ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6375, in flush_recordset
    self._recompute_recordset(fnames)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6944, in _recompute_recordset
    self._recompute_field(field, self._ids)
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6958, in _recompute_field
    field.recompute(records)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1893, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1863, in apply_except_missing
    func(records)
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
  File "/home/odoo/src/odoo/addons/account/models/sequence_mixin.py", line 186, in _compute_split_sequence
    sequence = record[record._sequence_field] or ''
               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 6686, in __getitem__
    return self._fields[key].__get__(self)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1667, in __get__
    self.recompute(record)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1893, in recompute
    apply_except_missing(self.compute_value, recs)
  File "/home/odoo/src/odoo/odoo/orm/fields.py", line 1863, in apply_except_missing
    func(records)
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
  File "/home/odoo/src/user/od_journal_sequence/models/account_move.py", line 30, in _compute_name_by_sequence
    name = seq.next_by_id(sequence_date=move.date)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_sequence.py", line 275, in next_by_id
    return self._next(sequence_date=sequence_date)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_sequence.py", line 270, in _next
    return seq_date.with_context(ir_sequence_date_range=seq_date.date_from, ir_sequence_date=dt.replace(tzinfo=None))._next()
                                                                                             ^^^^^^^^^^^^^^^^^^^^^^^
TypeError: 'tzinfo' is an invalid keyword argument for replace()


2026-06-19 17:04:37,177 27 ERROR ? odoo.tools.convert.init: Could not eval({'company_ids': [(4, ref('l10n_ve.demo_company_ve'))]}) for None in {'install_demo': True, 'lang': None} 

2026-06-19 17:04:37,179 27 WARNING ? odoo.modules.loading: Module l10n_ve_binaural demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/safe_eval.py", line 408, in safe_eval
    return unsafe_eval(c, globals_dict, None)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "", line 1, in <module>
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 589, in id_get
    return self.model_id_get(id_str, raise_if_not_found)[1]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 593, in model_id_get
    return self.env['ir.model.data']._xmlid_to_res_model_res_id(id_str, raise_if_not_found=raise_if_not_found)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2290, in _xmlid_to_res_model_res_id
    return self._xmlid_lookup(xmlid)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/cache.py", line 98, in lookup
    return self.lookup(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/cache.py", line 155, in lookup
    value = self.method(*args, **kwargs)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2283, in _xmlid_lookup
    raise ValueError('External ID not found in the system: %s' % xmlid)
ValueError: External ID not found in the system: l10n_ve.demo_company_ve

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 273, in _tag_function
    _eval_xml(self, rec, env)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 184, in _eval_xml
    args.append(_eval_xml(self, child, env))
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 99, in _eval_xml
    return safe_eval(a_eval, context)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/safe_eval.py", line 414, in safe_eval
    raise ValueError('%r while evaluating\n%r' % (e, expr))
ValueError: ValueError('External ID not found in the system: l10n_ve.demo_company_ve') while evaluating
"{'company_ids': [(4, ref('l10n_ve.demo_company_ve'))]}"

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/user/l10n_ve_binaural/demo/demo_company.xml:24, somewhere inside
<function model="res.users" name="write">
        <value eval="[ref('base.user_root'), ref('base.user_admin'), ref('base.user_demo')]"/>
        <value eval="{'company_ids': [(4, ref('l10n_ve.demo_company_ve'))]}"/>
    </function>

2026-06-19 17:04:37,185 27 INFO ? odoo.modules.loading: Module purchase: loading demo 

2026-06-19 17:04:37,185 27 INFO ? odoo.modules.loading: loading purchase/data/purchase_demo.xml 

2026-06-19 17:04:37,793 27 INFO ? odoo.modules.loading: Module stock_barcode: loading demo 

2026-06-19 17:04:37,793 27 INFO ? odoo.modules.loading: loading stock_barcode/data/demo.xml 

2026-06-19 17:04:38,074 27 INFO ? odoo.modules.loading: Module account_bank_statement_import: loading demo 

2026-06-19 17:04:38,074 27 INFO ? odoo.modules.loading: loading account_bank_statement_import/demo/partner_bank.xml 

2026-06-19 17:04:38,100 27 INFO ? odoo.modules.loading: Module point_of_sale: loading demo 

2026-06-19 17:04:38,100 27 INFO ? odoo.modules.loading: loading point_of_sale/data/demo_data.xml 

2026-06-19 17:04:38,146 27 WARNING ? odoo.modules.loading: Module point_of_sale demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 273, in _tag_function
    _eval_xml(self, rec, env)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 197, in _eval_xml
    result = method(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/point_of_sale/models/pos_config.py", line 1169, in load_onboarding_furniture_scenario
    journal, payment_methods_ids = self._create_journal_and_payment_methods(
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/point_of_sale/models/pos_config.py", line 1051, in _create_journal_and_payment_methods
    raise UserError(_('Ensure that there is an existing bank journal. Check if chart of accounts is installed in your company.'))
odoo.exceptions.UserError: Ensure that there is an existing bank journal. Check if chart of accounts is installed in your company.

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 73, in load_demo
    load_data(env(su=True, context=dict(env.context, install_demo=True)), idref, mode, kind='demo', package=package)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 59, in load_data
    convert_file(env, package.name, filename, idref, mode, noupdate=kind == 'demo')
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 693, in convert_file
    convert_xml_import(env, module, fp, idref, mode, noupdate)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 792, in convert_xml_import
    obj.parse(doc.getroot())
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 663, in parse
    self._tag_root(de)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/point_of_sale/data/demo_data.xml:4, somewhere inside
<function model="pos.config" name="load_onboarding_furniture_scenario"/>