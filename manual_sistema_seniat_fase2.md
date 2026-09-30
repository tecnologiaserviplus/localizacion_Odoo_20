# Manual del Sistema Odoo - Desglose Técnico y Normativo (Fase 2)

Este documento contiene el análisis detallado de cada módulo de la localización, explicando su funcionamiento interno y su alineación con las normativas fiscales del SENIAT.

---

<!-- Aquí comenzaremos a añadir los módulos 1 a 1 una vez apruebes la estructura -->

## 1. Venezuela - Base (`l10n_ve_base`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Base
- **ID Técnico:** `l10n_ve_base`
- **Autor:** Odoo Community / Serviplus
- **Dependencias Directas:** `base`, `contacts` (nativos de Odoo)

### 2. Propósito Normativo (Cumplimiento SENIAT)
Este módulo actúa como la piedra angular del cumplimiento legal en Venezuela. La legislación fiscal exige que todo documento contable y tributario (Facturas, Comprobantes de Retención, Notas de Crédito) identifique a los actores comerciales inequívocamente a través del Registro de Información Fiscal (RIF) o Cédula de Identidad (V, E, J, G, P, C). Este módulo introduce y tipifica estos campos legales en el núcleo de Odoo para que el sistema sea capaz de almacenar, validar y estructurar la información base antes de permitir cualquier operación comercial.

### 3. Flujo Operativo (Experiencia de Usuario)
- Cuando un usuario crea o edita un Contacto (Cliente o Proveedor), el módulo inyecta campos específicos en la ficha, tales como el selector de "Nacionalidad / Tipo de Documento" (V, E, J, G, etc.) y un campo dedicado para el número de identificación fiscal.
- El sistema aplica máscaras y validaciones lógicas automáticas en tiempo real para alertar al usuario si el formato ingresado es incorrecto o si faltan dígitos.

### 4. Impacto Contable y Libros Fiscales
- Aunque de manera directa no genera asientos contables (es un módulo maestro), su impacto es **transversal**. Los datos que este módulo recopila alimentan de manera obligatoria las cabeceras de los Libros de Compra y Venta, y representan el cruce clave de información (ID) para la generación de los archivos TXT de declaración de retenciones (IVA/ISLR) en el portal del SENIAT.

### 5. Restricciones y Seguridad (Antifraude)
- Realiza validaciones de la estructura y (dependiendo de la configuración) del dígito verificador del RIF. Esto previene el registro de contactos ficticios, errores de transcripción humanos (tecleo erróneo) o información que desencadenaría rechazos y multas por incumplimiento de deberes formales.
- Al asegurar que el dato origen esté correcto, previene que módulos dependientes (como Facturación) emitan documentos viciados de nulidad.

### 6. Configuración Inicial Requerida
- Es de naturaleza *Plug & Play*. No requiere parámetros globales adicionales, pero instaura como regla implícita que, desde su instalación, los usuarios deben ingresar correctamente los datos fiscales en la ficha de cada "Partner" (Contacto) para garantizar la operatividad de los demás módulos.

---

## 2. Venezuela - Contactos (`l10n_ve_contact`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Contactos
- **ID Técnico:** `l10n_ve_contact`
- **Autor:** Odoo Community / Serviplus
- **Dependencias Directas:** `base`, `contacts`, `l10n_ve_base`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Este módulo expande las capacidades del modelo base de clientes y proveedores. En el entorno tributario venezolano, no basta con tener un RIF; es indispensable clasificar jurídicamente al sujeto para determinar qué retenciones se le aplican. Cumple con la necesidad de tener perfiles fiscales precisos para garantizar la correcta aplicación del IVA e ISLR.

### 3. Flujo Operativo (Experiencia de Usuario)
- En la ficha del contacto, el usuario podrá ver campos adicionales para designar la personería jurídica (Natural, Jurídica, Gubernamental) y su domicilio fiscal.
- Permite diferenciar claramente entre Direcciones de Entrega y la Dirección Fiscal Principal (la cual es la única válida para facturación según el SENIAT).

### 4. Impacto Contable y Libros Fiscales
- Garantiza que al generar el Libro de Compras y Libro de Ventas, la razón social y la dirección fiscal aparezcan con la estructura y longitud de caracteres correcta. 
- Permite cruzar los datos del contacto con las tablas de retenciones para que el motor contable sepa cuánto retenerle al proveedor.

### 5. Restricciones y Seguridad (Antifraude)
- Previene que se facture a direcciones no fiscales.
- Bloquea la facturación si los datos obligatorios del contacto (como el número de RIF válido) están incompletos.

### 6. Configuración Inicial Requerida
- Requiere parametrizar correctamente las reglas de campos obligatorios en los contactos, indicando que el RIF y el Tipo de Documento no pueden quedar vacíos.

---

## 3. Venezuela - Contribuyente Técnico (`l10n_ve_tax_payer`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Contribuyente (Técnico)
- **ID Técnico:** `l10n_ve_tax_payer`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `base`, `l10n_ve_rate`, `l10n_ve_accountant`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Las leyes fiscales venezolanas dividen a los actores económicos en tres grandes categorías operativas: Contribuyente Ordinario, Formal y Especial (Sujeto Pasivo Especial). Esta categorización dictamina directamente si la empresa debe actuar como agente de retención de IVA (75% o 100%) y de ISLR. Este módulo crea la base técnica de estas clasificaciones.

### 3. Flujo Operativo (Experiencia de Usuario)
- En la pestaña de Facturación/Contabilidad de un Cliente o Proveedor, el analista asigna el "Tipo de Contribuyente".
- El usuario puede marcar a un proveedor como "Contribuyente Especial" y definir su porcentaje de retención base.

### 4. Impacto Contable y Libros Fiscales
- Es el gatillo (trigger) que le indica al motor de impuestos de Odoo (`account.tax`) si debe o no generar una línea de retención de IVA al validar una factura de compra.
- Impacta directamente el formato TXT de declaración de retenciones (IVA), marcando la transacción con los códigos fiscales correctos dependiendo del tipo de contribuyente.

### 5. Restricciones y Seguridad (Antifraude)
- Si un usuario olvida marcar a un proveedor como Especial cuando debería serlo, el sistema bloquearía la auto-generación del comprobante, lo cual forzaría una revisión extemporánea. Para evitarlo, la selección del tipo de contribuyente suele auditarse fuertemente.

### 6. Configuración Inicial Requerida
- Es mandatorio configurar a la propia compañía de Odoo (Mi Compañía) como Contribuyente Especial (si aplica) para que Odoo asuma el rol de agente de retención activo frente a sus proveedores.

---

## 4. Venezuela - Tasa de Cambio y Multimoneda (`l10n_ve_rate`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Tasa de Cambio Base
- **ID Técnico:** `l10n_ve_rate`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `account`, `base`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Debido a la economía bimonetaria y la obligación legal de registrar los hechos contables en la moneda de curso legal (Bolívar - VES), al mismo tiempo que se necesita una visualización financiera en moneda de referencia (USD), este módulo refactoriza el motor contable para garantizar que las bases imponibles, los impuestos y los totales se declaren estrictamente al cambio oficial de la fecha del documento, tal como lo exige el Código Orgánico Tributario.

### 3. Flujo Operativo (Experiencia de Usuario)
- Al crear una factura, el usuario visualiza de forma paralela los montos en moneda local (VES) y en la moneda extranjera (USD).
- El sistema congela (fija) la tasa de cambio de la factura en el momento de su validación, permitiendo que el usuario vea exactamente qué tasa BCV se usó en ese documento específico.

