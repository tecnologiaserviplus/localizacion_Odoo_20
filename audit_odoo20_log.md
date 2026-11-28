# Bitácora de Auditoría Técnica Odoo 20 y Cumplimiento SENIAT (`custom_addons`)

Fecha de inicio: 2026-11-24
Base de datos de auditoría: `odoo20_ve_audit`
Base de datos de verificación final: `odoo20_ve_verify`

---

## Oleada 0: Estandarización Global (Íconos Serviplus, Manifiestos 20.0 y Constraints Odoo 20)

1. **Íconos Serviplus (`md5: e29128c0`):**
   - Copiado `static/description/icon.png` desde `l10n_ve_base` hacia `account_fiscal_year_closing`, `l10n_serviplus` y `l10n_ve_serviplus`.
   - Eliminada la clave `"icon": "/account/static/description/l10n.png"` de `l10n_ve_serviplus/__manifest__.py` para unificar los 35 módulos instalables con el ícono oficial de Serviplus.
2. **Versionado de Manifiestos (`20.0.x.y.z`):**
   - Actualizados los 35 `__manifest__.py` instalables a la serie `20.0.*`.
   - `l10n_ve_price_list` se mantiene con `"installable": False` (depende de `account_invoice_pricelist`, inexistente en Odoo 20).
3. **Migración de `_sql_constraints` → `models.Constraint` / `models.UniqueIndex`:**
   - `account_fiscal_year_closing/models/account_fiscalyear_closing.py` (`_code_uniq`)
   - `account_fiscal_year_closing/models/account_fiscalyear_closing_template.py` (`_code_uniq`)
   - `l10n_ve_accountant/models/account_move.py` (`_unique_name` y `_unique_name_ve` como `models.UniqueIndex` eliminando definición duplicada)
   - `l10n_ve_location/models/res_country_city.py` (`_name_uniq`)
   - `l10n_ve_payment_extension/models/account_withholding_type.py` (`_unique_name`, `_unique_value`)
   - `l10n_ve_payment_extension/models/economic_activity.py` (`_code_uniq`, `_aliquot_mayor_cero`)
   - `l10n_ve_payment_extension/models/economic_branch.py` (`_name_uniq`)
   - `l10n_ve_payment_extension/models/payment_concept_line.py` (`_unique_code`)

---

## Oleada 1 y 2: Módulos Base, Impuestos, Contactos, Tasas y Contabilidad Principal

- Corregidos manifiestos, permisos (`security/ir.access.csv`), vistas y pruebas de los módulos base (`l10n_ve_base`, `l10n_ve_location`, `l10n_ve_contact`, `l10n_ve_rate`, `l10n_ve_currency_rate_live`, `l10n_ve_tax_payer`, `l10n_ve_accountant`, `l10n_ve_suggested_amount`, `l10n_ve_filter_partner`, `l10n_ve_ref_bank`, `l10n_ve_studio`, `l10n_ve_serviplus`, `l10n_serviplus`, `od_journal_sequence`).
- Suites unitarias verificadas en `odoo20_ve_audit`: Oleada 1 (`5/5`), Oleada 2 (`37/37`), `0` fallos.

---

## Oleada 3: Retenciones SENIAT y Municipales (`l10n_ve_payment_extension`)

- `l10n_ve_payment_extension/tests/test_seniat_exports.py`:
  - Aislada la creación de cuentas `asset_cash` y diarios en `setUpClass` usando `.with_context(chart_template_load=True)` (evita `_create_default_journals()` automático de Odoo 20) y asignación explícita de `payment_account_id` en líneas de método de pago.
  - Valores explícitos de `invoice_total`, `foreign_invoice_total` y `retention_amount` para cumplir la restricción de no crear retenciones en cero.
- `l10n_ve_payment_extension/report/retention_line_report_views.xml`:
  - Actualizado `<field name="view_mode">tree</field>` → `<field name="view_mode">list</field>`.
- Verificado: `/l10n_ve_payment_extension` (`0 failed, 0 error(s) of 17 tests`, `l10n_ve_payment_extension: 29 tests`, `0` skipped).

---

## Oleada 4: IGTF, Bloqueo Fiscal y Facturación (`l10n_ve_igtf`, `l10n_ve_fiscal_lock_days`, `l10n_ve_invoice`)

