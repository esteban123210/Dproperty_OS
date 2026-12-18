# Columnas, tipos de registro y listas

Generado desde `scripts/libro.py`. Si cambia el script, se vuelve a generar.

## Columnas de la pestaña Libro (en este orden)

| # | Columna | Qué va |
|---|---|---|
| 1 | `id` | Lo genera el script. Nunca se repite. |
| 2 | `fecha_registro` | Fecha y hora en que se anotó. |
| 3 | `registrado_por` | SH (Sandra Herrera) o SM (Silvia Márquez); ES solo para saldos iniciales y ajustes. |
| 4 | `area` | COMISIONES (Sandra) u OFICINA (Silvia). |
| 5 | `tipo_registro` | Qué pasó. Ver lista de tipos. |
| 6 | `fecha` | Fecha en que pasó (AAAA-MM-DD). |
| 7 | `negocio_id` | PROYECTO-UNIDAD, por ejemplo NAYAMARA-804. Une todas las filas de una venta. |
| 8 | `tipo_negocio` | VENTA, ALQUILER o CESION. |
| 9 | `proyecto` | Código del catálogo Proyectos. |
| 10 | `unidad` | Unidad tal como la escribe el desarrollador. |
| 11 | `cliente` | Nombre del comprador o arrendatario. Sin teléfono ni correo. |
| 12 | `origen_cliente` | De dónde vino el cliente. |
| 13 | `precio` | Precio de venta (o canon mensual en alquiler). |
| 14 | `pct_comision_total` | Comisión total que paga el desarrollador, fracción del precio (0.06 = 6%). |
| 15 | `pct_dproperty` | Parte de la comisión que queda en Dproperty, fracción del precio. |
| 16 | `comercial` | Vendedores internos, códigos separados por + (FP+JDH). |
| 17 | `reparto_comercial` | Reparto entre vendedores, por ejemplo FP:50;JDH:50. Vacío = partes iguales. |
| 18 | `pct_br_interno` | Parte de la comisión Dproperty para los vendedores internos (0.5, 0.35, 0.45). |
| 19 | `pct_dir_comercial` | Parte de la comisión Dproperty para dirección comercial (0.10 o 0). |
| 20 | `referido` | Nombre de quien refirió, si hay. |
| 21 | `pct_referido` | Parte de la comisión Dproperty para el referido. |
| 22 | `broker_externo` | Código del catálogo Brokers (NINGUNO si es venta directa). |
| 23 | `pct_broker_externo` | Comisión del broker externo, fracción del precio. |
| 24 | `estado_negocio` | RESERVA, EN_REVISION, PROMESA_FIRMADA, EN_PROCESO, COMPLETA_10, CERRADO, CAIDO. |
| 25 | `cobrado_previo` | Solo en negocios cargados al inicio: comisión ya cobrada antes de 2027, sin ITBMS. |
| 26 | `hito` | PRIMER_50, SEGUNDO_50, UNICO, ANTICIPO u OTRO. |
| 27 | `concepto` | Código del catálogo Conceptos (gastos y saldos). |
| 28 | `descripcion` | Para qué fue, en palabras simples. Obligatoria en gastos. |
| 29 | `contraparte` | Quién paga o a quién se le paga: desarrollador, proveedor, broker. |
| 30 | `persona` | Persona de Dproperty: quien gastó, quien cobra la comisión o a quien se reembolsa. |
| 31 | `monto` | USD sin ITBMS. Siempre positivo; el tipo dice si entra o sale. |
| 32 | `itbms` | ITBMS de la factura (7%). |
| 33 | `retencion` | ITBMS u otro valor retenido por quien paga. |
| 34 | `total` | monto + itbms - retencion. Lo calcula el script. |
| 35 | `medio_pago` | TRANSFERENCIA, TARJETA, CHEQUE, EFECTIVO, CAJA_MENUDA, REEMBOLSO, CRUCE_DE_CUENTAS. |
| 36 | `cuenta` | Código del catálogo Cuentas (BANCO, TDC, CM-MIV...). |
| 37 | `referencia` | Número de transferencia, línea del estado de la tarjeta o cheque. Sirve para cuadrar con Nelly. |
| 38 | `factura` | Número de factura emitida o recibida. |
| 39 | `comprobante` | Enlace al recibo o SI/NO. |
| 40 | `evento` | Código del catálogo Eventos, si el gasto es de un evento o feria. |
| 41 | `vinculado_a` | id de otra fila relacionada (factura que se cobra, gasto que se reembolsa, fila que se anula). |
| 42 | `cuadro_silvia` | Sección del cuadro financiero de Silvia. Lo calcula el script. |
| 43 | `linea_presupuesto` | Línea del presupuesto. Lo calcula el script. |
| 44 | `bolsa_simon` | Bolsa del reparto de Simón (45/10/10/20/15). Lo calcula el script. |
| 45 | `afecta_resultado` | SI/NO. Lo calcula el script. |
| 46 | `afecta_caja` | ENTRA, SALE o NO. Lo calcula el script. |
| 47 | `aprobado_por` | Código de quien aprobó una excepción. |
| 48 | `estado_conciliacion` | PENDIENTE, CONCILIADO o DIFERENCIA frente a la contabilidad. |
| 49 | `nota` | Cualquier aclaración. |
| 50 | `via` | SKILL si la escribió Claude con esta skill; MANUAL si alguien la tocó a mano. |