### 4. Impacto Contable y Libros Fiscales
- Cambia dramáticamente la contabilidad nativa de Odoo. Todos los asientos contables (`account.move.line`) guardan ahora un registro de su valor dual.
- Los Libros de Compra y Venta reportan los montos base y el impuesto en Bolívares usando la tasa histórica de la fecha de validación, garantizando que el pago de impuestos sea el que dicta el Banco Central.

### 5. Restricciones y Seguridad (Antifraude)
- Bloquea o dificulta la alteración de la tasa de cambio de una factura después de validada (Inmutabilidad), lo cual es crítico, ya que manipular la tasa altera la base imponible y se considera evasión fiscal.

### 6. Configuración Inicial Requerida
- Activación del modo multi-moneda en los Ajustes de Odoo. Creación de la moneda VES como moneda base de la compañía, y USD como moneda secundaria de referencia.

---

## 5. Tasa de Cambio BCV en Vivo (`l10n_ve_currency_rate_live`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Tasa BCV Live
- **ID Técnico:** `l10n_ve_currency_rate_live`
- **Autor:** Odoo Community / Serviplus
- **Dependencias Directas:** `account`, `l10n_ve_rate`

### 2. Propósito Normativo (Cumplimiento SENIAT)
El Banco Central de Venezuela establece diariamente la tasa de cambio oficial aplicable para las obligaciones tributarias y comerciales. Este módulo automatiza la obtención de esta tasa, mitigando el riesgo legal de que un operador humano olvide actualizarla o ingrese una tasa errónea, lo cual resultaría en facturas nulas o en ilícitos tributarios materiales por cálculo indebido de IVA o IGTF.

### 3. Flujo Operativo (Experiencia de Usuario)
- El usuario no interactúa directamente con el módulo de forma constante. Es un trabajo en segundo plano (Cron Job).
- El usuario administrador puede hacer clic en un botón "Actualizar Tasa BCV ahora" dentro de los ajustes de contabilidad para forzar la sincronización instantánea.

### 4. Impacto Contable y Libros Fiscales
- Al alimentar el maestro de tasas de cambio (`res.currency.rate`), define el factor de multiplicación y división para todos los asientos contables (pagos, facturas, comprobantes) que se ejecuten en ese día en específico.

### 5. Restricciones y Seguridad (Antifraude)
- Minimiza la intervención humana. Al obtener la tasa de fuentes web verificadas o APIs oficiales, evita que los vendedores alteren la tasa de cambio para favorecer a ciertos clientes o evadir el peso impositivo real.

### 6. Configuración Inicial Requerida
- Requiere programar la Acción Planificada (Cron Job) para que se ejecute diariamente en un horario donde el BCV ya haya publicado la tasa oficial (usualmente al final de la tarde).

---

## 6. Venezuela - Contabilidad (`l10n_ve_accountant`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Contabilidad
- **ID Técnico:** `l10n_ve_accountant`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `account`, `purchase`, `sale`, `l10n_ve_base`, `l10n_ve_rate`, `l10n_ve_contact`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Es el módulo "Core" y el corazón técnico del cumplimiento tributario venezolano en Odoo. La Ley del IVA y el Código Orgánico Tributario exigen un control exhaustivo sobre las compras, ventas y retenciones, obligando a los contribuyentes a llevar libros especiales con una estructura de columnas muy estricta (Bases Imponibles, Exentos, Alicuotas, Retenciones, Números de Control, etc.). 
Sin este módulo, Odoo sería un software estándar internacional incapaz de generar reportes válidos ante una auditoría fiscal. Este módulo inyecta toda la lógica requerida por la Providencia Administrativa SNAT/2015/0049 (y sus derivadas) para la emisión y declaración de retenciones, así como el formato tabular oficial de los Libros de Compra y Venta.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- **Menús Dedicados:** El equipo de contabilidad tiene acceso a nuevos menús bajo "Contabilidad > Informes > Informes de Venezuela", donde la interfaz les permite seleccionar periodos fiscales (quincenales o mensuales) para generar el "Libro de Ventas" y "Libro de Compras".
- **Gestión de Retenciones:** Al momento de validar una factura de compra (si el proveedor es sujeto a retención), el sistema activa reglas automáticas que calculan el 75% o 100% del IVA y generan un "Comprobante de Retención". El usuario puede imprimir este comprobante en el formato exigido por la ley para entregárselo al proveedor.
- **Exportación TXT (Portal SENIAT):** La experiencia se simplifica al permitir exportar, con un solo clic, el archivo plano (.TXT) de retenciones de IVA, el cual ya viene con el formato posicional exacto para ser subido al portal web del SENIAT sin intervención manual, reduciendo a cero el margen de error humano por transcripción.

### 4. Impacto Contable y Libros Fiscales
- **Diarios Locales:** Gestiona de forma centralizada la creación e inyección de asientos en los Diarios Contables Locales (Retenciones de IVA, Retenciones de ISLR, Retenciones Municipales).
- **Desglose de Impuestos:** Alimenta la contabilidad separando automáticamente las bases imponibles gravadas (ej. 16%), las bases exentas y las retenciones practicadas, registrándolas en cuentas contables puente (Cuentas de Impuestos por Pagar / Crédito Fiscal).
- **Consolidación de Libros:** Agrupa todas las operaciones en reportes PDF/Excel con numeración correlativa estricta, mostrando para cada factura: RIF, Razón Social, Número de Factura, Número de Control, Monto Total, Base, IVA y Retención.

### 5. Restricciones y Seguridad (Antifraude)
- **Bloqueo de Secuencias:** Trabaja de la mano con las secuencias contables para impedir la duplicidad de números de comprobantes de retención.
- **Inmutabilidad:** Impide que comprobantes de retención ya emitidos y entregados puedan ser modificados o eliminados a nivel de base de datos sin un proceso formal de anulación o nota de crédito, alineado con las restricciones de la Providencia 0071.

### 6. Configuración Inicial Requerida
- Requiere parametrizar los diarios de retención y asegurar que las secuencias numéricas (Ej. `20260700000001` para el formato Año+Mes+Número) sigan el estándar formal dictado por el SENIAT.
- Es necesario tener correctamente configurados los porcentajes en los tipos de contribuyentes (`l10n_ve_tax_payer`) para que los cálculos automáticos del módulo de contabilidad sean exactos.

---

## 7. Venezuela - Plan de Cuentas Base (`l10n_ve_serviplus`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Serviplus
- **ID Técnico:** `l10n_ve_serviplus`
- **Autor:** Odoo S.A. / Serviplus C.A
- **Dependencias Directas:** `account`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Aunque la legislación venezolana no impone un plan de cuentas único u obligatorio para las empresas privadas (a diferencia de otros países), sí existen normativas contables (Ven-NIF) y exigencias de los auditores del SENIAT respecto a la separación estricta de las cuentas de impuestos (IVA, Retenciones, IGTF). Este módulo despliega un árbol contable ("Chart of Accounts") adaptado a las mejores prácticas locales, garantizando que los impuestos y retenciones caigan en las cuentas correctas desde el día uno.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Durante la creación de la compañía en Odoo, el usuario selecciona el "Paquete de Localización Venezolana", y el módulo pre-carga automáticamente todo el catálogo de cuentas (Clases 1 a 7).
- Configura silenciosamente los impuestos básicos (IVA 16%, Exento, IVA Reducido) para que el analista pueda usarlos inmediatamente en las facturas sin necesidad de crearlos a mano.

