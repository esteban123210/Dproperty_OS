---
project: B_RealEstate
title: "T08 Cuestionario de Elegibilidad y Perfil del Inversionista"
type: legal_template
language: es
status: DRAFT v0.5 (no revisado por abogado)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, template, eligibility, kyc]
---

> [!WARNING] Uso interno
> **EN:** Thresholds are `[LAW-DEPENDENT]` and must mirror the exemption or regime counsel confirms. Implemented as the portal onboarding form; answers map to BlankCRM fields (see X04). Not legal advice.
> **ES:** Borrador interno.

# CUESTIONARIO DE ELEGIBILIDAD Y PERFIL DEL INVERSIONISTA

## Parte A. Identificación
Persona natural: nombre, fecha de nacimiento, nacionalidad(es), documento, dirección, residencia fiscal, ocupación, empleador, correo, teléfono.
Persona jurídica: razón social, jurisdicción, RUC o equivalente, dirección, actividad, **beneficiarios finales (≥ [[10]] %)** con su identificación, representantes autorizados.

## Parte B. Jurisdicción
1. ¿Es usted ciudadano, residente o persona jurídica de los Estados Unidos? ☐ Sí ☐ No (Sí = no elegible `[A]`)
2. ¿Reside en alguna jurisdicción del Anexo de Jurisdicciones excluidas? ☐ Sí ☐ No (Sí = no elegible)

## Parte C. Persona expuesta políticamente
3. ¿Es usted, un familiar cercano o un colaborador estrecho una PEP? ☐ Sí ☐ No. Si Sí: cargo, país, fechas. (Sí = debida diligencia reforzada, aprobación de cumplimiento)

## Parte D. Origen de fondos y patrimonio
4. Origen de los fondos para esta inversión: ☐ salario ☐ negocio ☐ venta de bien ☐ herencia ☐ inversiones ☐ otro: ___
5. Patrimonio aproximado: ☐ < [[A]] ☐ [[A]] a [[B]] ☐ > [[B]]
6. Documentación de soporte (obligatoria si la inversión supera [[MONTO]]).
7. ¿Los fondos provendrán de una cuenta bancaria a su nombre? ☐ Sí ☐ No (No = no se acepta)

## Parte E. Criterios de elegibilidad `[LAW-DEPENDENT]`
8. ¿Califica como **inversionista calificado/institucional** según [[criterio legal confirmado por el abogado]]? ☐ Sí ☐ No. Evidencia: [[estados de cuenta / certificación]].
9. Monto que desea invertir: [[ ]]. ¿Representa más del [[10]] % de su patrimonio líquido? ☐ Sí ☐ No (Sí = advertencia reforzada)

## Parte F. Experiencia y comprensión
10. ¿Ha invertido antes en bienes raíces? ☐ Sí ☐ No
11. ¿Ha usado antes activos digitales o billeteras? ☐ Sí ☐ No
12. Prueba de comprensión (respuestas correctas obligatorias para continuar):
   a) ¿El Token le da título de propiedad directa del inmueble? (Correcta: No)
   b) ¿Puede vender su inversión en cualquier momento? (Correcta: No necesariamente)
   c) ¿Puede perder todo su capital? (Correcta: Sí)

## Parte G. Billetera
13. ☐ Billetera custodiada por [[CUSTODIO]] (por defecto) ☐ Billetera propia [[si se permite]]: dirección ___ (será analizada).

## Parte H. Declaraciones y firma
Declaro que la información es veraz y completa, que la actualizaré ante cualquier cambio y que autorizo su verificación.
Firma ______ Fecha ______

## Resultado (uso interno)
Elegible ☐ · Elegible con debida diligencia reforzada ☐ · No elegible ☐ · Revisor (rol): Oficial de Cumplimiento · Fecha · Referencia de expediente.
