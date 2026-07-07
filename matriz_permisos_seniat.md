# Matriz de Permisología Odoo - Perfiles Críticos (Normativa SENIAT)

La siguiente matriz detalla los permisos recomendados en Odoo para cumplir con las mejores prácticas contables y las exigencias de segregación de funciones del SENIAT.

## 1. Departamento de Contabilidad
Encargados del registro fiscal, libros de compra/venta, impuestos (IVA/ISLR) y estados financieros.

### Contador Principal (Jefe de Contabilidad)
* **Rol en Odoo:** `Facturación: Administrador` (o `Consolidation/Asesor` dependiendo de la versión).
* **Funciones:** Tiene acceso a la configuración contable, impuestos, posiciones fiscales y libros contables. Puede crear, asentar y revertir (mediante notas de crédito) facturas y asientos.
* **Restricción SENIAT:** Se le debe deshabilitar el permiso de **"Permitir cancelar asientos"** o **"Eliminar"**. Cualquier error se debe corregir reversando el documento (Nota de Crédito) para dejar un rastro de auditoría claro.

### Analista de Contabilidad
* **Rol en Odoo:** `Facturación: Contable` (o `Facturación`).
* **Funciones:** Su trabajo es operativo. Registra facturas de proveedores, emite facturas de clientes (si aplica) y procesa los comprobantes de retención (IVA e ISLR).
* **Restricción SENIAT:** **NO** deben tener permisos sobre los Diarios de Banco ni Efectivo. **NO** pueden cambiar la configuración de los impuestos. Una vez que validan (Publican) una factura, no pueden devolverla a borrador.

---

## 2. Departamento de Tesorería
Encargados del flujo de caja, pagos, cobranzas y conciliación bancaria.

### Tesorero (Jefe de Tesorería)
* **Rol en Odoo:** `Facturación: Contable` + `Permisos especiales sobre diarios de liquidez`.
* **Funciones:** Aprueba los pagos masivos, realiza las transferencias reales en el banco y ejecuta la conciliación bancaria en Odoo cruzando los extractos del banco con los pagos registrados.
* **Restricción SENIAT:** El tesorero **NO** debería tener permisos para crear ni publicar facturas de proveedores. Su función es estrictamente mover el dinero y conciliar lo que ya fue aprobado por contabilidad. (Segregación de funciones).

### Analista de Tesorería (Cuentas por Pagar / Cobrar)
* **Rol en Odoo:** `Facturación: Solo Lectura` (para ver facturas) + `Permisos para registrar pagos`.
* **Funciones:** Su tarea principal es presionar el botón "Registrar Pago" en las facturas publicadas por contabilidad. Registran los recibos de pago y los envían para que el Tesorero los ejecute.
* **Restricción SENIAT:** No pueden crear facturas, no pueden tocar los extractos bancarios ni hacer la conciliación final. 

---

## 3. Departamento de Administración
Supervisión global y gestión administrativa del negocio.

### Administrador (Gerente Administrativo)
* **Rol en Odoo:** `Facturación: Administrador` + `Administrador de la aplicación`.
* **Funciones:** Tiene una vista global de los reportes, flujos de caja y estados de resultados. Puede configurar diarios y cuentas si es necesario.
* **Restricción SENIAT:** Aunque es el Administrador de la empresa, a nivel de sistema **NO debe usar el usuario 'admin' base de Odoo (superuser)** para sus tareas diarias. Debe tener un usuario propio. Si necesita hacer un ajuste contable directo, debe pasar primero por el Contador.

### Analista Administrativo
* **Rol en Odoo:** Roles mixtos limitados (`Ventas: Usuario`, `Compras: Usuario`, `Facturación: Solo Lectura`).
* **Funciones:** Puede crear órdenes de compra y órdenes de venta, pero su alcance financiero llega hasta allí. 
* **Restricción SENIAT:** Tienen bloqueada la creación de facturas fiscales y pagos. Ellos gestionan la operatividad, pero la legalidad (factura) y el dinero (pago) se lo dejan a Contabilidad y Tesorería respectivamente.

---

## Recomendaciones Críticas (Lockdown del Sistema)

Para garantizar que el sistema pase una auditoría fiscal:

1. **Bloqueo de fechas (Lock Dates):** El Contador Principal debe establecer la **Fecha de Bloqueo** cada fin de mes, una vez declarados los impuestos. Esto evita que cualquier analista (de contabilidad o tesorería) registre una factura o pago con fecha del mes anterior, descuadrando los libros de IVA/ISLR ya declarados.
2. **Eliminación bloqueada:** Ve al menú técnico (Configuración > Técnico > Modelos) o usa reglas de registro (Record Rules) para asegurar que el grupo `Facturación / Contable` tenga desmarcada la casilla de **Eliminar (Unlink)** en los modelos `account.move` (Asientos/Facturas) y `account.payment` (Pagos). 
3. **Módulo de Auditoría:** Tal como conversamos, el grupo de Administración debe tener acceso a ver los reportes del módulo de auditoría (`Security Master` o `auditlog`), pero **nadie** debe tener permisos para alterar o borrar los registros de esa bitácora.
