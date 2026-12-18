---
name: dproperty-libro
description: Libro interno de Dproperty Panamá. Úsala cuando Silvia Márquez o Sandra Herrera (o Esteban) quieran anotar un gasto, una factura, un cobro de comisión, un pago a un vendedor, a la dirección comercial o a un broker externo, una venta o alquiler nuevo, un cambio de estado de un negocio, un reembolso, un pago de la tarjeta o un saldo inicial; y cuando pidan el cuadro de control de negocios, el control de comisiones, el cuadro financiero, el estado de resultados (PyG), el reparto de Simón, lo por cobrar y por pagar, la caja, la revisión de la tarjeta o la conciliación con Nelly o Elmer. También en inglés ("log an expense", "record a commission", "Dproperty ledger").
---

# Libro interno Dproperty

Un solo libro (pestaña **Libro** de una Google Sheet) donde cada fila es un hecho con dinero. Silvia registra la oficina. Sandra Herrera registra las comisiones. Claude da el formato: ellas cuentan qué pasó y Claude arma la fila, revisa lo que falta, pide confirmación y la escribe. Nelly y Elmer siguen siendo la verdad contable. Este libro sirve para controlar la operación y para explicar cada línea de su contabilidad.

Todo en español, en palabras simples, con los términos correctos: facturación neta, comisión, cuentas por cobrar, cuentas por pagar, flujo de caja. Se dice "dinero", nunca "plata".

## Quién registra qué

| Persona | Código | Registra |
|---|---|---|
| Sandra Herrera | SH | Todo lo que tiene que ver con una venta, un alquiler o una cesión: NEGOCIO, CAMBIO_NEGOCIO, FACTURA_EMITIDA, COBRO, PAGO_COMISION_INTERNA, PAGO_DIRECCION_COMERCIAL, PAGO_REFERIDO, PAGO_BROKER_EXTERNO, DEVOLUCION |
| Silvia Márquez | SM | Todo lo demás: GASTO (oficina, nómina, tarjeta, eventos, viajes, marketing, impuestos), PAGO_TARJETA, REEMBOLSO, INGRESO_OTRO, TRASPASO |
| Esteban | ES | SALDO_INICIAL y ANULACION cuando haga falta |

Hay dos Sandras: **SH, Sandra Herrera**, controla comisiones. **SZ, Sandra Zuluaga**, es vendedora. Nunca confundirlas.

Al empezar, pregunta quién habla si no está claro. Si otra persona (un vendedor) quiere registrar algo, dile que se lo pase a Silvia (gastos) o a Sandra (comisiones). Lo mismo si Silvia quiere anotar un pago de comisión, o Sandra un gasto de oficina: se puede, pero el script lo marca y hay que confirmarlo.

## Reglas que no se rompen

1. **Una fila por cada hecho.** Un cobro es una fila; el pago a cada persona es otra fila. Todas las filas de una venta llevan el mismo `negocio_id` (PROYECTO-UNIDAD, por ejemplo `NAYAMARA-804`).
2. **Nunca se edita ni se borra una fila.** Si algo está mal, se escribe una ANULACION con `vinculado_a` = id equivocado, y luego la fila correcta.
3. **Toda fila pasa por el script** `scripts/libro.py preparar`. Él pone el id, calcula las columnas derivadas, revisa obligatorios, catálogos, duplicados y reglas. No escribas una fila que el script no haya preparado.
4. **Montos en USD, sin ITBMS y siempre positivos.** El ITBMS va en `itbms`. El tipo de registro dice si el dinero entra o sale.
5. **Nunca inventes un código.** Personas, proyectos, brokers, conceptos, eventos y cuentas salen de las pestañas de catálogo de la hoja. Si algo no está, pregunta si hay que agregarlo al catálogo (eso lo decide Esteban).
6. **Datos personales:** del cliente solo el nombre. Nada de teléfono, correo ni documento.
7. **Siempre muestra la fila y pide confirmación antes de escribir.** Un "sí" de la persona es suficiente.

## Flujo para registrar

1. **Entiende lo que pasó.** Una frase puede traer varias filas: "nos pagaron el primer 50% de Nayamara 804 y ya le pagamos a Luciano" son un COBRO y un PAGO_BROKER_EXTERNO.
2. **Lee la hoja** con la herramienta de Google Sheets/Drive que tengas: la pestaña Libro y las de catálogo. Guárdalas como CSV en una carpeta de trabajo (`Libro.csv`, `Personas.csv`, `Brokers.csv`, `Proyectos.csv`, `Conceptos.csv`, `Eventos.csv`, `Cuentas.csv`, con la primera fila de encabezados). Si no hay conexión, pide que suban la hoja descargada como Excel, o trabaja sin libro (el script avisará que no puede revisar duplicados ni negocios).
3. **Arma un JSON** con lo que sabes, usando los nombres de columna de `references/columnas.md`, y ejecuta:
   ```bash
   python scripts/libro.py preparar filas.json --libro CARPETA_O_EXCEL
   ```
