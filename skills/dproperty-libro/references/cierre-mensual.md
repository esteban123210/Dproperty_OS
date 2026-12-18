# Cierre del mes (día 10)

El objetivo: que el libro y la contabilidad de Nelly y Elmer digan lo mismo, y que cada diferencia tenga una explicación escrita.

## Pasos

1. **Silvia carga el estado de la tarjeta** del mes, línea por línea (ver `registrar.md`). Las líneas sin motivo van como GASTO_SIN_DETALLE, y Silvia le pregunta a quien usó la tarjeta.
2. **Sandra revisa los cobros y pagos** del mes contra el banco. Corre `comisiones` y mira la pestaña Por pagar.
3. **Reporte `pendientes`:** se corrige lo que se pueda (anular y volver a registrar).
4. **Conciliación:** se pide a Nelly el mayor de gastos del mes y a Elmer los ingresos y comisiones del mes (Excel o CSV con fecha, monto y comentario). Luego:
   ```bash
   python scripts/libro.py conciliar LIBRO contabilidad.xlsx --salida "Conciliación AAAA-MM.xlsx" --dias 5
   ```
   - **Cuadra:** la contabilidad tiene la línea y el libro dice para qué fue. Se le puede mandar a Nelly para que ponga el motivo en su mayor.
   - **Solo en contabilidad:** algo pagado que nadie registró. Si el script sugiere una fila con el mismo monto en otra fecha, revisar. Si no, preguntarle a quien gastó y registrarlo.
   - **Solo en el libro:** algo registrado que la contabilidad no tiene (todavía no llega, otro monto o con ITBMS distinto). Se aclara con Nelly o Elmer.
5. **Marca lo conciliado.** No se edita la fila: en el reporte queda la evidencia. Si hace falta dejar constancia en el libro, se agrega una fila ANULACION + fila correcta, o una nota en la siguiente fila relacionada.
6. **Esteban recibe tres archivos:** `todo` (todos los reportes), la conciliación y los pendientes, con un resumen de 5 líneas: utilidad del mes, reparto de Simón, lo que se debe, gasto sin detalle y diferencias con la contabilidad.

## Al final del año
El `pyg` en base facturada se compara con el estado de resultados de Elmer, y el `simon` en base cobrada con el cierre del año. Las diferencias que queden se explican con las conciliaciones de cada mes.
