# Manual del Sistema Odoo - Adaptación Normativa SENIAT (Fase 1)

**Preámbulo:**
El presente documento describe la arquitectura y el catálogo de módulos de la localización venezolana (Serviplus) implementados en el sistema Odoo 19. Este catálogo es el primer paso para documentar exhaustivamente el funcionamiento del sistema ante requerimientos y normativas del Servicio Nacional Integrado de Administración Aduanera y Tributaria (SENIAT). 

A continuación, se detalla cada uno de los módulos desarrollados o adaptados, su función principal, autoría, versión, y sus dependencias técnicas (cómo se vinculan entre sí para garantizar el flujo operativo y contable del sistema).

## Listado de Módulos de la Localización

### Venezuela - Cierre Fiscal (account_fiscal_year_closing)
- **Versión:** 1.0
- **Autor:** Tecnativa, Odoo Community Association (OCA)
- **Dependencias:** account
- **Función Principal:** Asistente genérico y automatizado para realizar los asientos contables de cierre de año fiscal, saldando las cuentas de resultados y trasladando los saldos a las cuentas de patrimonio de forma transparente.

### Venezuela - Plan de cuentas (l10n_serviplus)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, account, account_accountant, stock, sale, contacts
- **Función Principal:** Plantilla base ('Template') que provee la estructura inicial del plan de cuentas, impuestos y diarios específicos orientados a empresas de servicios bajo la normativa venezolana.

### Venezuela - Contabilidad (l10n_ve_accountant)
- **Versión:** 19.0.1.0.2
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, web, account, account_reports, purchase, sale, l10n_ve_base, l10n_ve_rate, l10n_ve_contact
- **Función Principal:** Módulo principal ('Core') de Contabilidad para Venezuela. Expande la funcionalidad contable nativa de Odoo adaptando los libros de compra/venta, comprobantes de retención y reportes financieros (Balance, Estado de Resultados) exigidos por el SENIAT.

### Venezuela - Cierre Fiscal (l10n_ve_account_fiscalyear_closing)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** account_fiscal_year_closing, l10n_ve_contact, l10n_ve_rate
- **Función Principal:** Extensión del cierre fiscal adaptada a Venezuela. Permite gestionar el cierre considerando las variaciones por la moneda dual, los efectos del IGTF y las normativas de presentación de saldos del SENIAT.

### Venezuela - Auditoría (l10n_ve_auditlog)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_accountant, l10n_ve_payment_extension
- **Función Principal:** Módulo de auditoría y trazabilidad. Registra de manera inmutable todos los cambios, creaciones y eliminaciones de registros críticos (facturas, pagos, diarios) para cumplir con las exigencias de auditoría e inspección fiscal del SENIAT.

### Venezuela - Base (l10n_ve_base)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, web
- **Función Principal:** Módulo estructural base de la localización. Provee campos, validaciones y datos maestros fundamentales (como el RIF y Cédula) que son compartidos y requeridos por el resto de los módulos de la localización venezolana.

### Venezuela - Contactos (l10n_ve_contact)
- **Versión:** 1.3
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, contacts, account, l10n_ve_rate, l10n_ve_location
- **Función Principal:** Especialización del modelo de contactos (Clientes/Proveedores). Añade validaciones estrictas de formato para el RIF, Cédula de Identidad, y permite la clasificación del tipo de contribuyente (Ordinario, Especial, Formal) para determinar los impuestos aplicables.

### Venezuela - Sincronización de Tasa de Cambio (l10n_ve_currency_rate_live)
- **Versión:** 1.3
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_rate, currency_rate_live
- **Función Principal:** Integración automatizada para la actualización diaria de la tasa de cambio oficial del Banco Central de Venezuela (BCV), garantizando que las operaciones en moneda extranjera usen la tasa legal vigente para el cálculo de impuestos.

### Venezuela - Donaciones (l10n_ve_donation)
- **Versión:** 19.0.1.0.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_accountant, l10n_ve_stock, l10n_ve_invoice, l10n_ve_sale
- **Función Principal:** Gestión contable y registro de donaciones. Adapta el tratamiento fiscal de las donaciones para facilitar el cálculo de deducciones y exenciones aplicables en la declaración definitiva del Impuesto Sobre la Renta (ISLR).