### 4. Impacto Contable y Libros Fiscales
- **Impuestos Preconfigurados:** Instala los mapeos de impuestos (Tax Grids) necesarios para que el motor contable separe el débito fiscal y el crédito fiscal.
- **Cuentas Puente:** Crea las cuentas transitorias exigidas para operaciones de retenciones y pagos en tránsito, evitando que el usuario mezcle el flujo de caja con deudas tributarias.

### 5. Restricciones y Seguridad (Antifraude)
- Previene que los administradores cometan errores de principiantes configurando impuestos con naturalezas incorrectas (por ejemplo, asignar el IVA a una cuenta de ingresos en lugar de pasivos).

### 6. Configuración Inicial Requerida
- Solo se requiere instalar el módulo. En bases de datos multi-compañía, debe asegurarse que la nueva empresa herede este plan de cuentas al momento de su creación.

---

## 8. Venezuela - Facturación Fiscal (`l10n_ve_invoice`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Facturación
- **ID Técnico:** `l10n_ve_invoice`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `l10n_ve_base`, `l10n_ve_accountant`, `account_debit_note`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Este es el módulo responsable de adaptar la emisión de facturas y notas de crédito/débito a las exigencias de la **Providencia Administrativa 0071**. La norma exige que toda factura emitida por formato libre (o máquina fiscal) contenga obligatoriamente un "Número de Control", un "Número de Factura" correlativo, la identificación clara de la máquina/imprenta, y la separación estricta de bases exentas y gravadas.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Al crear una factura de cliente, el usuario observará campos nuevos y obligatorios como "Número de Control". 
- La vista de impresión (`report_invoice_free_form`) ha sido rediseñada para cumplir visualmente con todos los literales de la norma (mostrar RIF, desglose de IVA por alícuotas, leyenda fiscal, etc.).

### 4. Impacto Contable y Libros Fiscales
- **Correlatividad:** Conecta la factura con el módulo de secuencias (`od_journal_sequence`) para asegurar que no haya saltos.
- **Libro de Ventas:** Alimenta directamente las columnas del Libro de Ventas. Si la factura es de formato libre, el número de control se traslada a la declaración. Si es de máquina fiscal, traslada el serial de la máquina y el número de reporte Z.

### 5. Restricciones y Seguridad (Antifraude)
- **Fechas Estrictas:** Bloquea la validación de facturas con fechas anteriores al último documento emitido, previniendo el fraude por facturación extemporánea.
- **Duplicidad:** Rechaza la creación de facturas si el número de control ya ha sido usado en el mismo año fiscal.

### 6. Configuración Inicial Requerida
- Configurar las secuencias numéricas de Facturación (Número de Control y Número de Documento).
- Configurar el formato de papel (Forma Libre) con los márgenes adecuados para la impresión pre-impresa de la empresa.

---

## 9. Venezuela - Extensión de Pagos (`l10n_ve_payment_extension`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Extensión de Pagos
- **ID Técnico:** `l10n_ve_payment_extension`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `account`, `l10n_ve_accountant`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Las leyes de retenciones en Venezuela obligan a que el cliente no pague el 100% de la factura; debe retener una porción del IVA o ISLR y entregar un comprobante. Este módulo altera el comportamiento nativo de cobros y pagos en Odoo para permitir "pagos parciales complejos", donde una parte del pago ingresa al banco y otra parte (la retención) se registra como una deuda fiscal cruzada.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Al registrar el pago de una factura, el asistente (wizard) detecta automáticamente si existen retenciones aplicables pendientes.
- El usuario solo debe ingresar el monto neto recibido/pagado en el banco. El sistema se encarga de conciliar el remanente contra las cuentas de retenciones (generando el pasivo/activo fiscal automáticamente).

### 4. Impacto Contable y Libros Fiscales
- **Conciliación Automática:** Permite saldar la factura (marcarla como "Pagada") inyectando líneas de conciliación hacia los diarios de retenciones (Ej. "Banco: 100$, Retención IVA: 16$").
- Evita que las facturas queden en estado "Pago Parcial" indefinidamente debido al diferencial retenido.

### 5. Restricciones y Seguridad (Antifraude)
- Garantiza que la suma del pago bancario más el comprobante de retención concuerden matemáticamente con el monto total de la factura. Si hay descuadre, el sistema bloquea la transacción.

### 6. Configuración Inicial Requerida
- Configurar correctamente las cuentas puente de retenciones asociadas a los métodos de pago o diarios transitorios para que Odoo sepa dónde enviar el asiento contable del diferencial.

---

## 10. Venezuela - Impuesto a Grandes Transacciones Financieras (`l10n_ve_igtf`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - IGTF
- **ID Técnico:** `l10n_ve_igtf`
- **Autor:** Odoo Community / Serviplus
- **Dependencias Directas:** `account`, `l10n_ve_base`

### 2. Propósito Normativo (Cumplimiento SENIAT)
En respuesta a la reforma de la Ley del IGTF, todo pago o transacción realizada en divisas o criptoactivos (diferentes al Bolívar) dentro del territorio nacional, sin intermediación de la banca nacional, está sujeta a una alícuota adicional (actualmente 3%). Este módulo inyecta la lógica para detectar, calcular y contabilizar automáticamente este impuesto en las operaciones comerciales.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Cuando el cajero o analista registra un cobro en moneda extranjera (USD/EUR) en el asistente de pagos, aparece un selector/check para indicar si aplica el IGTF.
- El sistema suma dinámicamente un 3% (o el porcentaje vigente) al monto total a cobrar, informando al cliente final del recargo.

### 4. Impacto Contable y Libros Fiscales
- **Asientos Divididos:** Genera una línea adicional en el asiento de pago ("Gasto IGTF" o "Retención IGTF") separando el flujo de caja neto del impuesto percibido.
- Permite conciliar de forma correcta la caja (Cash) que recibió divisas físicas más el monto retenido que deberá ser declarado quincenalmente ante el SENIAT.

### 5. Restricciones y Seguridad (Antifraude)
- Restringe la manipulación manual de la línea del IGTF. El sistema recalcula matemáticamente en base al monto en divisas para evitar que un vendedor exonere arbitrariamente el impuesto a un cliente sin justificación técnica.

### 6. Configuración Inicial Requerida
- Crear y definir el impuesto tipo IGTF (3%) en el catálogo de impuestos y asignarlo en la configuración general del módulo o de la compañía.

---

## 11. Venezuela - Facturación Digital y Máquinas Fiscales (`l10n_ve_invoice_digital`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Facturación Digital
- **ID Técnico:** `l10n_ve_invoice_digital`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `l10n_ve_invoice`, `l10n_ve_iot_mf`, `l10n_ve_igtf`

### 2. Propósito Normativo (Cumplimiento SENIAT)
El SENIAT establece que las facturas emitidas mediante Máquinas Fiscales (impresoras fiscales homologadas) son documentos equivalentes y válidos. Este módulo permite la interacción nativa entre Odoo (en la nube o local) y las impresoras fiscales físicas (Bixolon, HKA, PNP, etc.), garantizando que la facturación digital coincida al 100% con lo impreso físicamente, incluyendo el desglose del IGTF.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- En la interfaz de facturación, al validar la factura, el usuario cuenta con un botón de "Impresión Fiscal".
- Odoo empaqueta la información (ítems, descuentos, impuestos, RIF) y la envía vía red al componente local (IoT Box / Spooler) que se encarga de ejecutar el comando físico en la impresora.
- Una vez la impresora emite el ticket, Odoo captura y guarda el Número de Factura Fiscal y el Serial de la Máquina.

### 4. Impacto Contable y Libros Fiscales
- Automatiza el relleno de las columnas "Factura", "Serial Impresora" y "Reporte Z" en el Libro de Ventas.
- Reemplaza el uso de números de control manuales por las lecturas directas del hardware fiscal (Memoria Fiscal).

