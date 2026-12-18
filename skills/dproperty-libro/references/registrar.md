# Cómo registrar cada cosa

Pregunta solo lo que falta. Si la persona ya lo dijo, no lo vuelvas a pedir. Agrupa lo que falta en una sola pregunta.

## Comisiones (Sandra Herrera, SH)

### Venta, alquiler o cesión nueva: `NEGOCIO`
Se registra cuando se firma la reserva o la promesa. No mueve dinero: deja fijas las condiciones que después reparten cada cobro.

Hay que tener:
- fecha de inicio, proyecto, unidad (el `negocio_id` lo arma el script: PROYECTO-UNIDAD)
- tipo de negocio, cliente (solo nombre), **origen del cliente** (de dónde vino)
- precio (en alquiler, el canon mensual)
- `pct_comision_total`: lo que paga el desarrollador (0.06 = 6%; en alquiler 1 = un mes, 0.5 = medio mes)
- `pct_dproperty` y `pct_broker_externo`: en una venta los dos suman el total
- `comercial`: los vendedores internos (FP+JDH), y `reparto_comercial` si no es en partes iguales (FP:60;JDH:40)
- `pct_br_interno`: parte de la comisión Dproperty para los vendedores (0.5, 0.35, 0.45)
- `pct_dir_comercial`: parte de la comisión Dproperty para la dirección comercial (0.10 cuando aplica, si no 0)
- `referido` y `pct_referido` (parte de la comisión Dproperty), si hay
- `broker_externo` (código del catálogo; NINGUNO si es venta directa)
- `estado_negocio`: normalmente EN_PROCESO o PROMESA_FIRMADA

Ejemplo:
> Sandra: Nueva venta, Nayamara 804, cliente Juan José Franco, 346.800, comisión 6%, Dproperty 3,5%, Luciano 2,5%, vendió JDH al 35%, con dirección comercial.
>
> Claude: (arma la fila, el script avisa que la tarifa de Luciano está por confirmar) "Falta el origen del cliente: ¿vino por Luciano (BROKER_EXTERNO) o por otra vía?" … muestra la fila … "¿La anoto?"

### Cambio en un negocio: `CAMBIO_NEGOCIO`
Para cambiar el estado (COMPLETA_10, CERRADO, CAIDO) o una condición (porcentaje, broker, vendedor). Solo se llenan `negocio_id`, `fecha`, `descripcion` (qué cambió y por qué) y las columnas que cambian. Lo demás queda como estaba.

### Factura al desarrollador: `FACTURA_EMITIDA`
negocio_id, hito (PRIMER_50, SEGUNDO_50, UNICO), contraparte (desarrollador), monto sin ITBMS, itbms, número de factura.

### Entró el dinero: `COBRO`
negocio_id, hito, monto sin ITBMS, itbms, retención si la hubo, medio de pago, cuenta, referencia de la transferencia. Si se conoce la factura, `vinculado_a` = id de la FACTURA_EMITIDA.

Después de escribirlo, muestra el `reparto_de_este_cobro`: "Con este cobro corresponde pagar: JDH $2.124,15 · dirección comercial (LAL) $606,90 · Luciano $4.335,00".

### Pagos de comisión
- `PAGO_COMISION_INTERNA`: `persona` = código del vendedor.
- `PAGO_DIRECCION_COMERCIAL`: `persona` = LAL.
- `PAGO_REFERIDO`: `contraparte` = nombre del referido, escrito igual que en el NEGOCIO.
- `PAGO_BROKER_EXTERNO`: `contraparte` = código del broker y **número de su factura**. Sin factura no se paga, salvo `aprobado_por: SR`.

Todos llevan negocio_id, hito, monto, fecha, medio de pago, cuenta y referencia. Para pagar una deuda que venía de 2026 (por ejemplo Juan Londoño), `vinculado_a` = id del SALDO_INICIAL que se está pagando; ese pago no cuenta como gasto de 2027.