### Venezuela - Filtro Socio (l10n_ve_filter_partner)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** web
- **Función Principal:** Herramienta de filtrado y búsqueda avanzada de contactos (por RIF, Nombre Comercial, Cédula) para agilizar la emisión de documentos fiscales en POS/Facturación y evitar la duplicidad de registros en la base de datos.

### Venezuela - Bloqueo Días Fiscales (l10n_ve_fiscal_lock_days)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, account_accountant, l10n_ve_accountant
- **Función Principal:** Sistema de seguridad y bloqueo de períodos fiscales. Impide la modificación, creación o cancelación de documentos contables en fechas y períodos (meses/años) que ya han sido declarados y cerrados ante el SENIAT.

### Venezuela - Anticipos e IGTF (l10n_ve_igtf)
- **Versión:** 19.0.1.2.2
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, l10n_ve_accountant, l10n_ve_invoice, l10n_ve_tax_payer, l10n_ve_base
- **Función Principal:** Implementación del Impuesto a las Grandes Transacciones Financieras (IGTF). Automatiza el cálculo, retención y contabilización del impuesto (3%) sobre pagos recibidos o realizados en moneda extranjera o criptoactivos según la ley vigente.

### Venezuela - Facturación (l10n_ve_invoice)
- **Versión:** 19.0.1.0.1
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_rate, l10n_ve_base, l10n_ve_accountant, l10n_ve_contact, od_journal_sequence, account_debit_note
- **Función Principal:** Módulo núcleo de Facturación Fiscal. Adapta las facturas nativas de Odoo para exigir números de control, formatos de impresión estipulados por la Providencia 0071, y validaciones estrictas de correlatividad y fecha de emisión.

### Venezuela - Facturación Digital (l10n_ve_invoice_digital)
- **Versión:** 1.1
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, account, l10n_ve_igtf, account_debit_note, l10n_ve_invoice, l10n_ve_iot_mf, l10n_ve_stock_account, l10n_ve_payment_extension, stock
- **Función Principal:** Módulo de Facturación Digital. Encargado de gestionar la emisión de facturas electrónicas, digitalización de documentos fiscales y su comunicación/integración con las máquinas fiscales (IoT) y normativas de impuestos vigentes, incluyendo el IGTF.

### Venezuela - Facturación - Lealtad (l10n_ve_invoice_loyalty)
- **Versión:** 19.0.1.0.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_invoice, loyalty
- **Función Principal:** Integración de los programas de lealtad, puntos y descuentos con la facturación fiscal, asegurando que las bases imponibles y los impuestos (IVA/IGTF) se calculen de forma precisa y legal tras aplicar promociones.

### Venezuela - IoT / Maquina Fiscal (l10n_ve_iot_mf)
- **Versión:** 19.0.1.0.1
- **Autor:** tecnologiaserviplus
- **Dependencias:** iot, account, web, l10n_ve_invoice, l10n_ve_tax_payer, l10n_ve_stock_account
- **Función Principal:** Módulo puente (IoT) para la comunicación directa de Odoo con las Máquinas Fiscales físicas homologadas por el SENIAT. Envía los comandos de impresión de facturas, notas de crédito y reportes Z desde el navegador hacia el hardware fiscal.

### Venezuela - Localización (l10n_ve_location)
- **Versión:** 1.1
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, contacts
- **Función Principal:** Estructura geográfica oficial de Venezuela. Carga la base de datos completa de Estados, Municipios y Parroquias para normalizar las direcciones fiscales de los contactos y sucursales en los formatos de impresión.

### Venezuela - Retenciones (l10n_ve_payment_extension)
- **Versión:** 19.0.2.0.3
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, account, l10n_ve_rate, l10n_ve_accountant, l10n_ve_invoice, l10n_ve_location, l10n_ve_contact, l10n_ve_tax_payer, product, stock
- **Función Principal:** Extensión del motor de pagos. Incorpora la gestión avanzada de comprobantes de retención (IVA, ISLR, Municipales), permitiendo registrar el pago del monto neto y generar automáticamente la deuda fiscal transitoria en los diarios correspondientes.