### 5. Restricciones y Seguridad (Antifraude)
- Si la máquina fiscal se queda sin papel o rechaza la impresión, Odoo no marca el documento como fiscalizado, previniendo discrepancias entre el sistema contable y la memoria física de la impresora (que es la auditable por el SENIAT).

### 6. Configuración Inicial Requerida
- Configuración de red y puerto COM del Spooler o caja IoT.
- Registro del serial de la máquina fiscal en la configuración del diario o punto de emisión en Odoo para validar su homologación.

---

## 12. Venezuela - IoT Máquinas Fiscales (`l10n_ve_iot_mf`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - IoT MF
- **ID Técnico:** `l10n_ve_iot_mf`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `point_of_sale`, `l10n_ve_base`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Para que Odoo (que funciona en la nube o en servidores centralizados) pueda imprimir tickets fiscales válidos según la normativa del SENIAT, necesita comunicarse con el hardware físico local (la Impresora Fiscal). Este módulo implementa el protocolo de red o puente (IoT Spooler) que traduce las facturas digitales en comandos seriales entendibles por las máquinas homologadas en Venezuela.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Es un módulo eminentemente técnico que opera "tras bastidores". El usuario no interactúa con una interfaz visual propia de este módulo.
- Cuando desde el POS o la Facturación se solicita una impresión, este módulo intercepta la petición y la enruta al hardware configurado en la IP local.

### 4. Impacto Contable y Libros Fiscales
- No genera asientos contables de forma directa. Su función es puramente transaccional (Middleware). Garantiza que las facturas contables tengan un reflejo físico idéntico.

### 5. Restricciones y Seguridad (Antifraude)
- Implementa bloqueos por "Time-out" (Tiempo de espera) o errores de hardware (papel atascado, memoria llena). Si la máquina fiscal reporta un error antes de imprimir, el módulo aborta la transacción en Odoo para evitar "facturas fantasmas" en el sistema que no tienen soporte físico.

### 6. Configuración Inicial Requerida
- Es imperativo configurar la dirección IP o el puerto local (`localhost:8069`) del servicio spooler, así como el mapeo de tasas y métodos de pago (Ej. Efectivo = 01, Tarjeta = 02) para que coincidan con la configuración interna de la impresora fiscal.

---

## 13. Venezuela - Punto de Venta (`l10n_ve_pos`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - POS
- **ID Técnico:** `l10n_ve_pos`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `point_of_sale`, `l10n_ve_base`, `l10n_ve_contact`

### 2. Propósito Normativo (Cumplimiento SENIAT)
El módulo estándar de Punto de Venta de Odoo permite vender sin pedir datos (ventas al portador) o cancelar ventas sin dejar rastro. La Providencia 0071 del SENIAT prohíbe estas prácticas. Este módulo adapta la pantalla de caja registradora (POS) para hacer obligatorios los datos fiscales del cliente final (RIF/Cédula, Nombre) y auditar cada transacción.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- El cajero, al momento de cobrar, se verá forzado por la interfaz a solicitar y registrar el RIF o Cédula del cliente (con validación de formato en tiempo real).
- Si el cliente no desea dar datos, se implementa el cliente genérico o "Consumidor Final" de forma explícita, pero con los límites monetarios que imponga la ley.

### 4. Impacto Contable y Libros Fiscales
- Garantiza que los cierres de caja (Sesiones de POS) envíen a la contabilidad los asientos agrupados correctamente identificados con la Cédula/RIF, lo cual es crítico para la generación correcta del Libro de Ventas mensual.

### 5. Restricciones y Seguridad (Antifraude)
- Bloquea la posibilidad de que un cajero borre líneas de pedido o cancele un ticket después de haber sido totalizado sin autorización de un supervisor (requiriendo clave de gerente). Esto evita el robo "hormiga" y el descuadre de inventario.

### 6. Configuración Inicial Requerida
- Definir el cliente por defecto ("Consumidor Final") y establecer si se pedirá RIF de forma estricta en todas las transacciones o si se permitirá el paso expedito para ventas menores.

---

## 14. Venezuela - Punto de Venta IGTF (`l10n_ve_pos_igtf`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - POS IGTF
- **ID Técnico:** `l10n_ve_pos_igtf`
- **Autor:** Odoo Community / Serviplus
- **Dependencias Directas:** `l10n_ve_pos`, `l10n_ve_igtf`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Derivado de la Ley del IGTF, los cobros en divisas en caja registradora deben estar pechados con un 3% adicional. Este módulo lleva la lógica contable del IGTF directamente a la pantalla táctil de cobro del Punto de Venta, permitiendo cobrar y reflejar el impuesto instantáneamente frente al cliente.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- En la pantalla de pago del POS, si el cajero selecciona el método de pago "Divisas" (USD/EUR) o "Zelle", el sistema recalcula el total de la orden en vivo, añadiendo el renglón de IGTF (3%).
- El ticket físico y digital mostrarán un subtotal, el IVA, el IGTF y el Total a Pagar definitivo.

### 4. Impacto Contable y Libros Fiscales
- Cuando se cierra la sesión de POS, el módulo separa contablemente los ingresos por ventas (Base + IVA) de los montos recaudados por IGTF, inyectándolos en su propia cuenta de Pasivo (Impuestos por Pagar).

### 5. Restricciones y Seguridad (Antifraude)
- El cajero no puede manipular el monto del IGTF manualmente. El cálculo es estrictamente matemático en función de la cantidad de divisas recibidas, previniendo alteraciones ilegales en mostrador.

### 6. Configuración Inicial Requerida
- Asignar el impuesto IGTF a los "Métodos de Pago" del Punto de Venta que correspondan a divisas extranjeras.

---

## 15. Venezuela - Punto de Venta Máquina Fiscal (`l10n_ve_pos_mf`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - POS Máquina Fiscal
- **ID Técnico:** `l10n_ve_pos_mf`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `l10n_ve_pos`, `l10n_ve_iot_mf`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Complementa la adaptación del Punto de Venta conectándolo directamente con el hardware fiscal (`l10n_ve_iot_mf`). Asegura que un ticket de Odoo POS no se considere válido ni cierre contablemente hasta que la Impresora Fiscal emita físicamente la "Factura Fiscal" o ticket legalizado.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Al hacer clic en "Validar" en el POS, aparece un modal (pop-up) de "Imprimiendo en Máquina Fiscal...". 
- Si la impresión es exitosa, la pantalla avanza a la confirmación estándar. Si hay falla (ej. impresora apagada), el POS muestra un error y detiene el proceso de venta.
- Se habilitan botones adicionales en la interfaz de caja para ejecutar reportes exigidos por el SENIAT, como la impresión del "Reporte X" (corte de caja parcial) y el "Reporte Z" (cierre fiscal diario).

### 4. Impacto Contable y Libros Fiscales
- Cada orden de POS guardará en su base de datos el "Número de Factura Fiscal" que emitió la impresora local, para que al consolidar los asientos, estos números viajen íntegros al Libro de Ventas y cuadren exactamente con la lectura de la Memoria Fiscal.

### 5. Restricciones y Seguridad (Antifraude)
- El sistema deshabilita la emisión de tickets si detecta pérdida de comunicación con la impresora, garantizando que el 100% de los ingresos de caja queden fiscalizados (evitando ventas "en negro").

### 6. Configuración Inicial Requerida
- En la configuración del POS (Punto de Venta), se debe tildar la opción "Usar Impresora Fiscal" y vincular la dirección IP de la misma.

