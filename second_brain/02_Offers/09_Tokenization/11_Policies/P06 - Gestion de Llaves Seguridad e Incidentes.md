---
project: B_RealEstate
title: "P06 Gestión de Llaves, Seguridad e Incidentes"
type: policy
language: es
status: DRAFT v0.5
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, policy, security, incident-response, keys]
---

> [!WARNING] Uso interno
> **EN:** Dproperty never holds investor keys. This policy governs the **administrative keys** (multi-sig signers) of each token contract and the incident process. Final parameters agreed with the platform vendor.
> **ES:** Borrador interno.

# GESTIÓN DE LLAVES, SEGURIDAD E INCIDENTES

## 1. Llaves administrativas
- Esquema multifirma **[[3 de 5]]** por vehículo. Firmantes: Fiduciario (2), Patrocinador (1: rol Program Lead), Director independiente o abogado (1), proveedor en recuperación (1) `[A: ajustar con proveedor]`.
- Llaves en dispositivos de hardware o MPC del proveedor; nunca en computadoras personales ni en texto.
- Ninguna persona controla más de una firma. Altas y bajas de firmantes requieren resolución (T13 Formulario 6).
- Bloqueo temporal (timelock) de [[48]] horas para actualizaciones de contrato; pausas de emergencia sin timelock.

## 2. Separación de funciones
Quien solicita una acción en cadena no la aprueba (solicitante ≠ aprobador). Todas las acciones con formulario T13.

## 3. Controles diarios
Conciliación Registro ↔ Libro de Tokens (X03). Revisión de alertas del proveedor y de analítica on-chain. Verificación de que el suministro total = Participaciones emitidas.

## 4. Clasificación de incidentes
| Severidad | Ejemplos | Respuesta |
|---|---|---|
| S1 crítico | Llave comprometida, emisión no autorizada, explotación del contrato | Pausa inmediata, notificación a Fiduciario y Abogado en 1 h, a inversionistas en 24 h (salvo prohibición), a autoridades según ley |
| S2 alto | Diferencia de conciliación no explicada, caída del proveedor > 24 h | Congelar operaciones, investigar en 24 h |
| S3 medio | Pérdida de clave de un inversionista, error de datos | Procedimiento T13 Formulario 3 |
| S4 bajo | Incidencias de interfaz | Ticket con proveedor |

## 5. Procedimiento S1
1. Pausar contrato (Formulario 4). 2. Preservar evidencia (hashes, registros). 3. Convocar comité: Fiduciario, Program Lead, Oficial de Cumplimiento, Abogado, proveedor. 4. Evaluar alcance usando el Registro legal como verdad. 5. Corregir: reemisión o transferencias forzosas. 6. Auditoría posterior. 7. Reanudar con doble firma. 8. Informe a la Asamblea en [[10]] días.

## 6. Continuidad del proveedor
El contrato con la Plataforma debe garantizar exportación completa del registro y migración (T04 cláusula 8). Ensayo de exportación semestral.

## 7. Pruebas
Simulacro anual de incidente S1 en red de pruebas (ver X02 caso TC-12).
