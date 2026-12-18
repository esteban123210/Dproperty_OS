# Reportes: qué muestra cada uno y cómo se calcula

Todos salen del mismo Libro. Las filas anuladas no cuentan. Comisiones siempre sin ITBMS.

## `negocios`: cuadro de control de negocios
Una fila por negocio, con las columnas del archivo "Negocios" de Sandra: estatus, tipo, comercial, referido, broker externo, fecha de inicio, proyecto, unidad, precio, comprador, porcentajes y valores de cada parte, hasta 5 abonos con fecha y recaudo (con ITBMS), cobrado antes de 2027, recaudo total, saldo y el último comentario de seguimiento. El estado y las condiciones son las del NEGOCIO más todos los CAMBIO_NEGOCIO, en orden de fecha.

## `comisiones`: control de comisiones por proyecto
Una pestaña por proyecto, como los archivos de control de comisiones de Sandra. Para el primer y el segundo 50%: valor cobrado, fecha, valor recibido con ITBMS, lo pagado a vendedores, dirección comercial, referido y broker externo, y la fecha del último pago. Al final: saldo por cobrar y comisiones por pagar. La pestaña **Por pagar** lista lo pendiente por negocio y beneficiario.

**Cómo se calcula lo que se debe.** Cada peso cobrado (sin ITBMS) se reparte con las condiciones del negocio:
- broker externo = cobro × pct_broker_externo / pct_comision_total
- parte Dproperty = cobro × pct_dproperty / pct_comision_total
- vendedores internos = parte Dproperty × pct_br_interno, y entre ellos según `reparto_comercial`
- dirección comercial = parte Dproperty × pct_dir_comercial
- referido = parte Dproperty × pct_referido

Lo pendiente es lo que corresponde menos lo pagado. Un número negativo es un anticipo. Se suman los saldos iniciales por pagar, menos los pagos vinculados a ellos.

## `cuadro-financiero`: cuadro financiero de Silvia
Una pestaña por mes con el formato de Silvia: comisiones recibidas, gastos por sección (servicios fijos, salarios, décimo, CSS, insumos, caja menuda, reparación, gastos de representación, operación, impuestos, marketing, eventos locales e internacionales), comisiones pagadas (asesores, brokers, referidos), total y saldo acumulado. La pestaña RESUMEN suma el año y resta lo pendiente por pagar. Los gastos van con ITBMS (lo que salió). Los gastos con tarjeta aparecen línea por línea en el mes del gasto; el pago de la tarjeta no se repite. Los patrocinios restan dentro de eventos.

## `pyg`: estado de resultados
Dos pestañas, mes a mes:
- **Base cobrada:** ingresos = cobros. Es la que se compara con el reparto de Simón.
- **Base facturada:** ingresos = facturas emitidas. Es la más parecida a la de Elmer.

Las comisiones cuentan cuando se pagan. Los gastos van por línea del presupuesto, sin ITBMS. Los pagos de deudas de 2026 no cuentan (ya se contaron al cerrar 2026). El ITBMS pagado a la DGI y el impuesto sobre la renta no son gasto operativo.

## `simon`: reparto de Simón (45/10/10/20/15)
Sobre la facturación neta cobrada (cobros menos lo que les corresponde a brokers externos y referidos):
- **Comisiones internas:** lo que corresponde a los vendedores por lo cobrado.
- **Gestión comercial:** dirección comercial + gastos con bolsa "Gestión comercial", es decir, gasto de la dirección comercial y gasto sin detalle.
- **Gestión administrativa:** gastos de estructura (equipo de apoyo, oficina, contador, banco, programas, café, menores).
- **Gastos:** viajes, ferias, eventos, comidas con clientes, marketing.
- **Utilidad:** lo que queda.

Lo que corresponde y no se ha pagado cuenta como pagado, igual que en el cierre de 2026. Los brokers externos se pagan antes del reparto: cada dólar que no va a un tercero sube la facturación neta.

## `cobrar-pagar`
- **Por cobrar:** comisión total de cada negocio no caído, menos lo cobrado antes de 2027 y desde 2027.
- **Por pagar por persona:** total pendiente por beneficiario.

## `caja`
Saldo inicial más entradas menos salidas por mes (con ITBMS). Los gastos con tarjeta no salen de la caja hasta el PAGO_TARJETA; los pagados por la persona, hasta el REEMBOLSO.

## `tarjeta`
Todas las líneas de tarjeta con persona, comercio, motivo y comprobante. Además, por mes, lo registrado frente a lo pagado: si la diferencia crece, hay gasto con tarjeta que nadie anotó. El pago llega el mes siguiente; mira el acumulado.

## `pendientes`
Errores y avisos de todo el libro: falta de comprobante, gasto sin detalle, broker sin factura, tarifa por encima de lo acordado, pagos mayores que lo cobrado, posibles duplicados, filas escritas a mano y datos de catálogo por confirmar.

## Cortes que no son un reporte fijo
Por vendedor, por broker, por evento, por proyecto, por origen del cliente: lee el Libro como tabla (pandas o una hoja nueva) y filtra por la columna que corresponde. Usa las mismas reglas: montos sin ITBMS, sin filas anuladas, SALDO_INICIAL aparte.
