22/06/2026 16:28:37	ERROR	server	bad query: b'INSERT INTO "payment_concept_line" ("code", "create_date", "create_uid", "pay_from", "payment_concept_id", "percentage_tax_base", "tariff_id", "type_person_id", "write_date", "write_uid") VALUES (\'2\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.13, 1, 100.0, 1, 1, \'2026-06-22T20:28:36.828818\'::timestamp, 1), (\'3\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.0, 1, 90.0, 3, 2, \'2026-06-22T20:28:36.828818\'::timestamp, 1), (\'4\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.0, 1, 100.0, 2, 3, \'2026-06-22T20:28:36.828818\'::timestamp, 1), (\'5\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.0, 1, 90.0, 7, NULL, \'2026-06-22T20:28:36.828818\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "type_person_id" of relation "payment_concept_line" violates not-null constraint
DETAIL:  Failing row contains (4, null, 1, 7, 1, 1, 5, 2026-06-22 20:28:36.828818, 2026-06-22 20:28:36.828818, 0, 9


2026-06-22 20:28:37,733 21 ERROR tecnologiaserviplus-test-19-main-33894951 odoo.sql_db: bad query: b'INSERT INTO "payment_concept_line" ("code", "create_date", "create_uid", "pay_from", "payment_concept_id", "percentage_tax_base", "tariff_id", "type_person_id", "write_date", "write_uid") VALUES (\'2\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.13, 1, 100.0, 1, 1, \'2026-06-22T20:28:36.828818\'::timestamp, 1), (\'3\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.0, 1, 90.0, 3, 2, \'2026-06-22T20:28:36.828818\'::timestamp, 1), (\'4\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.0, 1, 100.0, 2, 3, \'2026-06-22T20:28:36.828818\'::timestamp, 1), (\'5\', \'2026-06-22T20:28:36.828818\'::timestamp, 1, 0.0, 1, 90.0, 7, NULL, \'2026-06-22T20:28:36.828818\'::timestamp, 1) RETURNING "id"'
ERROR: null value in column "type_person_id" of relation "payment_concept_line" violates not-null constraint
DETAIL:  Failing row contains (4, null, 1, 7, 1, 1, 5, 2026-06-22 20:28:36.828818, 2026-06-22 20:28:36.828818, 0, 90).
 

2026-06-22 20:28:37,739 21 WARNING tecnologiaserviplus-test-19-main-33894951 odoo.modules.loading: Transient module states were reset 

2026-06-22 20:28:37,740 21 ERROR tecnologiaserviplus-test-19-main-33894951 odoo.registry: Failed to load registry 

2026-06-22 20:28:37,742 21 CRITICAL tecnologiaserviplus-test-19-main-33894951 odoo.service.server: Failed to initialize database `tecnologiaserviplus-test-19-main-33894951`. 
Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 273, in _tag_function
    _eval_xml(self, rec, env)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 197, in _eval_xml
    result = method(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/user/l10n_ve_payment_extension/models/payment_concept.py", line 113, in _load_islr_concepts_from_csv
    self.env['payment.concept'].create({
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
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4711, in create
    records = self._create(data_list)
              ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/models.py", line 4887, in _create
    cr.execute(SQL(
  File "/home/odoo/src/odoo/odoo/sql_db.py", line 440, in execute
    self._obj.execute(query, params)
psycopg2.errors.NotNullViolation: null value in column "type_person_id" of relation "payment_concept_line" violates not-null constraint
DETAIL:  Failing row contains (4, null, 1, 7, 1, 1, 5, 2026-06-22 20:28:36.828818, 2026-06-22 20:28:36.828818, 0, 90).


The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/service/server.py", line 1550, in preload_registries
    registry = Registry.new(dbname, update_module=update_module, install_modules=config['init'], upgrade_modules=config['update'], reinit_modules=config['reinit'])
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/tools/func.py", line 88, in locked
    return func(inst, *args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/orm/registry.py", line 183, in new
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
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 605, in _tag_root
    f(rec)
  File "/home/odoo/src/odoo/odoo/tools/convert.py", line 618, in _tag_root
    raise ParseError('while parsing %s:%s, somewhere inside\n%s' % (
odoo.tools.convert.ParseError: while parsing /home/odoo/src/user/l10n_ve_payment_extension/data/payment_concept_data.xml:3, somewhere inside
<function model="payment.concept" name="_load_islr_concepts_from_csv"/>