Las columnas `id`, `fecha_registro`, `total`, `cuadro_silvia`, `linea_presupuesto`, `bolsa_simon`, `afecta_resultado`, `afecta_caja` y `via` las llena el script.

## Tipos de registro

| Tipo | Quién | Caja | Resultado | Obligatorios | Qué es |
|---|---|---|---|---|---|
| `NEGOCIO` | COMISIONES | NO | NO | fecha, negocio_id, tipo_negocio, proyecto, unidad, cliente, origen_cliente, precio, pct_comision_total, pct_dproperty, comercial, pct_br_interno, pct_dir_comercial, broker_externo, pct_broker_externo, estado_negocio | Venta, alquiler o cesión nueva (o cargada al inicio). No mueve dinero. |
| `CAMBIO_NEGOCIO` | COMISIONES | NO | NO | fecha, negocio_id, descripcion | Cambio de estado o de condiciones de un negocio. Solo se llenan los campos que cambian. |
| `FACTURA_EMITIDA` | COMISIONES | NO | SI | fecha, negocio_id, hito, contraparte, monto, itbms, factura | Factura de comisión al desarrollador. |
| `COBRO` | COMISIONES | ENTRA | SI | negocio_id, fecha, hito, monto, medio_pago, cuenta, referencia, itbms | Entró dinero de una comisión. |
| `PAGO_COMISION_INTERNA` | COMISIONES | SALE | SI | negocio_id, fecha, hito, monto, medio_pago, cuenta, referencia, persona | Pago a un vendedor interno. |
| `PAGO_DIRECCION_COMERCIAL` | COMISIONES | SALE | SI | negocio_id, fecha, hito, monto, medio_pago, cuenta, referencia, persona | Pago de dirección comercial. |
| `PAGO_REFERIDO` | COMISIONES | SALE | SI | negocio_id, fecha, hito, monto, medio_pago, cuenta, referencia, contraparte | Pago a un referido. |
| `PAGO_BROKER_EXTERNO` | COMISIONES | SALE | SI | fecha, hito, contraparte, monto, medio_pago, cuenta, referencia, factura | Pago a un broker externo (necesita su factura). |
| `DEVOLUCION` | COMISIONES | SALE | SI | fecha, negocio_id, monto, medio_pago, cuenta, referencia, descripcion | Comisión devuelta al desarrollador (negocio caído). |
| `GASTO` | OFICINA | SEGUN_MEDIO | CONCEPTO | fecha, concepto, descripcion, contraparte, persona, monto, medio_pago, comprobante | Cualquier gasto de la empresa. |
| `PAGO_TARJETA` | OFICINA | SALE | NO | fecha, cuenta, monto, referencia | Pago del estado de la tarjeta. No es gasto: los gastos son las líneas de la tarjeta. |
| `REEMBOLSO` | OFICINA | SALE | NO | fecha, persona, monto, medio_pago, cuenta, vinculado_a | Se le devuelve a una persona lo que pagó de su bolsillo. |
| `INGRESO_OTRO` | OFICINA | ENTRA | SI | fecha, concepto, descripcion, contraparte, monto, medio_pago, cuenta | Dinero que entra y no es comisión (patrocinio de evento, otros). |
| `TRASPASO` | OFICINA | NO | NO | fecha, monto, cuenta, descripcion | Movimiento entre cuentas propias (por ejemplo, reponer caja menuda). |
| `SALDO_INICIAL` | AMBAS | NO | NO | fecha, concepto, monto, descripcion | Saldo al 31/12/2026: banco, por cobrar o por pagar. |
| `ANULACION` | AMBAS | NO | NO | fecha, vinculado_a, descripcion | Anula una fila equivocada. Nunca se borra ni se edita una fila: se anula y se escribe la correcta. |