---

## 16. Venezuela - Compras (`l10n_ve_purchase`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Compras
- **ID Técnico:** `l10n_ve_purchase`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `purchase`, `l10n_ve_base`, `l10n_ve_accountant`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Adaptar el flujo de compras de Odoo para la recepción formal de facturas de proveedores. La providencia exige que al contabilizar una compra, se debe registrar exactamente el número de factura, el número de control preimpreso del proveedor, y calcular las retenciones (IVA e ISLR) que se le aplicarán antes de emitirle el pago.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Al convertir un Pedido de Compra (PO) en Factura (Bill), el usuario administrativo es obligado por el sistema a introducir el "Número de Factura" y el "Número de Control" impreso en el papel físico entregado por el proveedor.
- El sistema asiste al usuario calculando automáticamente la retención correspondiente basada en la ficha del proveedor (si es Contribuyente Especial o no).

### 4. Impacto Contable y Libros Fiscales
- Alimenta directamente la columna de Compras Internas Gravadas y Exentas en el Libro de Compras.
- Inicia el flujo de retención (`l10n_ve_payment_extension`) creando las obligaciones de pago desglosadas (monto a pagarle al proveedor vs monto a retener y declarar al SENIAT).

### 5. Restricciones y Seguridad (Antifraude)
- Valida que el número de control del proveedor cumpla con el formato exigido por el SENIAT (Ej. `00-00000000`).
- Bloquea el registro de facturas duplicadas (mismo número de factura de un mismo proveedor) para evitar que se asienten y deduzcan impuestos dos veces (Crédito Fiscal artificial).

### 6. Configuración Inicial Requerida
- Es indispensable tener el padrón de proveedores bien clasificado en `l10n_ve_contact` para que las retenciones se sugieran automáticamente y sin errores manuales al momento de registrar la compra.

---

## 17. Venezuela - Inventario y Almacén (`l10n_ve_stock`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Inventario
- **ID Técnico:** `l10n_ve_stock`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `stock`, `product`, `l10n_ve_rate`, `stock_delivery`

### 2. Propósito Normativo (Cumplimiento SENIAT)
El SENIAT y la Ley del IVA estipulan que el traslado de bienes corporales dentro del territorio nacional debe estar amparado por una "Guía de Despacho" (Albarán o Nota de Entrega) que cuente con requisitos formales similares a una factura, incluyendo la numeración de control. Este módulo adapta los movimientos de inventario de Odoo para emitir guías legales.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Cuando el jefe de almacén valida una salida de mercancía (Delivery Order), el sistema exige o asigna un número de control de guía de despacho.
- Se imprime un formato especializado de Nota de Entrega que incluye los datos fiscales del transportista, placa del vehículo, y datos del cliente receptor.

### 4. Impacto Contable y Libros Fiscales
- Garantiza que la salida de almacén tenga trazabilidad fiscal. Aunque no mueve cuentas de impuestos directamente, sirve como soporte auditable en caso de fiscalizaciones en carretera o cruces de inventario con facturación.

### 5. Restricciones y Seguridad (Antifraude)
- Impide que una misma guía de despacho se utilice para amparar múltiples traslados en fechas distintas (garantiza la correlatividad).
- Oculta o restringe botones de "Des-validar" movimientos de stock para evitar manipulaciones de inventario a posteriori sin el debido proceso (Devolución).

### 6. Configuración Inicial Requerida
- Configurar las secuencias de las Guías de Despacho en cada almacén o sucursal.

---

## 18. Venezuela - Inventario/Contabilidad Bimonetaria (`l10n_ve_stock_account`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Inventario/Contabilidad
- **ID Técnico:** `l10n_ve_stock_account`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `l10n_ve_stock`, `l10n_ve_accountant`, `l10n_ve_invoice`, `l10n_ve_sale`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Las normas internacionales de información financiera (VEN-NIF) adoptadas en Venezuela exigen que la valoración del inventario sea demostrable y calculable tanto en la moneda funcional (VES) como en la moneda de presentación o referencia (USD). Este módulo extiende el motor de valoración automática de inventario (Perpetual Inventory) para soportar la economía dual.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- El analista contable no interviene directamente en cada movimiento. El módulo trabaja en el "back-end".
- En la ficha del producto y en los reportes de valoración, el usuario puede ver simultáneamente cuánto cuesta su inventario en Bolívares y en Dólares, usando la tasa histórica de la fecha en que la mercancía entró al almacén.

### 4. Impacto Contable y Libros Fiscales
- Afecta los asientos automáticos de Costo de Ventas (COGS) y Cuentas de Variación de Inventario, registrándolos con las bases bimonetarias precisas. Esto es crucial para la declaración anual del Impuesto Sobre la Renta (ISLR), donde el costo de ventas debe estar justificado en Bolívares históricos.

### 5. Restricciones y Seguridad (Antifraude)
- Previene "saltos" o revaluaciones de inventario no documentadas. Al usar el costo promedio o FIFO anclado a la tasa de la fecha de recepción, evita que manipulaciones de la tasa de cambio distorsionen artificialmente el costo de ventas para bajar la utilidad (y por ende pagar menos ISLR).

### 6. Configuración Inicial Requerida
- Odoo debe estar configurado en Valoración de Inventario "Automatizada" (Automated) y los métodos de costo (Promedio, FIFO) asignados correctamente a las categorías de producto.

---

## 19. Venezuela - Enlace de Compras e Inventario (`l10n_ve_stock_purchase`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Compras / Inventario
- **ID Técnico:** `l10n_ve_stock_purchase`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `l10n_ve_stock`, `l10n_ve_purchase`, `purchase_stock`

### 2. Propósito Normativo (Cumplimiento SENIAT)
En una auditoría fiscal, el SENIAT puede solicitar el cruce exacto entre la Factura de Compra del proveedor y la entrada física al almacén (Guía de recepción). Este módulo establece el puente de información que une el documento logístico con el documento fiscal-contable.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Al momento de recibir la mercancía en el almacén, el almacenista puede capturar el "Número de Guía" del proveedor.
- Al generar la Factura de Compra a partir de esa recepción, los datos fiscales (Número de Control, Número de Factura) fluyen inteligentemente y conectan la factura con el movimiento de almacén correspondiente.

### 4. Impacto Contable y Libros Fiscales
- Evita inconsistencias entre el Libro de Compras y la conciliación de la cuenta de "Inventario Recibido no Facturado". Permite que los auditores rastreen qué mercancía específica ampara cada línea del Libro de Compras.

### 5. Restricciones y Seguridad (Antifraude)
- Garantiza que no se puedan crear facturas de proveedores por cantidades mayores a las que físicamente ingresaron al almacén por medio de la guía de despacho.

### 6. Configuración Inicial Requerida
- Ninguna configuración adicional. Funciona de manera inherente a la instalación.

---

## 20. Venezuela - Reportes de Inventario Fiscal (`l10n_ve_stock_reports`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Reportes de Inventario
- **ID Técnico:** `l10n_ve_stock_reports`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `l10n_ve_stock`, `stock_account`

### 2. Propósito Normativo (Cumplimiento SENIAT)
El Reglamento de la Ley del Impuesto Sobre la Renta (ISLR) establece la obligatoriedad de llevar un **Libro de Inventarios** detallado. Este debe mostrar el inventario inicial, las entradas (compras), las salidas (ventas/consumos) y el inventario final valorado, sirviendo como soporte obligatorio para la declaración anual de rentas. Este módulo implementa dicho reporte legal en Odoo.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Desde el menú de Inventario o Contabilidad, el usuario accede a "Reportes > Libro de Inventarios".
- Filtra por rango de fechas (generalmente el ejercicio fiscal) y Odoo genera un documento (Excel/PDF) tabulado con los costos unitarios y totales, existencias iniciales y finales por cada producto.