### Venezuela - POS (Punto de Venta) (l10n_ve_pos)
- **Versión:** 1.1
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, point_of_sale, l10n_ve_rate, l10n_ve_contact, l10n_ve_stock, l10n_ve_location, l10n_ve_accountant
- **Función Principal:** Adaptación del Punto de Venta (POS) a la normativa SENIAT. Restringe funciones de borrado de tickets, garantiza la correlatividad estricta, e incorpora la solicitud obligatoria del RIF/Cédula y Razón Social para facturación rápida en caja.

### Venezuela - POS con IGTF (l10n_ve_pos_igtf)
- **Versión:** 1.0
- **Autor:** Serviplusdev
- **Dependencias:** base, l10n_ve_pos, l10n_ve_igtf
- **Función Principal:** Extensión del Punto de Venta (POS) para calcular y aplicar dinámicamente el Impuesto a las Grandes Transacciones Financieras (IGTF) cuando el cajero indica que el cliente pagará en efectivo con divisas extranjeras (USD/EUR).

### Venezuela - Integración de Punto de Venta con Maquina Fiscal (l10n_ve_pos_mf)
- **Versión:** 1.1
- **Autor:** Serviplus.dev
- **Dependencias:** point_of_sale, l10n_ve_pos, pos_iot, l10n_ve_iot_mf
- **Función Principal:** Integración directa del Punto de Venta (POS) con las Máquinas Fiscales locales, garantizando que cada ticket emitido en pantalla se imprima simultánea y legalmente en el hardware fiscal conectado en la tienda.

### Venezuela - reglas para listas de precio (l10n_ve_price_list)
- **Versión:** 1.2
- **Autor:** tecnologiaserviplus
- **Dependencias:** account, account_invoice_pricelist, l10n_ve_sale
- **Función Principal:** Módulo de listas de precios adaptadas al esquema multi-moneda venezolano. Permite fijar los precios base de los productos en divisas (USD) y facturar en moneda nacional (VES), recalculando dinámicamente según la tasa BCV activa del día.

### Venezuela - Compras (l10n_ve_purchase)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** purchase, account
- **Función Principal:** Módulo de Compras Fiscales. Adapta el registro de facturas de proveedores para exigir el Número de Control, Número de Factura y generar los comprobantes de retención correspondientes (IVA/ISLR) de forma automatizada al validar el documento.

### Venezuela - Tipo de cambio (l10n_ve_rate)
- **Versión:** 1.1
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, l10n_ve_base
- **Función Principal:** Módulo central para la gestión multi-moneda (Moneda Dual/Bimonetaria). Refactoriza la contabilidad de Odoo para mostrar de manera paralela y precisa los saldos, precios y reportes tanto en Bolívares (VES) como en la moneda de referencia (USD).

### Venezuela - Referencias Bancarias (l10n_ve_ref_bank)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_invoice
- **Función Principal:** Base de datos de instituciones financieras. Carga el catálogo oficial de bancos nacionales e internacionales que operan en Venezuela, facilitando el registro, conciliación bancaria y la estandarización de las cuentas de pago.

### Venezuela - Ventas (l10n_ve_sale)
- **Versión:** 19.0.1.0.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, l10n_ve_base, sale, l10n_ve_rate, l10n_ve_contact, l10n_ve_invoice, l10n_ve_filter_partner, l10n_ve_stock
- **Función Principal:** Módulo de Ventas adaptado a Venezuela. Asegura que los presupuestos (cotizaciones) cumplan con normativas informativas de tasa de cambio y facilita el flujo ininterrumpido desde la orden de venta hasta la generación de la factura fiscal.