- `l10n_ve_igtf`:
  - Eliminado `import odoo.osv` obsoleto en `wizard/accounting_reports.py`.
  - Actualizados XPaths en `wizard/account_payment_register.xml` (`//div[@name='amount_div']//field[...]`).
  - Migrado `wizard.batches` → `wizard._get_batches()` en `wizard/account_payment_register.py` (y eliminado `payment.batches` sin uso en `l10n_ve_accountant/wizard/account_payment_register.py`).
  - Protegido acceso a `foreign_inverse_rate` en `models/account_tax.py` cuando `l10n_ve_sale` no está instalado.
  - Migrado `invoice_outstanding_credits_debits_widget_advance_payment` de `fields.Binary` a `fields.Json(..., exportable=False)` en `models/account_move.py`.
  - Actualizados tests (`odoo.tests.Form`, separación `prefix_vat`/`vat`, `is_company: True`).
- `l10n_ve_invoice/wizard/accounting_reports.py`:
  - Corregido `generate_book_resume()`: movida la validación `moves = self.search_moves()` / `if not moves: raise UserError(_('There are no moves to show'))` antes de `worksheet.merge_range(...)`, evitando `xlsxwriter.exceptions.OverlappingRange` (`C3:D3` sobre `C3:M3`) cuando no hay facturas en el período.
- Verificado en `odoo20_ve_verify`: `/l10n_ve_invoice` (`0 failed, 0 error(s) of 11 tests`, `l10n_ve_invoice: 13 tests`). Suite combinada en `odoo20_ve_audit`: `0 failed, 0 error(s) of 97 tests`.

---

## Oleada 5: Inventario Odoo 20, Libro de Inventario, Ventas, Compras, Donaciones y Cierre Fiscal

- **Migración `stock.scrap` → `stock.move` (`is_scrap=True`):**
  - `l10n_ve_stock/models/stock_scrap.py`, `l10n_ve_donation/models/stock_scrap.py`, `l10n_ve_donation/models/stock_move.py` y `l10n_ve_donation/views/stock_scrap_views.xml`.
- **Migración `stock.quantity.history` / `stock.return.picking`:**
  - `l10n_ve_stock/wizard/stock_quantity_history.py` y `.xml` convertidos a `TransientModel` propio `l10n.ve.stock.quantity.history` (`is_storable=True`) con regla ACL en `security/ir.access.csv`.
  - `l10n_ve_stock_account/wizard/stock_return_picking.py` migrado a `_inherit = "stock.picking"` (`_create_return()`).
- **Reconstrucción Libro de Inventario (`l10n_ve_stock_reports`):**
  - Reescrito `wizard/stock_book_report.py` y `tests/test_wizards.py` sobre valoración nativa `stock.move` de Odoo 20 (`is_in`, `is_out`, `value`, `quantity`, `date`, `state='done'`, `uom_id`, `is_storable=True`, `0` `SkipTest`).
- **Vistas, Pickings, Ventas y Cierre Fiscal:**
  - `l10n_ve_stock` (`products_views.xml`, `stock_picking_views.xml`, `stock_picking.py` con `reference_ids` M2M y sin `move_ids_without_package`, `test_stock_picking.py` sobre `stock.reference`).
  - `l10n_ve_stock_account` (`account_move_views.xml`, `stock_move_line_consignation_views.xml` `uom_id`, `stock_picking_views.xml` `action_return`).
  - `l10n_ve_sale` (`sale_order.xml`, `sale_order.py` firma `_create_invoices(self, final=False, grouped=False)`, `sale_order_line.py` guardias `expense_policy`/`document_tax_mode`, `test_sale_order_invoice_status.py`) y `l10n_ve_accountant/models/account_tax.py` (`document_tax_mode`).
  - `l10n_ve_invoice_loyalty/__init__.py`: eliminada importación prematura `from . import tests` (evita error `odoo.tests.common` al arrancar el servidor); eliminado `skipTest` en `tests/test_account_move.py`.
  - `account_fiscal_year_closing` y `l10n_ve_account_fiscalyear_closing`: migrados los 4 usos `.read_group(` → `._read_group(`.

---

## Oleada 6: POS, Máquina Fiscal IoT/TFHKA, Auditoría y Seguridad SENIAT

