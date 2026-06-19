2026-06-19 17:16:32,721 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.tools.translate: no translation language detected, skipping translation <frame at 0x7b3e6731b2a0, file '/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py', line 381, code AccountFiscalyearClosingConfig> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 127, in run
    main(args)
  File "/home/odoo/src/odoo/odoo/cli/server.py", line 118, in main
    rc = server.start(preload=config['db_name'], stop=stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1630, in start
    rc = server.run(preload, stop)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 702, in run
    rc = preload_registries(preload)
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1544, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 199, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/__init__.py", line 3, in <module>
    from . import account_fiscalyear_closing
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 348, in <module>
    class AccountFiscalyearClosingConfig(models.Model):
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 381, in AccountFiscalyearClosingConfig
    _("Code must be unique per fiscal year closing!"),
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-19 17:16:41,802 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,804 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,805 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,806 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,807 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,808 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,809 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,810 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:41,811 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:49,655 21 WARNING tecnologiaserviplus-test-19-main-33791080 odoo.modules.loading: Transient module states were reset 

2026-06-19 17:16:49,659 21 ERROR tecnologiaserviplus-test-19-main-33791080 odoo.registry: Failed to load registry 

2026-06-19 17:16:49,660 21 CRITICAL tecnologiaserviplus-test-19-main-33791080 odoo.service.server: Failed to initialize database `tecnologiaserviplus-test-19-main-33791080`. 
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
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 687, in convert_file
    with file_open(pathname, 'rb', env=env) as fp:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/misc.py", line 285, in file_open
    return open(path, mode, encoding=encoding)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/home/odoo/src/user/l10n_binaural/data/res_currency_data.xml'

2026-06-19 17:16:54,321 27 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-19 17:16:55,236 27 WARNING ? odoo.tools.translate: no translation language detected, skipping translation <frame at 0x757a663ee0c0, file '/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py', line 381, code AccountFiscalyearClosingConfig> 
Stack (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 188, in _force_demo
    with self._create_env_context(parsed_args.db_name) as env:
  File "/usr/lib/python3.12/contextlib.py", line 137, in __enter__
    return next(self.gen)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 140, in _create_env_context
    with Registry.new(db_name).cursor() as cr:
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 199, in new
    load_modules(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 464, in load_modules
    load_module_graph(
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 178, in load_module_graph
    load_openerp_module(package.name)
  File "/home/odoo/src/odoo/odoo/modules/module.py", line 506, in load_openerp_module
    __import__(qualname)
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/__init__.py", line 1, in <module>
    from . import models
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/__init__.py", line 3, in <module>
    from . import account_fiscalyear_closing
  File "<frozen importlib._bootstrap>", line 1415, in _handle_fromlist
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 995, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 348, in <module>
    class AccountFiscalyearClosingConfig(models.Model):
  File "/home/odoo/src/user/account_fiscal_year_closing/models/account_fiscalyear_closing.py", line 381, in AccountFiscalyearClosingConfig
    _("Code must be unique per fiscal year closing!"),
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 580, in get_text_alias
    module, lang = _get_translation_source(1)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 569, in _get_translation_source
    lang = lang or _get_lang(frame, default_lang)
  File "/home/odoo/src/odoo/odoo/tools/translate.py", line 560, in _get_lang
    _logger.log(log_level, 'no translation language detected, skipping translation %s', frame, stack_info=True)

2026-06-19 17:16:55,238 27 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-19 17:16:55,238 27 WARNING ? odoo.registry: Model attribute '_sql_constraints' is no longer supported, please define models.Constraint on the model. 

2026-06-19 17:16:55,805 27 INFO ? odoo.modules.loading: 111 modules loaded in 2.40s, 0 queries (+0 extra) 

2026-06-19 17:16:55,937 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.name: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,937 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.company_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,937 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.check_draft_moves: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,937 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.year: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,937 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.date_start: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,938 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.date_end: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,938 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.date_opening: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,938 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.closing_template_id: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 

2026-06-19 17:16:55,938 27 WARNING ? odoo.fields: Field account.fiscalyear.closing.move_config_ids: unknown parameter 'states', if this is an actual parameter you may want to override the method _valid_field_parameter on the relevant model in order to allow it 


2026-06-19 17:16:59,049 27 WARNING ? odoo.modules.loading: Module analytic demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 460, in _tag_record
    record = model._load_records([data], self.mode == 'update')
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5194, in _load_records
    records = self._load_records_create([data['values'] for data in to_create])
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 5101, in _load_records_create
    records = self.create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/mail/models/mail_thread.py", line 328, in create
    threads = super(MailThread, self).create(vals_list)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/decorators.py", line 365, in create
    return method(self, vals_list)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4742, in create
    records._check_company()
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4097, in _check_company
    raise UserError("\n".join(lines))
odoo.exceptions.UserError: Uh-oh! You’ve got some company inconsistencies here:
- “Our Super Product - Acme Corporation” belongs to company “” while “Customer” (partner_id: 'Acme Corporation') belongs to another company.
To avoid a mess, no company crossover is allowed!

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
odoo.tools.convert.ParseError: while parsing /home/odoo/src/odoo/addons/analytic/data/analytic_account_demo.xml:24, somewhere inside
<record id="analytic_our_super_product" model="account.analytic.account">
            <field name="name">Our Super Product</field>
            <field name="partner_id" ref="base.res_partner_2"/>
            <field name="plan_id" ref="analytic.analytic_plan_projects"/>
            <field name="company_id" eval="False"/>
        </record>

2026-06-19 17:17:16,566 27 ERROR ? odoo.sql_db: bad query: b'RELEASE SAVEPOINT "b4f33550-6c02-11f1-9886-d635376f8abf"'
ERROR: savepoint "b4f33550-6c02-11f1-9886-d635376f8abf" does not exist
 

2026-06-19 17:17:16,566 27 WARNING ? odoo.modules.loading: Module l10n_ve_binaural demo data failed to install, installed without demo data 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 72, in load_demo
    with env.cr.savepoint(flush=False):
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 116, in __exit__
    self.close(rollback=exc_type is not None)
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 120, in close
    self._close(rollback)
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 128, in _close
    self._cr.execute('RELEASE SAVEPOINT "%s"' % self.name)
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.InvalidSavepointSpecification: savepoint "b4f33550-6c02-11f1-9886-d635376f8abf" does not exist

2026-06-19 17:17:16,567 27 ERROR ? odoo.sql_db: bad query: b"SELECT model, res_id FROM ir_model_data WHERE module='base' AND name='demo_failure_todo'"
ERROR: current transaction is aborted, commands ignored until end of transaction block
 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 72, in load_demo
    with env.cr.savepoint(flush=False):
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 116, in __exit__
    self.close(rollback=exc_type is not None)
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 120, in close
    self._close(rollback)
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 128, in _close
    self._cr.execute('RELEASE SAVEPOINT "%s"' % self.name)
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.InvalidSavepointSpecification: savepoint "b4f33550-6c02-11f1-9886-d635376f8abf" does not exist


During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo-bin", line 6, in <module>
    odoo.cli.main()
  File "/home/odoo/src/odoo/odoo/cli/command.py", line 133, in main
    command().run(args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 109, in run
    parsed_args.func(parsed_args)
  File "/home/odoo/src/odoo/odoo/cli/module.py", line 189, in _force_demo
    force_demo(env)
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 103, in force_demo
    load_demo(env, package, {}, 'init')
  File "/home/odoo/src/odoo/odoo/modules/loading.py", line 81, in load_demo
    todo = env.ref('base.demo_failure_todo', raise_if_not_found=False)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/environments.py", line 166, in ref
    res_model, res_id = self['ir.model.data']._xmlid_to_res_model_res_id(
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2290, in _xmlid_to_res_model_res_id
    return self._xmlid_lookup(xmlid)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/cache.py", line 98, in lookup
    return self.lookup(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/cache.py", line 155, in lookup
    value = self.method(*args, **kwargs)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2280, in _xmlid_lookup
    self.env.cr.execute(query, [module, name])
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.InFailedSqlTransaction: current transaction is aborted, commands ignored until end of transaction block

odoo-bin process returned error code 1. Please check install.log