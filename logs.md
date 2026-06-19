2026-06-19 18:26:57,025 28 ERROR ? odoo.sql_db: bad query: b'INSERT INTO "product_taxes_rel" ("prod_id", "tax_id") VALUES (13, 1) ON CONFLICT DO NOTHING'
ERROR: insert or update on table "product_taxes_rel" violates foreign key constraint "product_taxes_rel_tax_id_fkey"
DETAIL:  Key (tax_id)=(1) is not present in table "account_tax".

2026-06-19 18:26:36,988 21 CRITICAL tecnologiaserviplus-test-19-main-33793368 odoo.service.server: Failed to initialize database `tecnologiaserviplus-test-19-main-33793368`. 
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
odoo.tools.convert.ParseError: while parsing /home/odoo/src/user/l10n_ve_auditlog/views/auditlogs_views.xml:2
Invalid view type: 'tree'.
You might have used an invalid starting tag in the architecture.
Allowed types are: list, form, graph, pivot, calendar, kanban, search, qweb, cohort, gantt, grid, map, activity

View error context:
'-no context-'


2026-06-19 18:27:03,100 28 ERROR ? odoo.sql_db: bad query: b'RELEASE SAVEPOINT "7436cef6-6c0c-11f1-bb54-6a9dddc6f635"'
ERROR: savepoint "7436cef6-6c0c-11f1-bb54-6a9dddc6f635" does not exist
 

2026-06-19 18:27:03,100 28 WARNING ? odoo.modules.loading: Module l10n_ve_binaural demo data failed to install, installed without demo data 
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
psycopg2.errors.InvalidSavepointSpecification: savepoint "7436cef6-6c0c-11f1-bb54-6a9dddc6f635" does not exist

2026-06-19 18:27:03,101 28 ERROR ? odoo.sql_db: bad query: b"SELECT model, res_id FROM ir_model_data WHERE module='base' AND name='demo_failure_todo'"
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
psycopg2.errors.InvalidSavepointSpecification: savepoint "7436cef6-6c0c-11f1-bb54-6a9dddc6f635" does not exist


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