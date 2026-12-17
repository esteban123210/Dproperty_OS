---
type: reference
area: finanzas
updated: 2026-12-17
---

# Metodología y fuentes

Volver a [[Presupuesto 2027 - Indice]].

## Fuentes
| Fuente | Quién | Qué se usa |
|---|---|---|
| Libros de ingresos y comisiones | Elmer | Ingresos, brokers externos, comisiones internas, cartera por cobrar |
| Mayor de gastos | Nelly | 1,732 líneas clasificadas por línea de gasto y propósito |
| Archivo de ventas oficial | Sandra | Ventas firmadas, caídas, vendedor, broker, GMV |
| Control de comisiones | Sandra | Fechas de firma, del 10% y de pagos; saldo por cobrar |

## Reglas de cálculo
- Gasto 2026 anualizado con factor 365/349.
- Se excluyen del análisis mensual los asientos de provisión y reverso de Copa.
- Facturación neta = ingresos − brokers externos.
- Una venta compartida cuenta como media venta para cada vendedor.

## Privacidad (no va a git ni a esta bóveda)
- Archivos de ventas, comisiones y mayor originales (datos de clientes).
- Salidas línea por línea: "Radiografía financiera", "Desglose mayor Nelly", "Pagos sin explicar".
- "Análisis financiero" (presupuesto personal) queda fuera del todo.
- Los contactos viven en GoHighLevel, no aquí.

## Herramientas
Los modelos se generan con scripts de Python (Excel con openpyxl y recálculo, PDF desde HTML
con Playwright, gráficos con matplotlib). Los scripts leen los archivos privados, por eso no
están en el repositorio.
