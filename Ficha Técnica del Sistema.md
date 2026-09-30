# Ficha Técnica del Sistema Informático de Facturación y Contabilidad
**(Documento Técnico para Homologación y Cumplimiento Normativo - Providencia Administrativa SENIAT N° 0071 / 0141)**

El presente documento detalla las especificaciones técnicas, arquitectónicas, de infraestructura y de seguridad del sistema informático de facturación y contabilidad implementado. Se certifica formalmente la fiabilidad, trazabilidad y estricto apego a la normativa fiscal vigente en la República Bolivariana de Venezuela para el registro de operaciones comerciales y tributarias.

---

### 1. Especificaciones del Aplicativo y Plataforma
- **Nombre del Aplicativo:** Odoo Enterprise (con Localización Venezolana Serviplus).
- **Versión del Core:** 19.0.
- **Arquitectura del Sistema:** Sistema de capas múltiples (*N-Tier Architecture*) bajo un diseño modular. El patrón de diseño utilizado es MVC (*Model-View-Controller*), extendido a arquitecturas web modernas como MVP (*Model-View-Presenter*).
- **Descripción Estructural:** Sistema Planificador de Recursos Empresariales (ERP) integral. Su naturaleza modular garantiza el aislamiento de procesos: el módulo de facturación interactúa con el módulo contable mediante eventos transaccionales, impidiendo la manipulación aislada de los libros mayores. Contiene adaptaciones normativas ("Localización") para la emisión de comprobantes fiscales, generación de libros de compra y venta en formatos legales, cálculo automático de retenciones (IVA e ISLR) y soporte para bimonetarismo (gestión en VES y divisas referenciales) en estricto cumplimiento legal.
- **Entorno de Ejecución (Cliente):** Aplicativo cien por ciento web (*Web-based*), modelo de cliente ligero (*Thin-client*). Es agnóstico al sistema operativo del usuario, accesible mediante navegadores web modernos bajo protocolos de transferencia de hipertexto seguros (HTTPS).

### 2. Infraestructura y Alojamiento (Odoo.sh)
El sistema opera sobre una arquitectura en la nube de alta disponibilidad (PaaS - *Platform as a Service*) gestionada directamente por el fabricante del software (Odoo S.A.), garantizando el más alto estándar de seguridad perimetral y continuidad operativa.
- **Plataforma de Alojamiento:** Odoo.sh (Servidores alojados en regiones estratégicas de infraestructuras *Tier III* en *Google Cloud Platform* / *Amazon Web Services*).
- **Aislamiento de Entornos:** La plataforma provee tres capas de despliegue estrictamente separadas: Producción (para datos y transacciones fiscales reales), *Staging* (entornos efímeros para pruebas de aceptación y actualización de bases de datos) y Desarrollo (para homologación de nuevo código). Esto previene la inyección accidental de fallas en el entorno productivo.
- **Integración y Despliegue Continuo (CI/CD):** El código fuente de la localización venezolana está custodiado en repositorios de control de versiones distribuidos (Git / GitHub). Cualquier actualización normativa del SENIAT se somete a flujos de integración continua (*Pipelines*), donde el código es evaluado por pruebas unitarias automatizadas antes de ser autorizado para su liberación a producción.
- **Disponibilidad y Tolerancia a Fallos:** La arquitectura cuenta con clústeres redundantes. Odoo.sh garantiza un *Uptime* de SLA 99.9%, con balanceo de carga automatizado mediante *NGINX* y auto-escalado de contenedores de procesamiento (*Workers HTTP/Cron*) para soportar altos volúmenes de facturación sin degradación de rendimiento.

### 3. Lenguajes de Programación y Tecnologías Subyacentes
- **Backend (Lógica Transaccional y Financiera):** Desarrollado enteramente en **Python 3.10+**. La lógica matemática, el cálculo de tributos y la generación de asientos contables ocurren de manera exclusiva en el servidor, imposibilitando la manipulación de fórmulas, impuestos o tasas de cambio desde el navegador del usuario (Frontend).
- **Capa de Abstracción de Datos (ORM):** El motor utiliza un **Object-Relational Mapping (ORM)** propietario. Las transacciones no se ejecutan usando sentencias SQL directas desde el código, sino a través de objetos parametrizados. Esto garantiza el saneamiento intrínseco de variables (*Input Sanitization*), anulando por completo la posibilidad de ataques de inyección SQL (SQLi).
- **Frontend (Interfaz de Usuario):** Interfaz asíncrona reactiva (*Single Page Application*) desarrollada en **JavaScript (ES6+)**, empleando el framework propietario **OWL (*Odoo Web Library*)**. La presentación visual se estandariza mediante vistas estructurales en XML y compiladores dinámicos de SCSS (CSS3).
- **Formatos de Intercambio de Datos:** La comunicación Cliente-Servidor es 100% asíncrona mediante JSON (JavaScript Object Notation) y JSON-RPC. El ensamblado de reportes en formato impreso y PDF se maneja a través del motor de plantillas de marcado QWeb.

