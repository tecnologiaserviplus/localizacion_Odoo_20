# Registro de Modificaciones de Localización Binaural (Odoo 19)

Este archivo mantiene un registro de los cambios realizados para estabilizar y portar la localización venezolana a la versión de Odoo 19, basados en la configuración funcional probada de Odoo 17.

## 2026-06-19 - Corrección de dependencias en `l10n_ve_accountant`

**Problema:** Error al instalar en Odoo.sh por falta de los módulos `account_invoice_pricelist` y `account_invoice_pricelist_sale`. Estos módulos no están presentes en Odoo 17 ni en los addons estándar de Odoo 19.

**Solución:** Se comentaron las dependencias de estos módulos en el archivo `__manifest__.py` de `l10n_ve_accountant` para que el módulo base pueda ser instalado sin problemas.

**Diff:**
```diff
--- a/custom_addons/l10n_ve_accountant/__manifest__.py
+++ b/custom_addons/l10n_ve_accountant/__manifest__.py
@@ -18,8 +18,8 @@
         "l10n_ve_base",
         "l10n_ve_rate",
         "l10n_ve_contact",
-        "account_invoice_pricelist",
-        "account_invoice_pricelist_sale"
+        # "account_invoice_pricelist",
+        # "account_invoice_pricelist_sale"
     ],
     "data": [
```

## 2026-06-19 - Deshabilitar instalación de `l10n_ve_price_list`

**Problema:** Tras solucionar la dependencia en `l10n_ve_accountant`, Odoo.sh intentó instalar `l10n_ve_price_list` (ya sea por pruebas automáticas o despliegue global), el cual también depende de `account_invoice_pricelist` y hereda fuertemente de sus vistas. Este módulo no existía en la Odoo 17 funcional.

**Solución:** Se agregó `"installable": False` en su `__manifest__.py` para que Odoo ignore por completo el módulo y no intente instalarlo ni cargar sus vistas.

**Diff:**
```diff
--- a/custom_addons/l10n_ve_price_list/__manifest__.py
+++ b/custom_addons/l10n_ve_price_list/__manifest__.py
@@ -17,5 +17,6 @@
     ],
     "application": True,
     "images": ["static/description/icon.png"],
+    "installable": False,
 }
```
