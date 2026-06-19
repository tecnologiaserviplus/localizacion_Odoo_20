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