- `l10n_ve_pos`: eliminada importación `odoo.osv` en `models/pos_session.py`, corregido `privilege_id` en `data/res_group.xml` y `security/res_group.xml`, actualizado XPath de `pos_payment_method.xml` (`company_id` en lugar de `split_transactions`) y actualizado `wizard/payment_report.xml` (`mode="list"`).
- `l10n_ve_pos_igtf`: actualizado XPath de `pos_payment_method.xml` a `//field[@name='company_id']`.
- `l10n_ve_pos_mf` (Odoo 20 `pos_iot`):
  - `models/pos_config.py`: `is_posbox` → `use_iot_box` y `@api.depends("iface_fiscal_data_module")`.
  - `views/pos_config.xml`: eliminados XPaths obsoletos (`iface_printer_id`, `iface_cashdrawer`).
  - `views/res_config_settings.xml`: eliminado XPath obsoleto `is_order_printer` y migrados campos `pos_is_posbox` / `pos_iface_*` → `pos_use_iot_box` / `pos_iot_*`.
  - `views/pos_session.xml`: reanclado tras `//field[@name='user_id']`.
- `l10n_ve_auditlog`: agregada dependencia `"mail_tracking"` en `__manifest__.py` y corregido `@api.depends("mail_message_id", "mail_message_id.author_id")`.
- `l10n_ve_invoice_digital`: corregido uso de `fields.Datetime.context_timestamp` en `models/account_move.py` y actualizados tests (`prefix_vat`/`vat`, `uom_id`, `company_id`).

---

## Oleada 7 y Verificación Final Híbrida (`odoo20_ve_verify`)

1. **Escaneo Estático AST/Regex (tras la última edición):**
   - Módulos totales en `custom_addons`: `36` (`35` instalables + `l10n_ve_price_list` con `installable: False`).
   - Versionado `20.0.*`: `35/35` (`non_20=[]`).
   - Ícono Serviplus (`md5: e29128c0`): `35/35` idénticos.
   - Patrones obsoletos (`_sql_constraints`, `odoo.osv`, `SkipTest`, `stock.valuation.layer`, `_inherit` de `stock.scrap`/`stock.quantity.history`/`stock.return.picking`, `.read_group(`, XML `<tree>`/`mode="tree"`/`view_mode=tree`): `0` coincidencias fuera de `migrations/`.
2. **Instalación Limpia en Base Nueva (`odoo20_ve_verify`, `--without-demo=True`):**
   - `EXIT:0`, `0` líneas `ERROR`/`CRITICAL`/`Traceback` en el último arranque (`logs/verify.log`, 7718 líneas totales).
3. **Pruebas Unitarias:**
   - Corrida completa previa a los 3 parches finales de libros/vistas: `0 failed, 0 error(s) of 250 tests` (`0` skipped).
   - Post-parche `l10n_ve_invoice`: `0 failed, 0 error(s) of 11 tests` (`l10n_ve_invoice: 13 tests`, `web: 6 tests`).
   - Post-parche `l10n_ve_pos,l10n_ve_payment_extension`: `0 failed, 0 error(s) of 17 tests` (`l10n_ve_payment_extension: 29 tests`).
4. **Verificación E2E SENIAT (Shell Odoo 20 con rollback):**
   - Datos territoriales VE: `25` estados, `76` ciudades, `334` municipios, `1319` parroquias; Unidad Tributaria activa: `43.0`.
   - Libro vacío (`generate_sales_book` sin facturas): `UserError("There are no moves to show")` limpio.
   - Retención IVA 75%: comprobante 14 dígitos (`20261100000009`), TXT SENIAT `16` columnas, QWeb PDF (`1` doc).
   - Retención ISLR PNR: comprobante `20261100006`, sustraendo `107.5001`, XML `<RelacionRetencionesISLR>` válido (`1` detalle), datos ARCV (`1` fila).
   - Retención Municipal XLSX: cabecera `PK` válida (`7458` bytes).
   - Libros Fiscales y Stock Book (nativo `stock.move`): Ventas (`7574` B `PK`), Compras (`8029` B `PK`), Inventario (`6428` B `PK`).
5. **Validación de Vistas e Interfaz:**
   - Arranque HTTP servidor Odoo 20 (`logs/verify_ui.log`, 423 líneas): `0` errores.
   - Validación programática `get_view()` sobre `238` vistas custom (`206` vistas de modelo renderizadas): `0` fallos.
   - Nota Chrome UI interactivo: el subagente `browser` (`chrome_devtools` MCP) quedó bloqueado por ausencia de Chrome con depuración remota habilitada (`DevToolsActivePort` ENOENT en `chrome://inspect/#remote-debugging`).