### 4. Impacto Contable y Libros Fiscales
- Es puramente informativo e ilustrativo, no modifica asientos. Extrae la información consolidada de los movimientos de almacén valorizados en Bolívares (o USD de referencia) listos para presentar ante el fiscal o incluir en la contabilidad general de la empresa.

### 5. Restricciones y Seguridad (Antifraude)
- Centraliza la información del libro, eliminando la necesidad de que el personal exporte datos a Excel y manipule los costos para cuadrar el ISLR (práctica penalizada por ley). La información que arroja Odoo es exacta y verificable asiento por asiento.

### 6. Configuración Inicial Requerida
- Las categorías de productos deben tener cuentas contables de valoración bien definidas para que el reporte consolide la información en las áreas correctas del balance.

---

## 21. Venezuela - Ventas (`l10n_ve_sale`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Ventas
- **ID Técnico:** `l10n_ve_sale`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `sale`, `l10n_ve_base`, `l10n_ve_rate`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Aunque las Cotizaciones o Presupuestos no son documentos fiscales formales, las normativas de protección al consumidor (SUNDDE) y las regulaciones cambiarias establecen que las ofertas emitidas en divisas extranjeras deben incluir su equivalente en moneda nacional informando explícitamente la tasa de cambio BCV utilizada como referencia.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- El vendedor genera el Presupuesto (Quotation) en Dólares. El formato impreso o enviado por correo al cliente mostrará de forma transparente el monto a pagar en dólares y el monto equivalente en Bolívares con una nota legal que dicta: "Calculado a la Tasa BCV: X.XX VES/USD".
- Facilita la transición de Presupuesto a Factura Fiscal (`l10n_ve_invoice`) empujando los datos correctos del cliente.

### 4. Impacto Contable y Libros Fiscales
- Las ventas/presupuestos no generan asientos contables, pero este módulo es el inicio del "Pipeline" de ingresos. Asegura que lo que se negoció comercialmente se facture posteriormente bajo los mismos parámetros fiscales sin alterar las bases de datos.

### 5. Restricciones y Seguridad (Antifraude)
- Previene la emisión de presupuestos ambiguos que puedan resultar en multas por sobreprecio cambiario. El cliente tiene certeza de la base legal del cobro al recibir el formato impreso modificado.

### 6. Configuración Inicial Requerida
- Mantener activo y configurado el módulo de Tasa BCV (`l10n_ve_currency_rate_live`).

---

## 22. Venezuela - Ubicación Geográfica (`l10n_ve_location`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Localización Geográfica
- **ID Técnico:** `l10n_ve_location`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `base`, `contacts`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Para la correcta declaración de retenciones municipales y la precisión del domicilio fiscal, no basta con tener "Estado" y "Ciudad". La normativa exige el desglose en Estado, Municipio y Parroquia. Este módulo inyecta la base de datos geográfica oficial de Venezuela en el sistema.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Al crear o editar un contacto, los campos de dirección ahora son dinámicos. Al seleccionar "Distrito Capital", el sistema filtrará los municipios (ej. Libertador) y luego las parroquias (ej. Altagracia).

### 4. Impacto Contable y Libros Fiscales
- Garantiza que en el membrete de los reportes fiscales, la dirección se imprima con el orden y detalle exigido, previniendo sanciones por "domicilio fiscal incompleto".

### 5. Restricciones y Seguridad (Antifraude)
- Estandariza la entrada de datos. Al ser listas desplegables y no campos de texto libre, evita que un usuario escriba "Ccs", "Caracas", "Krk", unificando la base de datos.

### 6. Configuración Inicial Requerida
- Ninguna. Al instalarse, pre-carga automáticamente la data oficial de todos los estados, municipios y parroquias del país.

---

## 23. Venezuela - Registro de Auditoría (`l10n_ve_auditlog`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Auditoría
- **ID Técnico:** `l10n_ve_auditlog`
- **Autor:** Odoo Community / Serviplus
- **Dependencias Directas:** `base`

### 2. Propósito Normativo (Cumplimiento SENIAT)
En procesos de fiscalización profunda, los peritos del SENIAT pueden solicitar la demostración de que la base de datos no ha sido alterada maliciosamente (borrado de facturas, cambio de montos). Este módulo provee un registro inmutable (Log) de quién, cuándo y cómo se modificó cualquier registro crítico del sistema (Contactos, Diarios, Impuestos, Asientos Contables).

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Es un módulo de back-end. Los usuarios normales no interactúan con él.
- El Oficial de Cumplimiento o Administrador puede acceder al menú de "Reglas de Auditoría" y revisar un historial detallado ("Valor anterior: 100 USD -> Valor nuevo: 50 USD").

### 4. Impacto Contable y Libros Fiscales
- No genera asientos, pero sirve como garante de la integridad del Libro de Ventas, Libro de Compras y Libro Mayor.

### 5. Restricciones y Seguridad (Antifraude)
- Previene el repudio de acciones. Si un analista modifica indebidamente la tasa de cambio de una factura antigua para alterar saldos, el evento queda registrado permanentemente, desincentivando el fraude interno.

### 6. Configuración Inicial Requerida
- Configurar las "Reglas de Auditoría" para monitorear específicamente los modelos críticos: `account.move` (Asientos/Facturas), `res.partner` (Contactos) y `res.currency.rate` (Tasas de Cambio).

---

## 24. Venezuela - Cierre de Ejercicio Contable (`l10n_ve_account_fiscalyear_closing` / `account_fiscal_year_closing`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Cierre de Ejercicio
- **ID Técnico:** `l10n_ve_account_fiscalyear_closing`
- **Autor:** Odoo Community / Serviplus
- **Dependencias Directas:** `account`

### 2. Propósito Normativo (Cumplimiento SENIAT)
A diferencia de otras legislaciones, la contabilidad en Venezuela requiere un asiento de cierre de ejercicio muy específico donde las cuentas de Ingresos y Egresos (Clases 4, 5, 6, 7) deben quedar en saldo cero (0,00) el 31 de diciembre (o fecha de cierre), traspasando el remanente a la cuenta de "Resultados del Ejercicio" (Utilidad o Pérdida). Este módulo automatiza este proceso vital para presentar la Declaración Definitiva de Rentas.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- A final de año, el contador principal ejecuta el asistente de "Cierre Fiscal".
- Define las cuentas puentes y la fecha de cierre. Odoo lee todos los balances del año y genera automáticamente el "Asiento de Cierre", el cual suele tener cientos de líneas.

### 4. Impacto Contable y Libros Fiscales
- Afecta dramáticamente el Balance de Comprobación y el Libro Mayor, dejando el sistema contablemente impecable para arrancar el nuevo año (Ejercicio 1 de Enero) solo con las cuentas de Activo, Pasivo y Patrimonio.

### 5. Restricciones y Seguridad (Antifraude)
- Facilita el cuadre contable final exigido para el ISLR, garantizando que no queden remanentes de años anteriores arrastrándose en cuentas de resultados.

### 6. Configuración Inicial Requerida
- Establecer la cuenta contable de "Utilidades Retenidas / Resultado del Ejercicio" dentro del catálogo de cuentas patrimonial.

---

## 25. Venezuela - Seguridad y Roles SENIAT (`l10n_ve_seniat_security`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Roles de Seguridad
- **ID Técnico:** `l10n_ve_seniat_security`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `base`, `l10n_ve_accountant`

