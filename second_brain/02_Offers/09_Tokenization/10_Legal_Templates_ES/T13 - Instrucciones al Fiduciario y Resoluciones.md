---
project: B_RealEstate
title: "T13 Instrucciones al Fiduciario y Resoluciones (emisión, distribución, transferencia forzosa)"
type: legal_template
language: es
status: DRAFT v0.5 (no revisado por abogado)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, template, resolutions, operations]
---

> [!WARNING] Uso interno
> **EN:** Standard instruction forms for every on-chain action. Each one requires maker + checker signatures and is the **evidence document** BluePrint requires (X05). Not legal advice.
> **ES:** Borrador interno.

# FORMULARIOS DE INSTRUCCIÓN Y RESOLUCIÓN

Encabezado común: Vehículo [[ ]] · N° de instrucción [[AAAA-NNN]] · Fecha · Solicitante (rol) · Aprobador (rol, distinto del solicitante) · Referencia de evidencia.

## Formulario 1. Cierre de colocación y emisión
1. Período de suscripción cerrado el [[FECHA]]. Monto recibido [[ ]]. Monto mínimo [[ ]]: ☐ alcanzado ☐ no alcanzado (→ Formulario 5).
2. Lista de suscriptores aceptados (Anexo: nombre, documento, Participaciones, billetera, referencia de pago, estado KYC = aprobado).
3. Conciliación: suma de Participaciones = suma de aportes / precio. ☐ OK
4. Se instruye a la Plataforma emitir [[N°]] Tokens según el Anexo y se inscribe a los suscriptores en el Registro.
5. Verificación posterior: Libro de Tokens = Registro. ☐ OK · Hash de transacción [[ ]].

## Formulario 2. Distribución
1. Período: [[ ]]. Ingresos [[ ]], gastos [[ ]], reservas [[ ]], honorarios [[ ]] (con comprobantes). Neto distribuible [[ ]].
2. Fecha de registro [[ ]]; captura del Libro de Tokens conciliada ☐.
3. Distribución por Participación [[ ]]; retenciones [[ ]].
4. Se instruye al banco el pago según Anexo (tenedor, cuenta verificada, bruto, retención, neto).
5. Evidencia: extracto bancario de pagos ☐.

## Formulario 3. Transferencia forzosa / congelamiento / recuperación
1. Causa: ☐ orden judicial ☐ sanciones ☐ pérdida de clave ☐ sucesión ☐ error ☐ otro.
2. Documentación de soporte (Anexo).
3. Acción: ☐ congelar dirección ☐ transferir [[N°]] Tokens de [[dirección]] a [[dirección]] ☐ reemitir.
4. Verificación de identidad del beneficiario receptor ☐.
5. Notificación al afectado ☐ enviada ☐ no procede (motivo legal).

## Formulario 4. Pausa de emergencia
Motivo (incidente de seguridad, error, orden de autoridad) · hora de pausa · plan de reanudación · aprobación de reanudación (doble firma).

## Formulario 5. Devolución por no alcanzar monto mínimo
Lista de aportes a devolver a cuentas de origen; confirmación de que no se emitieron Tokens.

## Formulario 6. Resolución de Asamblea
Asunto · convocatoria (fecha y medio) · quórum · votos a favor, en contra, abstenciones (por Participaciones, con captura conciliada) · decisión · firma del secretario o del fiduciario.

## Formulario 7. Liquidación y quema
Venta del Inmueble · distribución final · instrucción de quemar todos los Tokens · cierre del Registro · cierre de cuentas.
