---
project: B_RealEstate
title: "P01 Manual AML/KYC para Inversionistas y Billeteras"
type: policy
language: es
status: DRAFT v0.5 (no revisado por abogado ni por oficial de cumplimiento certificado)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, policy, aml, kyc]
---

> [!WARNING] Uso interno
> **EN:** Extends the existing Compliance Package §3.3 (`07_Legal_and_Compliance/Compliance Package.md`) to token investors and wallets. Legal references (Ley 23 de 2015, UAF, MICI supervision of non-financial obligated subjects) are `[A]` to be verified. A future VASP law may add duties to whoever holds custody. Not legal advice.
> **ES:** Borrador interno.

# MANUAL AML/KYC: PROGRAMA DE TOKENIZACIÓN

## 1. Alcance y roles
Aplica a todo inversionista, tenedor, adquirente secundario, heredero y billetera vinculada. Roles: **Oficial de Cumplimiento** (aprueba, reporta, mantiene el manual) · **Analista KYC** (revisa expedientes) · **Programa** (no aprueba su propia operación) · **Fiduciario** (control independiente).

## 2. Enfoque basado en riesgo
| Factor | Bajo | Medio | Alto |
|---|---|---|---|
| Jurisdicción | Panamá y países con regímenes equivalentes | Otros | Lista GAFI de alto riesgo o en seguimiento → **no elegible / reforzada** |
| Tipo de cliente | Persona natural asalariada | Sociedad operativa | Estructuras complejas, fundaciones, fideicomisos de terceros |
| PEP | No | Familiar o colaborador | PEP directo |
| Monto | < [[A]] | [[A]] a [[B]] | > [[B]] |
| Billetera (puntaje de analítica) | Bajo riesgo | Exposición indirecta | Exposición directa a mezcladores, mercados ilícitos, sanciones → **rechazo** |
| Origen de fondos | Documentado, bancario | Parcial | Efectivo, terceros, no documentado → **rechazo** |

## 3. Debida diligencia
**Simplificada:** no aplica en este programa.
**Estándar:** identidad con verificación documental y biométrica (proveedor KYC), comprobante de domicilio (≤ 3 meses), cribado de sanciones (ONU, OFAC, UE, listas locales) y PEP, declaración de origen de fondos, análisis de billetera, cuenta bancaria a nombre del inversionista.
**Reforzada:** PEP, riesgo alto o monto > [[B]]: soporte documental de origen de fondos y patrimonio, aprobación del Oficial de Cumplimiento, revisión cada 12 meses.
**Personas jurídicas:** documentos constitutivos, registro de accionistas, beneficiarios finales ≥ [[10]] %, representantes, KYC de cada beneficiario final y representante.

## 4. Reglas de pago
Solo transferencias desde cuenta bancaria a nombre del inversionista hacia la cuenta del vehículo. **Sin efectivo. Sin pagos de terceros.** [[Stablecoins: solo si el abogado lo autoriza, desde billetera verificada y con análisis previo.]]

## 5. Monitoreo continuo
Cribado de sanciones de todos los tenedores: mensual y ante cada actualización de listas. Re-análisis de billeteras en cada transferencia y trimestralmente. Actualización de KYC: riesgo bajo 36 meses, medio 24, alto 12. Alertas: cambios súbitos de titular, transferencias inusuales, coincidencias en listas, medios adversos.

## 6. Transferencias secundarias
Todo adquirente pasa KYC completo antes de ser incluido en la lista blanca. Las transferencias entre tenedores se monitorean por precio anómalo y patrones circulares. Preparación para la "regla de viaje" (travel rule) cuando la ley aplique.

## 7. Reporte
Operaciones sospechosas: escalamiento interno en 24 h; el Oficial de Cumplimiento decide y reporta a la UAF en el plazo legal `[A]` mediante el formulario aplicable. **Prohibido informar al cliente (tipping-off).** Congelamiento según T13 Formulario 3 cuando la ley lo exija.

## 8. Conservación
Expedientes, resultados de cribado y evidencias: mínimo [[5]] años desde el fin de la relación `[A]`. En sistemas con control de acceso; nunca en la cadena de bloques.

## 9. Capacitación
Inducción para todo rol que interactúe con inversionistas; actualización anual; módulo específico sobre activos digitales (puede alojarse en Building Blocks).

## 10. Auditoría
Revisión independiente anual del programa AML del vehículo. Hallazgos registrados en BluePrint con plan de acción.

## Anexo: lista de verificación del expediente
☐ Documento de identidad verificado · ☐ biometría · ☐ domicilio · ☐ sanciones/PEP · ☐ origen de fondos · ☐ cuenta bancaria propia · ☐ billetera analizada · ☐ T08 completo con prueba de comprensión aprobada · ☐ T07 aceptado · ☐ T11 aceptado · ☐ calificación de riesgo · ☐ aprobación (rol y fecha).