Si en un solo pago se le pagan varias ventas a una persona, es una fila por negocio con la misma referencia.

### Negocio caído con comisión devuelta: `DEVOLUCION`
negocio_id, monto devuelto, medio, cuenta, referencia y motivo. Además un CAMBIO_NEGOCIO con estado CAIDO.

## Oficina (Silvia Márquez, SM)

### Cualquier gasto: `GASTO`
Hay que tener:
- fecha del gasto (no la del pago de la tarjeta)
- **concepto** (catálogo Conceptos). Si dudas entre dos, pregunta.
- **descripcion: para qué fue**, con cliente, proyecto o motivo. "Cena" no sirve; "Cena con comprador de Ébano 19C para cerrar el segundo pago" sí.
- contraparte (proveedor o comercio), persona (quién gastó o a quién corresponde)
- monto sin ITBMS e itbms
- medio de pago:
  - `TARJETA`: además `cuenta` (TDC) y `referencia` = la línea del estado de cuenta
  - `REEMBOLSO`: lo pagó la persona de su bolsillo; después va un REEMBOLSO
  - `CAJA_MENUDA`: con `cuenta` CM-MIV o CM-GR
  - `TRANSFERENCIA` o `CHEQUE`: con cuenta y referencia
- comprobante: enlace al recibo, o SI/NO. Sin comprobante necesita `aprobado_por: ES`.
- `evento`, si es de una feria o de un viaje del Club IEI

Nómina: un GASTO por persona y mes, concepto SALARIO, `persona` = la persona. Décimo tercer mes y CSS con su concepto.

Ejemplo:
> Silvia: Luz pagó con la tarjeta 340 dólares en Maito el 18, cena con el comprador de Ébano 19C.
>
> Claude: "¿Los 340 incluyen ITBMS? ¿Tienes la línea del estado o el recibo?" … arma: concepto COMIDA_CLIENTES, persona LAL, monto 317,76, itbms 22,24, medio TARJETA, cuenta TDC … "¿La anoto?"

### Estado de la tarjeta cada mes
1. Cada línea del estado es un GASTO con medio TARJETA y su `referencia`. Si nadie sabe todavía para qué fue, va como `GASTO_SIN_DETALLE` y Silvia le pregunta a quien la usó (7 días).
2. El pago del estado es un `PAGO_TARJETA` (cuenta, monto, referencia). No es gasto: así no se cuenta dos veces.
3. El reporte `tarjeta` compara lo pagado con lo registrado. La diferencia es gasto que nadie anotó.

### Reembolso a una persona: `REEMBOLSO`
persona, monto, medio, cuenta y `vinculado_a` = ids de los GASTO que se reembolsan, separados por coma.

### Dinero que entra y no es comisión: `INGRESO_OTRO`
Patrocinio de un viaje (concepto PATROCINIO_EVENTO, con su `evento`): en el PyG resta al costo del evento. Otros: OTRO_INGRESO.

### Movimiento entre cuentas propias: `TRASPASO`
Por ejemplo, reponer la caja menuda. No es gasto ni ingreso.

## Ambas

### Saldo inicial al 31/12/2026: `SALDO_INICIAL` (lo hace Esteban)
- Banco y cajas: concepto CAJA_BANCO, cuenta, monto.
- Por pagar: concepto POR_PAGAR_INICIAL, contraparte (o persona), monto, descripción (por ejemplo, Juan Londoño $131.383).
- Por cobrar que no esté ligado a un negocio: concepto POR_COBRAR_INICIAL.
- Los negocios en proceso se cargan como NEGOCIO con `cobrado_previo` = lo ya cobrado antes de 2027 (sin ITBMS).

### Algo quedó mal: `ANULACION`
`vinculado_a` = id de la fila equivocada, descripción del error. Luego se registra la fila correcta. Nunca se borra ni se edita una fila.
