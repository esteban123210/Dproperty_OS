---
type: analysis
area: finanzas
updated: 2026-12-17
---

# Estadística: hipótesis y resultados

Volver a [[Presupuesto 2027 - Indice]].

| # | Pregunta | Resultado | Lectura |
|---|---|---|---|
| H1 | ¿Más gasto comercial trae más ventas el mismo mes? | r = 0.02, p = 0.96 | No se ve relación. Con 11 meses la prueba solo tiene 34% de poder para r = 0.5 |
| H2 | ¿Las ventas firmadas anticipan la facturación? | rezago 0: r = 0.42 (p = 0.043); rezago 4: r = 0.43 (p = 0.057) | Relación moderada |
| H3 | ¿El gasto sin detalle se ve "normal" (Benford)? | MAD 0.023, χ² p = 0.21; 8% de probabilidad simulada con n = 201; montos repetidos 25.6% vs 47.9% | No prueba nada irregular; señal de poca disciplina de registro |
| H4 | ¿Dependemos de pocos? (HHI) | Constructoras 2,301 → 912; brokers 2,335 → 1,491; internos 3,550 → 2,560 | La concentración bajó en todo |
| H5 | ¿Bajaron las caídas? | 26.0% (n = 235) → 10.3% (n = 310). Con broker externo 13.2% vs directo 22.4%; χ² entre brokers p = 0.26 | Mejora clara |
| H6 | ¿Los ingresos son estacionales? | 2025 trimestres 30/46/48/50; 2026 123/31/107/16; dispersión 22.3; T4 p = 4e-16 | Muy irregulares, depende de los cobros |
| H7 | ¿Qué tan seguro es el 2027? (Monte Carlo) | P5 101,994; mediana 343,187; P95 637,709; pérdida 0.9%; meta 62.8% | Lo que más mueve el resultado son las ventas nuevas (corr. 0.73) |

Pendiente para los documentos: un bloque por hipótesis en el mismo orden
(Pregunta → Respuesta → gráfico → detalle técnico). Los colores actuales se mantienen.