### 2. Propósito Normativo (Cumplimiento SENIAT)
La Providencia 0071 establece que el sistema informático debe garantizar perfiles de usuario que restrinjan la alteración, anulación o borrado de facturas y reportes fiscales a personal no autorizado. Este módulo inyecta grupos de permisos pre-configurados para cumplir con este mandato.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- El administrador al crear un usuario nuevo solo debe asignarle un rol (Ej. "Analista de Ventas SENIAT" o "Administrador SENIAT").
- La UX se simplifica ocultando botones críticos (como Cancelar Factura o Borrar Asiento) a los usuarios que no poseen el rol de Supervisor o Gerente.

### 4. Impacto Contable y Libros Fiscales
- Evita de forma proactiva que un usuario descuadre los libros fiscales al intentar modificar operaciones de meses ya declarados.

### 5. Restricciones y Seguridad (Antifraude)
- Es el pilar del antifraude. Bloquea a nivel de permisos (Reglas de Registro de Odoo) que un vendedor modifique la tasa de cambio de una factura o que elimine un pago registrado.

### 6. Configuración Inicial Requerida
- Asignar a todo el personal de la empresa a sus respectivos grupos dentro de Odoo.

---

## 26. Venezuela - Secuencias Contables (`od_journal_sequence`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Secuencias de Diarios
- **ID Técnico:** `od_journal_sequence`
- **Autor:** Odoo Community
- **Dependencias Directas:** `account`

### 2. Propósito Normativo (Cumplimiento SENIAT)
A partir de Odoo 14, la plataforma cambió su forma de manejar los números correlativos de las facturas (pasó de depender de un objeto Sequence a basarse en el último documento). Sin embargo, la ley venezolana exige un control rígido, estructurado y sin fisuras (Ej. 0000001, 0000002) que no dependa de la flexibilidad moderna de Odoo. Este módulo retorna la rigidez del objeto de secuencia (ir.sequence) a los diarios contables.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Los contadores recuperan en la configuración de los diarios el campo "Secuencia Dedicada".
- Permite configurar prefijos, sufijos y tamaño del correlativo (padding) directamente.

### 4. Impacto Contable y Libros Fiscales
- Garantiza al 100% que el "Número de Factura" de Odoo será un correlativo perfecto, sin saltos ni espacios, lo cual es el requisito #1 de cualquier fiscalización de facturación en formato libre.

### 5. Restricciones y Seguridad (Antifraude)
- Restablece el candado numérico. Si hay un error, el sistema genera la secuencia estricta en lugar de permitirle al usuario escribir un número de factura a mano y romper la cadena.

### 6. Configuración Inicial Requerida
- Configurar las secuencias (ir.sequence) en Ajustes Técnicos para cada diario contable (Facturas, Comprobantes de Retención, etc.) con sus prefijos y longitud.

---

## 27. Venezuela - Bloqueo de Días Fiscales (`l10n_ve_fiscal_lock_days`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Bloqueo Fiscal
- **ID Técnico:** `l10n_ve_fiscal_lock_days`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `account`

### 2. Propósito Normativo (Cumplimiento SENIAT)
La normativa del SENIAT prohíbe facturar con fecha anterior a documentos ya emitidos. Este módulo refuerza los "días de bloqueo" nativos de Odoo, permitiendo bloquear la contabilidad dinámicamente con mayor granularidad (por días, no solo por meses/años), impidiendo la inserción de documentos extemporáneos.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Si un usuario intenta registrar un pago o crear una factura con fecha de ayer, y hoy ya se emitieron facturas, el sistema levantará una alerta de "Fecha Bloqueada" y cancelará la acción.

### 4. Impacto Contable y Libros Fiscales
- Garantiza la perfecta correlatividad cronológica del Libro de Ventas y de Compras.

### 5. Restricciones y Seguridad (Antifraude)
- Previene que los contadores manipulen los períodos fiscales ya cerrados y declarados para introducir retenciones atrasadas, lo cual es causal de multas (declaraciones sustitutivas injustificadas).

### 6. Configuración Inicial Requerida
- Configurar la frecuencia del bloqueo (diario, semanal) en los ajustes de contabilidad.

---

## 28. Venezuela - Referencias Bancarias (`l10n_ve_ref_bank`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Referencia Bancaria
- **ID Técnico:** `l10n_ve_ref_bank`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `account`, `l10n_ve_payment_extension`

### 2. Propósito Normativo (Cumplimiento SENIAT)
En las conciliaciones bancarias y en soporte a la Ley contra Ilícitos Cambiarios y Lavado de Dinero (SUDEBAN/SENIAT), todo movimiento de pago, especialmente las transferencias en bolívares y Zelle, deben estar atados unívocamente a un número de referencia bancaria o confirmación.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Al momento de procesar un pago (Cobro a Cliente o Pago a Proveedor), el asistente obliga al usuario a introducir el número de referencia (ej. últimos 4 a 6 dígitos de la transferencia o pago móvil).

### 4. Impacto Contable y Libros Fiscales
- El número de referencia viaja hasta el asiento contable (Account Move) permitiendo una conciliación bancaria mucho más veloz y auditable.

### 5. Restricciones y Seguridad (Antifraude)
- Evita la duplicidad de pagos. El módulo puede restringir el registro de un pago si la referencia bancaria ya ha sido utilizada en el mismo banco en un período reciente.

### 6. Configuración Inicial Requerida
- Marcar como "Obligatorio" el campo de referencia bancaria en la configuración de los diarios de liquidez (Bancos).

---

## 29. Venezuela - Lista de Precios Bimonetaria (`l10n_ve_price_list`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Listas de Precios
- **ID Técnico:** `l10n_ve_price_list`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `product`, `sale`, `l10n_ve_rate`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Permite tener listas de precios ancladas a moneda extranjera (USD) que se conviertan al vuelo a Bolívares (VES) usando la tasa oficial del BCV al momento de vender, cumpliendo con la Ley Orgánica de Precios Justos al no usar tasas referenciales o especulativas ("paralelas").

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- El analista de precios mantiene su tarifario en USD (ej. Producto A = 10$).
- El facturador o el punto de venta siempre ve el precio en Bolívares usando la regla de conversión dinámica. Al cambiar el día (y la tasa BCV), los precios en Bolívares de toda la tienda se actualizan instantáneamente sin intervención humana.

### 4. Impacto Contable y Libros Fiscales
- Asegura que el Ingreso Bruto facturado tenga el equivalente legal correcto frente a la tasa del BCV del día, protegiendo el margen de ganancia de la devaluación sin incurrir en ilícitos.

### 5. Restricciones y Seguridad (Antifraude)
- Previene errores en mostrador donde un vendedor cobra con una tasa desactualizada, generando pérdidas cambiarias o conflictos con el cliente.

### 6. Configuración Inicial Requerida
- Configurar las reglas de lista de precios en Odoo ("Basado en Tarifa Pública") aplicando el conversor de monedas nativo atado al módulo de tasas (`l10n_ve_rate`).

---

## 30. Venezuela - Filtros de Contactos Fiscales (`l10n_ve_filter_partner`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Filtro de Contactos
- **ID Técnico:** `l10n_ve_filter_partner`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `contacts`, `l10n_ve_contact`, `l10n_ve_tax_payer`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Las exigencias fiscales en Venezuela son muy variadas dependiendo de si un proveedor es "Contribuyente Especial", "Ordinario" o "Formal". Este módulo facilita a los analistas de cuentas por pagar y a los auditores el poder segmentar y encontrar rápidamente a los sujetos pasivos de acuerdo a su figura fiscal.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Agrega botones y menús desplegables en la vista Kanban y Lista de Contactos (Directorio), permitiendo filtrar con un solo clic a "Todos los Contribuyentes Especiales" o "Contactos con RIF Inválido".

