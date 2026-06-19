Error de servidor de Odoo

RPC_ERROR
Odoo Server Error

Occured on tecnologiaserviplus-test-19-main-33792106.dev.odoo.com on model res.config.settings on 2026-06-19 17:52:30 GMT

Traceback (most recent call last):
  File "/home/odoo/src/odoo/odoo/http.py", line 2302, in _serve_db
    return service_model.retrying(serve_func, env=self.env)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/service/model.py", line 188, in retrying
    result = func()
             ^^^^^^
  File "/home/odoo/src/odoo/odoo/http.py", line 2357, in _serve_ir_http
    response = self.dispatcher.dispatch(rule.endpoint, args)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/http.py", line 2572, in dispatch
    result = self.request.registry['ir.http']._dispatch(endpoint)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_http.py", line 353, in _dispatch
    result = endpoint(**request.params)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/http.py", line 811, in route_wrapper
    result = endpoint(self, *args, **params_ok)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/web/controllers/dataset.py", line 38, in call_button
    action = call_kw(request.env[model], method, args, kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/service/model.py", line 97, in call_kw
    result = method(recs, *args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/addons/base/models/res_config.py", line 372, in execute
    self.set_values()
  File "/home/odoo/src/odoo/addons/sale/wizard/res_config_settings.py", line 124, in set_values
    super().set_values()
  File "/home/odoo/src/odoo/addons/point_of_sale/models/res_config_settings.py", line 193, in set_values
    super(ResConfigSettings, self).set_values()
  File "/home/odoo/src/odoo/addons/purchase/models/res_config_settings.py", line 38, in set_values
    super().set_values()
  File "/home/odoo/src/odoo/addons/stock/models/res_config_settings.py", line 101, in set_values
    super().set_values()
  File "/home/odoo/src/odoo/addons/account/models/res_config_settings.py", line 223, in set_values
    self.env['account.chart.template'].try_loading(self.chart_template, company=self.company_id)
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 171, in try_loading
    return self._load(template_code, company, install_demo, force_create)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 238, in _load
    self._post_load_data(template_code, company, template_data)
  File "/home/odoo/src/enterprise/accountant/models/chart_template.py", line 8, in _post_load_data
    super()._post_load_data(template_code, company, template_data)
  File "/home/odoo/src/enterprise/account_accountant/models/account_chart_template.py", line 57, in _post_load_data
    super()._post_load_data(template_code, company, template_data)
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 769, in _post_load_data
    self.env['ir.default'].set(model, field, self.ref(value).id, company_id=company.id)
                                             ^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 1233, in ref
    or self.env.ref(self.company_xmlid(xmlid, self.env.company.parent_ids[0]), raise_if_not_found)
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/home/odoo/src/odoo/odoo/addons/base/models/ir_model.py", line 2283, in _xmlid_lookup
    raise ValueError('External ID not found in the system: %s' % xmlid)
ValueError: External ID not found in the system: account.1_account_activa_account_1122001

The above server error caused the following client error:
RPC_ERROR: Odoo Server Error
    RPC_ERROR
        at makeErrorFromResponse (https://tecnologiaserviplus-test-19-main-33792106.dev.odoo.com/web/assets/0902d68/web.assets_web.min.js:3200:165)
        at XMLHttpRequest.<anonymous> (https://tecnologiaserviplus-test-19-main-33792106.dev.odoo.com/web/assets/0902d68/web.assets_web.min.js:3207:13)