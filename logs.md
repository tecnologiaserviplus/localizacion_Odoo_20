Odoo Server Error

RPC_ERROR
Odoo Server Error

Occured on tecnologiaserviplus-test-19-main-33794374.dev.odoo.com on model res.config.settings on 2026-06-19 19:04:20 GMT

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
  File "/home/odoo/src/odoo/addons/sale_management/models/res_config_settings.py", line 24, in set_values
    super().set_values()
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
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 226, in _load
    data = self._get_chart_template_data(template_code)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/enterprise/account_accountant/models/account_chart_template.py", line 31, in _get_chart_template_data
    data = super()._get_chart_template_data(chart_template)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 832, in _get_chart_template_data
    data = func(self, template_code)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 60, in wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 1127, in _get_account_account
    return self._parse_csv(template_code, 'account.account')
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 1333, in _parse_csv
    key.split('/')[0]: evaluate(key, value, model_fields)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/addons/account/models/chart_template.py", line 1320, in evaluate
    return ast.literal_eval(value)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/odoo/src/odoo/odoo/_monkeypatches/ast.py", line 28, in literal_eval
    return orig_literal_eval(expr)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/ast.py", line 112, in literal_eval
    return _convert(node_or_string)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/ast.py", line 111, in _convert
    return _convert_signed_num(node)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/ast.py", line 85, in _convert_signed_num
    return _convert_num(node)
           ^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/ast.py", line 76, in _convert_num
    _raise_malformed_node(node)
  File "/usr/lib/python3.12/ast.py", line 73, in _raise_malformed_node
    raise ValueError(msg + f': {node!r}')
ValueError: malformed node or string on line 1: <ast.Name object at 0x7aefb678cb10>

The above server error caused the following client error:
RPC_ERROR: Odoo Server Error
    RPC_ERROR
        at makeErrorFromResponse (https://tecnologiaserviplus-test-19-main-33794374.dev.odoo.com/web/assets/4a6eeb6/web.assets_web.min.js:3200:165)
        at XMLHttpRequest.<anonymous> (https://tecnologiaserviplus-test-19-main-33794374.dev.odoo.com/web/assets/4a6eeb6/web.assets_web.min.js:3207:13)