### Venezuela - Seguridad SENIAT (l10n_ve_seniat_security)
- **Versión:** 1.0
- **Autor:** Antigravity / Odoo Community
- **Dependencias:** base, account, sale, purchase, stock, point_of_sale
- **Función Principal:** Configuración estricta de permisos y roles. Establece una segregación de funciones (cumplimiento de Providencia 0071) para garantizar que los perfiles operativos no puedan alterar registros contables o eliminar documentos fiscales ya emitidos.

### Venezuela - Serviplus (l10n_ve_serviplus)
- **Versión:** 1.0
- **Autor:** Odoo S.A., Serviplus C.A
- **Dependencias:** account
- **Función Principal:** Módulo base ('Core') que provee el Plan de Cuentas estándar (Chart of Accounts) adaptado para Venezuela. Incluye la estructura inicial de cuentas contables, impuestos base y configuraciones que cumplen con las mejores prácticas contables del país.

### Venezuela - Inventario (l10n_ve_stock)
- **Versión:** 19.0.1.0.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** stock, product, l10n_ve_rate, stock_delivery
- **Función Principal:** Módulo de Inventario adaptado. Agrega controles y campos a las Guías de Despacho (Albaranes), asegurando la correlatividad y el cumplimiento de los requisitos legales exigidos por el SENIAT para el traslado de mercancía en el territorio nacional.

### Venezuela - Inventario/Contabilidad (l10n_ve_stock_account)
- **Versión:** 19.0.1.1.4
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_stock, l10n_ve_invoice, l10n_ve_accountant, l10n_ve_sale, l10n_ve_donation, sale_stock, web
- **Función Principal:** Integración contable del inventario. Garantiza que la valoración de inventario automatizada, los movimientos de almacén y el costo de ventas se reflejen correcta y simultáneamente en la moneda local y en la moneda dual de referencia.

### Venezuela - Inventario/Compras (l10n_ve_stock_purchase)
- **Versión:** 1.1
- **Autor:** tecnologiaserviplus
- **Dependencias:** purchase_stock
- **Función Principal:** Enlace normativo entre Compras e Inventario. Permite trazar los números de factura y de control del proveedor desde el momento de la recepción física de la mercancía hasta su registro definitivo en la cuenta por pagar contable.

### Venezuela - Libro de Inventario (l10n_ve_stock_reports)
- **Versión:** 1.0
- **Autor:** Serviplusdev
- **Dependencias:** stock, account, sale_stock
- **Función Principal:** Reportes avanzados de inventario con formato fiscal. Incluye el Libro de Inventarios (relación detallada de entradas, salidas y existencias valoradas) estipulado en las normativas del Impuesto Sobre la Renta (ISLR).

### Venezuela - Studio (l10n_ve_studio)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** l10n_ve_base
- **Función Principal:** Módulo restrictivo que limita o deshabilita ciertas capacidades de personalización de Odoo Studio. Evita que usuarios administradores modifiquen accidentalmente campos, vistas o modelos que son críticos para el cumplimiento fiscal del SENIAT.

### Serviplus - Monto Sugerido en Pago (l10n_ve_suggested_amount)
- **Versión:** 19.0.1.0.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** account, l10n_ve_accountant
- **Función Principal:** Herramienta de usabilidad que sugiere automáticamente los montos exactos en el asistente de registro de pagos, calculando la equivalencia en divisas o moneda local según la tasa BCV activa en la fecha del pago.

### Venezuela - Contribuyente (Técnico) (l10n_ve_tax_payer)
- **Versión:** 1.0
- **Autor:** tecnologiaserviplus
- **Dependencias:** base, l10n_ve_rate, l10n_ve_accountant
- **Función Principal:** Base de datos técnica para definir y tipificar el comportamiento fiscal de las empresas (Contribuyente Ordinario, Especial, Formal) y automatizar los porcentajes e impuestos de retención que aplican a cada perfil.

### Journal Sequence For Odoo 18 (od_journal_sequence)
- **Versión:** 1.0
- **Autor:** Odoo Developers
- **Dependencias:** account
- **Función Principal:** Módulo de infraestructura técnica que restituye y garantiza la asignación estricta de secuencias alfanuméricas continuas y sin saltos para los diarios contables, un requisito ineludible en auditorías e inspecciones del SENIAT.