### 4. Motor de Base de Datos y Persistencia
- **Plataforma Core:** **PostgreSQL** (Versión 14 o superior, edición Enterprise gestionada por Odoo.sh).
- **Clasificación:** Sistema de Gestión de Bases de Datos Relacional Orientada a Objetos (ORDBMS).
- **Conformidad Transaccional:** Pleno cumplimiento de las propiedades **ACID** (Atomicidad, Consistencia, Aislamiento, Durabilidad). Todo cobro o emisión de factura ejecuta un bloque transaccional atómico: si el cálculo del IGTF o el asiento de contrapartida fiscal fallan, el motor invoca un *Rollback* automático, impidiendo descuadres o facturas huérfanas en el Libro de Ventas.
- **Integridad Relacional:** Las llaves foráneas (*Foreign Keys*) operan bajo políticas restrictivas (`ON DELETE RESTRICT`). Es físicamente imposible que un usuario administrador o gerente elimine un impuesto, un diario contable o una tasa de cambio que ya ha sido procesada y declarada.
- **Respaldo y Recuperación (Disaster Recovery Plan):** 
  - **Copias de Seguridad Diarias:** El clúster Odoo.sh realiza *backups* completos de la base de datos y el sistema de archivos (*Filestore*) hacia repositorios distribuidos geográficamente (Norteamérica y Europa).
  - **Recuperación en el Tiempo (PITR - *Point in Time Recovery*):** Activación de archivos de registro de escritura (*WAL - Write-Ahead Logging*) que permiten restaurar la base de datos y su estado fiscal a un segundo exacto en el tiempo ante cualquier siniestro cibernético.
  - **Cifrado en Reposo:** Los volúmenes físicos de almacenamiento en disco están cifrados, salvaguardando el secreto tributario y comercial de la empresa.

### 5. Monitoreo, Auditoría y Seguridad Informática
- **Registro Inmutable de Auditoría (Audit Log):** Sistema de vigilancia activa embebido en el *Backend*. Toda instrucción DML (*Data Manipulation Language*) aplicada sobre tablas de alta sensibilidad fiscal (Tasas BCV, Facturas, Diarios, Retenciones, Reglas de Impuesto) invoca un *Trigger* aplicativo que almacena una traza criptográfica que contiene:
  - ID y nombre completo del empleado responsable.
  - Dirección IP y metadata de la sesión (provista por los *logs* de enrutamiento).
  - Sello de tiempo inviolable (*Timestamp* estandarizado).
  - Diferencial exacto del registro modificado (estado *Before* vs *After*).
- **Control de Acceso Basado en Roles (RBAC):** La seguridad operativa se rige por políticas de grupo y Reglas de Registro (*Record Rules*). El aplicativo oculta visualmente e inhibe procesalmente los botones críticos ("Cancelar Factura", "Modificar Correlativo", "Eliminar Pago") a los operadores de facturación y tesorería. Las potestades de corrección o reversión quedan circunscritas a roles de Gerencia/Auditoría mediante Notas de Crédito autorizadas.
- **Correlatividad y Bloqueo Fiscal:** Las secuencias de control de los talonarios fiscales (`ir.sequence`) operan en el nivel más bajo de la base de datos, garantizando la numeración alfanumérica continua (sin saltos). Además, el sistema activa automáticamente el "Bloqueo de Períodos Fiscales" (*Lock Dates*), prohibiendo técnicamente la inserción o anulación de documentos con fechas pertenecientes a ejercicios del ISLR o períodos de IVA ya declarados ante el SENIAT.

### 6. Tipo de Conexión, Interfaces y Dispositivos Externos
- **Capa de Red y Seguridad en Tránsito:** La totalidad de las peticiones entre las terminales de los usuarios y el servidor en la nube viajan encriptadas bajo el estándar **TLS 1.2 / TLS 1.3 (Transport Layer Security)** con certificados SSL certificados por una Autoridad Raíz (CA) vigente, mitigando interceptación de información y ataques *Man-in-the-Middle* (MitM).
- **Integración Homologada de Hardware (Máquinas Fiscales):**
  - **Topología IoT (Internet of Things):** Para conectar la infraestructura en la nube (PaaS) con los periféricos ubicados en los locales físicos, se implementa un concentrador local (IoT Box / Odoo IoT).
  - **Protocolo de Impresión Fiscal:** La comunicación es asincrónica y bidireccional. Al emitir una factura, el servidor de Odoo ensambla una trama de datos (JSON estructurado) con comandos de cabecera, montos gravados, tasas exentas y medios de pago (incluyendo percepciones IGTF). El cliente del navegador transporta la solicitud mediante conexiones persistentes (*WebSockets - WSS*) o peticiones locales HTTPS hacia el IoT Box, el cual retransmite las directivas vía cable de puerto serial (RS-232/USB) a la tarjeta fiscal de la Impresora.
  - **Aseguramiento del Documento:** La Máquina Fiscal procesa la trama. Si es exitosa, imprime el papel térmico y retorna obligatoriamente el "Número de Factura", "Número de Control" y "Serial del Hardware". El protocolo IoT de Odoo intercepta esta respuesta y actualiza automáticamente el asiento de la factura en la nube. **Si no hay retorno válido desde el hardware, la factura no se totaliza en el sistema ERP.**
- **Interfaces de Integración (APIs Externas):**
  - Ejecución de subrutinas automáticas (*Cron Jobs*) vía API REST/SOAP para la sincronización diaria de las Tasas de Cambio Oficiales emitidas y publicadas en el portal del Banco Central de Venezuela (BCV).
  - Exposición de *Endpoints* securizados bajo especificaciones XML-RPC / JSON-RPC para la interoperabilidad pasiva o activa con plataformas de Facturación Electrónica (Integradores Tecnológicos autorizados por el SENIAT) y pasarelas de cobro interbancarias.