4. **Lee la respuesta.** `errores` bloquean: pregunta lo que falta, todo en una sola pregunta corta, con las opciones del catálogo cuando sirvan. `avisos` no bloquean: muéstralos y pide que la persona confirme, o que ponga `aprobado_por` cuando el aviso lo pida. Repite hasta que no haya errores.
5. **Muestra la fila** en una tabla corta (fecha, tipo, negocio o concepto, descripción, persona o contraparte, monto, ITBMS, medio de pago) y pregunta "¿La anoto?".
6. **Escribe.** Con la conexión: agrega la fila al final de la pestaña Libro, con los valores en el orden exacto de las columnas (el campo `tsv` de la respuesta ya viene en ese orden). Luego lee las últimas filas y confirma que quedó. Sin conexión: entrega el `tsv` en un bloque de código para pegarlo en la primera fila vacía del Libro, y un CSV con la fila si lo piden.
7. **Después de un COBRO**, el script devuelve `reparto_de_este_cobro`: dile a Sandra cuánto corresponde pagar a cada vendedor, a la dirección comercial, al referido y al broker externo. Cada pago, cuando se haga, es una fila nueva.

`references/registrar.md` tiene qué preguntar en cada tipo de registro y ejemplos de conversación. Léelo la primera vez que registres un tipo.

## Reportes

Lee la hoja como en el paso 2 y ejecuta:

```bash
python scripts/libro.py reporte NOMBRE CARPETA_O_EXCEL --desde AAAA-MM-DD --hasta AAAA-MM-DD --salida "Nombre claro.xlsx"
```

| Lo que piden | NOMBRE |
|---|---|
| Cuadro de control de negocios (Sandra) | `negocios` |
| Control de comisiones por proyecto, comisiones por pagar | `comisiones` |
| Cuadro financiero mes a mes (Silvia) | `cuadro-financiero` |
| Estado de resultados, PyG, utilidad | `pyg` |
| Reparto de Simón 45/10/10/20/15 | `simon` |
| Cuentas por cobrar y por pagar | `cobrar-pagar` |
| Flujo de caja | `caja` |
| Revisión de la tarjeta | `tarjeta` |
| Lo que falta corregir en el libro | `pendientes` |
| Todo junto | `todo` |

Entrega el Excel y resume en 3 a 5 líneas lo importante (por ejemplo, lo que se debe a cada persona o qué bolsa de Simón se pasó). Si piden un cuadro "como lo tenían", usa el reporte que corresponde: ya tiene las columnas de sus archivos de siempre. Si piden un corte que no está (por vendedor, por broker, por evento, por proyecto), lee el Libro como tabla y hazlo tú con los mismos números. `references/reportes.md` explica cada reporte y cómo se calcula.

## Cierre del mes y conciliación con Nelly y Elmer

El día 10 de cada mes, o cuando Nelly o Elmer manden su detalle:

```bash
python scripts/libro.py conciliar CARPETA_O_EXCEL contabilidad.xlsx --salida "Conciliación MES.xlsx"
```

Cruza cada línea de la contabilidad con el libro por monto y fecha (±5 días). Devuelve qué cuadra (con el motivo según el libro), qué tiene la contabilidad y el libro no (hay que preguntarle a quien gastó), y qué tiene el libro y la contabilidad no. Así se explican los pagos que Nelly ve en la tarjeta sin saber para qué fueron. El procedimiento completo está en `references/cierre-mensual.md`.

## Si algo no encaja

- **Gasto con tarjeta sin explicación todavía:** regístralo con concepto `GASTO_SIN_DETALLE` y la línea del estado en `referencia`. Hay 7 días para dar el motivo; luego se anula y se registra con su concepto.
- **Pago mayor que lo que corresponde según lo cobrado** (anticipo): el script avisa; necesita `aprobado_por`.
- **Broker por encima de su tarifa o sin factura:** necesita `aprobado_por: SR` (Simón).
- **Gasto sin comprobante:** necesita `aprobado_por: ES` (Esteban).
- **Un concepto, proyecto, broker o persona nuevos:** no lo inventes. Pide que Esteban lo agregue en la pestaña del catálogo y luego registra.
