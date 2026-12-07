---
project: B_RealEstate
title: "T04 Términos y Condiciones del Token"
type: legal_template
language: es
status: DRAFT v0.5 (no revisado por abogado)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, template, token-terms]
---

> [!WARNING] Uso interno
> **EN:** Heavily `[LAW-DEPENDENT]`. Not legal advice. Technical values come from the token configuration spec (X01).
> **ES:** Borrador interno. No constituye asesoría legal.

# TÉRMINOS Y CONDICIONES DEL TOKEN [[SÍMBOLO]]

### 1. Qué es el Token
El Token [[SÍMBOLO]] es la representación digital de una (1) [[Participación Fiduciaria / Acción Clase A]] del Vehículo [[NOMBRE]]. **El Token no otorga título de propiedad sobre el Inmueble**, ni constituye un crédito contra [[NOMBRE DEL PATROCINADOR]], la Plataforma o el custodio. Los derechos del tenedor son exclusivamente los que otorga el documento constitutivo del Vehículo y el Acuerdo de Inversionistas.

### 2. Datos técnicos
| Elemento | Valor |
|---|---|
| Red | [[RED]] |
| Estándar | [[ERC-3643 o equivalente con identidad en cadena]] |
| Dirección del contrato | [[DIRECCIÓN]] |
| Suministro total | [[N°]] (igual al número de Participaciones) |
| Decimales | 0 |
| Auditoría | [[AUDITOR]], informe de [[FECHA]] |
| Claves de administración | Multifirma [[M-de-N]] controlada por [[FIDUCIARIO / JUNTA]], con bloqueo temporal de [[HORAS]] para actualizaciones |

### 3. Elegibilidad y lista blanca
Solo billeteras vinculadas a una identidad verificada y elegible pueden recibir Tokens. Cualquier intento de transferencia a una billetera no elegible será rechazado por el contrato.

### 4. Custodia
4.1 Opción por defecto: billetera custodiada por [[CUSTODIO]].
4.2 Autocustodia: [[permitida / no permitida]] `[LAW-DEPENDENT]`. Si se permite, el tenedor es el único responsable de sus claves; la recuperación se rige por el procedimiento de transferencia forzosa.

### 5. Funciones de control
El Vehículo puede: pausar el contrato; congelar direcciones; ejecutar transferencias forzosas y recuperaciones; emitir y quemar Tokens para reflejar suscripciones, rescates o la liquidación. Cada acción requiere doble aprobación y queda registrada.

### 6. Distribuciones
Se pagan en dólares por transferencia bancaria a la cuenta verificada del tenedor `[o en el medio que la ley autorice]`. La fecha de registro se determina por una captura (snapshot) del Libro de Tokens conciliado con el registro legal.

### 7. Riesgos tecnológicos
Errores del contrato inteligente, bifurcaciones o caídas de la Red, pérdida de claves, ataques, cambios de comisiones de red, obsolescencia del proveedor. Ver T07.

### 8. Migración
El Vehículo puede migrar el Token a otra red o plataforma, preservando el registro legal y sin reducir derechos económicos, con aviso de [[N°]] días. `[LAW-DEPENDENT]`

### 9. Mercado secundario
No existe mercado secundario garantizado. Cualquier negociación solo será posible en un centro de negociación autorizado, si y cuando la ley lo permita. `[LAW-DEPENDENT]`

### 10. Cambio normativo
El Vehículo puede modificar estos Términos para cumplir nueva normativa sin consentimiento de los tenedores, siempre que no reduzca sus derechos económicos.

### 11. Ley y arbitraje
Leyes de Panamá; arbitraje en [[CENTRO]].