SEGUN_MEDIO: un GASTO con TARJETA o REEMBOLSO no sale de la caja hasta el PAGO_TARJETA o el REEMBOLSO. CONCEPTO: lo decide la columna afecta_resultado del concepto.

## Listas cerradas

- `area`: COMISIONES, OFICINA
- `tipo_negocio`: VENTA, ALQUILER, CESION
- `estado_negocio`: RESERVA, EN_REVISION, PROMESA_FIRMADA, EN_PROCESO, COMPLETA_10, CERRADO, CAIDO
- `hito`: PRIMER_50, SEGUNDO_50, UNICO, ANTICIPO, OTRO
- `medio_pago`: TRANSFERENCIA, TARJETA, CHEQUE, EFECTIVO, CAJA_MENUDA, REEMBOLSO, CRUCE_DE_CUENTAS
- `origen_cliente`: BROKER_EXTERNO, REFERIDO, CLUB_IEI, FERIA, EVENTO_PANAMA, BASE_PROPIA, PORTAL_WEB, REDES_SOCIALES, DESARROLLADOR, OTRO
- `estado_conciliacion`: PENDIENTE, CONCILIADO, DIFERENCIA

## Conceptos (catálogo inicial)

| Código | Para qué | Sección de Silvia | Línea del presupuesto | Bolsa de Simón |
|---|---|---|---|---|
| `ALQUILER_OFICINA` | Alquiler de la oficina | SERVICIOS FIJOS | Oficina | Gestión administrativa |
| `INTERNET_TELEFONO` | Internet y telefonía fija (Tigo, Más Móvil) | SERVICIOS FIJOS | Oficina | Gestión administrativa |
| `ELECTRICIDAD_GAS` | Luz y gas (Naturgy) | SERVICIOS FIJOS | Oficina | Gestión administrativa |
| `CELULARES_ADMIN` | Celulares del equipo de administración | SERVICIOS FIJOS | Oficina | Gestión administrativa |
| `AGUA` | Agua (H dos O) | SERVICIOS FIJOS | Oficina | Gestión administrativa |
| `SALARIO` | Salario del equipo de apoyo | SALARIOS | Equipo de apoyo | Gestión administrativa |
| `DECIMO_TERCER_MES` | Décimo tercer mes | DECIMO TERCER MES | Equipo de apoyo | Gestión administrativa |
| `CSS` | Caja de Seguro Social | CSS | Equipo de apoyo | Gestión administrativa |
| `PRESTACIONES` | Vacaciones, liquidaciones y otras prestaciones | SALARIOS | Equipo de apoyo | Gestión administrativa |
| `PAPELERIA` | Papelería | INSUMOS | Oficina | Gestión administrativa |
| `IMPRESIONES_OFICINA` | Impresiones de oficina | INSUMOS | Oficina | Gestión administrativa |
| `CAFETERIA` | Café y comida de oficina | INSUMOS | Café y comida de oficina | Gestión administrativa |
| `CAJA_MENUDA` | Gasto menor pagado con caja menuda | CAJA MENUDA | Gastos menores | Gestión administrativa |
| `REPARACION_MANTENIMIENTO` | Reparación y mantenimiento | REPARACION Y MANTENIMIENTO | Oficina | Gestión administrativa |
| `LIMPIEZA_FUMIGACION` | Limpieza y fumigación | GASTOS DE OPERACION | Oficina | Gestión administrativa |
| `SOFTWARE_CRM` | CRM y programas | GASTOS DE OPERACION | Contador, abogados, banco y programas | Gestión administrativa |
| `CONTADOR_LEGAL` | Contador, abogados, servicio de planilla | GASTOS DE OPERACION | Contador, abogados, banco y programas | Gestión administrativa |
| `FIANZA_LICENCIA` | Fianzas y licencias de corredor | GASTOS DE OPERACION | Contador, abogados, banco y programas | Gestión administrativa |
| `GREMIOS` | Gremios (Acobir, Fedelonjas) | GASTOS DE OPERACION | Contador, abogados, banco y programas | Gestión administrativa |
| `CARGOS_BANCARIOS` | Comisiones y cargos del banco | IMPUESTOS Y CARGOS BANCARIOS | Contador, abogados, banco y programas | Gestión administrativa |
| `TASA_UNICA` | Tasa única de sociedad y tasas | IMPUESTOS Y CARGOS BANCARIOS | Contador, abogados, banco y programas | Gestión administrativa |
| `ITBMS_DGI` | ITBMS pagado a la DGI (no es gasto) | IMPUESTOS Y CARGOS BANCARIOS | Fuera del resultado | Fuera del reparto |
| `IMPUESTO_RENTA` | Impuesto sobre la renta (debajo de la utilidad) | IMPUESTOS Y CARGOS BANCARIOS | Fuera del resultado | Fuera del reparto |
| `PORTALES` | Portales inmobiliarios (Compre o Alquile, Encuentra 24) | MARKETING | Publicidad digital y portales | Gastos |
| `PAUTA_DIGITAL` | Pauta en redes y Google | MARKETING | Publicidad digital y portales | Gastos |
| `AGENCIA_DISENO` | Agencias, diseño, video, community manager, sitio web | MARKETING | Agencias, diseño e impresos | Gastos |
| `IMPRESOS_COMERCIALES` | Impresos y material comercial | MARKETING | Agencias, diseño e impresos | Gastos |
| `ATENCION_CLIENTES` | Regalos y atenciones a clientes | GASTOS DE OPERACION | Comidas con clientes | Gastos |
| `COMIDA_CLIENTES` | Comidas con clientes | GASTOS DE REPRESENTACION | Comidas con clientes | Gastos |
| `VIAJE_TRABAJO` | Pasajes, hotel y transporte de un viaje comercial sin feria | GASTOS DE REPRESENTACION | Viajes de trabajo | Gastos |
| `FERIA_EXTERIOR` | Ferias fuera de Panamá (inscripción, stand, viaje de la feria) | EVENTOS INTERNACIONALES | Ferias fuera de Panamá | Gastos |
| `EVENTO_PANAMA` | Eventos con inversionistas en Panamá (Club IEI, lanzamientos) | EVENTOS LOCALES | Eventos con inversionistas en Panamá | Gastos |
| `PATROCINIO_EVENTO` | Patrocinio recibido para un evento (resta al costo) | EVENTOS LOCALES | Eventos con inversionistas en Panamá | Gastos |
| `GASTO_DIRECCION_COMERCIAL` | Gasto de la dirección comercial con detalle | GASTOS DE REPRESENTACION | Gasto comercial de dirección | Gestión comercial |
| `GASTO_SIN_DETALLE` | TEMPORAL: gasto que aún no tiene explicación | GASTOS DE REPRESENTACION | Gasto comercial de dirección | Gestión comercial |
| `VEHICULO` | Combustible, mantenimiento y seguro del vehículo | GASTOS DE OPERACION | Gastos menores | Gestión administrativa |
| `OTRO_GASTO` | Otro gasto (explicar en la descripción) | GASTOS DE OPERACION | Gastos menores | Gestión administrativa |
| `CAJA_BANCO` | Saldo de banco o caja (solo SALDO_INICIAL) |  | Fuera del resultado | Fuera del reparto |
| `OTRO_INGRESO` | Otro ingreso que no es comisión | OTROS INGRESOS | Otros ingresos | Fuera del reparto |
| `POR_COBRAR_INICIAL` | Comisión por cobrar al 31/12/2026 |  | Fuera del resultado | Fuera del reparto |
| `POR_PAGAR_INICIAL` | Comisión o cuenta por pagar al 31/12/2026 |  | Fuera del resultado | Fuera del reparto |