### 4. Impacto Contable y Libros Fiscales
- Mejora la eficacia al revisar a quién se le debe retener y a quién no, pero no impacta los libros de forma directa.

### 5. Restricciones y Seguridad (Antifraude)
- Ayuda en la auditoría preventiva. El contador puede filtrar a fin de mes qué contactos tienen datos fiscales incompletos y pausar sus pagos hasta que actualicen su RIF.

### 6. Configuración Inicial Requerida
- Ninguna. Los filtros se instalan y aparecen automáticamente en las vistas de búsqueda.

---

## 31. Venezuela - Donaciones (`l10n_ve_donation`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Donaciones
- **ID Técnico:** `l10n_ve_donation`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `account`

### 2. Propósito Normativo (Cumplimiento SENIAT)
La Ley del Impuesto Sobre la Renta (ISLR) permite a las empresas deducir un porcentaje de sus utilidades (hasta 10% según el caso) si han sido donadas a instituciones benéficas, educativas o deportivas registradas. Este módulo facilita el registro de estos egresos especiales de forma diferenciada a un gasto común.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Permite registrar el desembolso a la institución beneficiaria emitiendo un comprobante interno específico de "Donación" que soporta legalmente la salida del dinero, relacionándolo con el RIF de la institución sin necesidad de exigirles una "Factura Comercial".

### 4. Impacto Contable y Libros Fiscales
- Contabiliza estos egresos en una cuenta de gastos no operativos específica (Donaciones), la cual tiene un tratamiento separado al momento de calcular el conciliado de rentas en la declaración final de ISLR.

### 5. Restricciones y Seguridad (Antifraude)
- Evita que desembolsos no autorizados se disfracen como "gastos" regulares, los cuales podrían ser rechazados (reparos) por el fiscal del SENIAT si no cumplen con los soportes lícitos.

### 6. Configuración Inicial Requerida
- Configurar la cuenta contable de "Donaciones y Liberalidades" dentro de los parámetros de gastos de la compañía.

---

## 32. Venezuela - Fidelidad y Descuentos en Facturación (`l10n_ve_invoice_loyalty`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Programas de Fidelidad
- **ID Técnico:** `l10n_ve_invoice_loyalty`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `l10n_ve_invoice`, `loyalty`

### 2. Propósito Normativo (Cumplimiento SENIAT)
La Providencia 0071 dictamina que cualquier descuento, rebaja o bonificación otorgada a un cliente debe estar explícitamente detallada en el cuerpo de la factura, mostrando el impacto directo en la base imponible antes del cálculo del IVA. Este módulo adapta el motor de "Programas de Lealtad y Cupones" nativo de Odoo para que cumpla con esta regla fiscal.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Cuando el cajero o vendedor aplica un "Cupón de 10% de descuento" o canjea "Puntos de Fidelidad", la línea generada en la factura no es un simple texto informativo. Se desglosa en una línea contable negativa.

### 4. Impacto Contable y Libros Fiscales
- Garantiza que los descuentos rebajen legalmente la Base Imponible Gravada que viaja al Libro de Ventas, evitando que la empresa pague un IVA sobre un monto que realmente no cobró.

### 5. Restricciones y Seguridad (Antifraude)
- Previene que los vendedores apliquen descuentos ocultos modificando el precio unitario del producto, obligándolos a usar los códigos de lealtad auditables que se reflejarán correctamente en el ticket fiscal.

### 6. Configuración Inicial Requerida
- Configurar los programas de fidelidad o promociones dentro del módulo "Ventas" o "Punto de Venta" y asegurar que su cuenta contable de "Gasto por Descuentos" esté bien definida.

---

## 33. Venezuela - Monto Sugerido de Cobro (`l10n_ve_suggested_amount`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Monto Sugerido
- **ID Técnico:** `l10n_ve_suggested_amount`
- **Autor:** tecnologiaserviplus
- **Dependencias Directas:** `account`, `l10n_ve_rate`

### 2. Propósito Normativo (Cumplimiento SENIAT)
En un entorno con una moneda referencial que fluctúa diariamente (USD), es común que una factura emitida hoy en Bolívares y pagada a crédito la próxima semana sufra un "diferencial cambiario". Este módulo ayuda a calcular de forma transparente cuánto debería pagar el cliente hoy en Bolívares para saldar una deuda anclada a Dólares, protegiendo el patrimonio de la empresa ante la inflación.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- En la vista de la factura adeudada y en el portal del cliente, se añade un campo informativo llamado "Monto Sugerido al Día de Hoy".
- Este monto se recalcula diariamente multiplicando el saldo pendiente en Dólares por la tasa BCV actualizada de la fecha de consulta.

### 4. Impacto Contable y Libros Fiscales
- Es informativo preventivo. No genera el diferencial cambiario por sí solo, pero asiste al departamento de cobranzas para emitir los cobros exactos que luego derivarán en Notas de Débito o Crédito por diferencial cambiario legalmente soportadas.

### 5. Restricciones y Seguridad (Antifraude)
- Estandariza el cálculo de cobranza a crédito. Evita que un analista calcule mal el monto a cobrar por usar calculadoras manuales o tasas incorrectas (no BCV).

### 6. Configuración Inicial Requerida
- Ninguna. Es inherente a la instalación del módulo de Tasas BCV.

---

## 34. Venezuela - Adaptación para Odoo Studio (`l10n_ve_studio`)

### 1. Ficha Técnica y Dependencias
- **Nombre:** Venezuela - Studio
- **ID Técnico:** `l10n_ve_studio`
- **Autor:** Odoo S.A / Serviplus
- **Dependencias Directas:** `web_studio` (opcional), `l10n_ve_base`

### 2. Propósito Normativo (Cumplimiento SENIAT)
Odoo Studio es una herramienta que permite a los usuarios crear campos personalizados y modificar vistas de forma visual. Sin embargo, en el contexto tributario venezolano, permitir modificaciones libres en las vistas de Facturación o Contactos puede romper reglas lógicas (ej. borrar el campo RIF por accidente o mover de sitio el Número de Control). Este módulo inyecta capas de protección y etiquetas para que Studio coexista de manera segura con la localización.

### 3. Flujo Operativo y Experiencia de Usuario (UX)
- Cuando el administrador ingresa al modo "Odoo Studio" sobre una factura, notará que los campos críticos (como Tasa de Cambio, Retenciones, RIF) están marcados como bloqueados o restringidos para su eliminación visual.

### 4. Impacto Contable y Libros Fiscales
- Indirecto. Protege la recolección de los datos obligatorios que requiere el Libro de Compras y Ventas.

### 5. Restricciones y Seguridad (Antifraude)
- Previene "daños accidentales" causados por personal de TI inexperto que, al usar Odoo Studio para personalizar la interfaz, pueda inhabilitar inadvertidamente los campos que garantizan el cumplimiento de la Providencia 0071.

### 6. Configuración Inicial Requerida
- Es totalmente automático ("Plug and Play"). Solo se activa si la empresa cuenta con la licencia Enterprise y usa Odoo Studio.

---

*Nota Final: Todos los módulos base de la Odoo Community como `account_fiscal_year_closing` u `od_journal_sequence` que han sido empaquetados dentro de la carpeta custom_addons sirven como dependencias técnicas universales y su funcionalidad se ha documentado bajo los IDs principales de Venezuela.*
