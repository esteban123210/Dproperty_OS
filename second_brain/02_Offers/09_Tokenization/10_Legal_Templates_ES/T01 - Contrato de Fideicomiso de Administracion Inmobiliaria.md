---
project: B_RealEstate
title: "T01 Contrato de Fideicomiso de Administración Inmobiliaria (vehículo preferido)"
type: legal_template
language: es
status: DRAFT v0.5 (no revisado por abogado)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, template, fideicomiso, legal]
---

> [!WARNING] Uso interno
> **EN:** Internal working draft. Not legal advice. Not reviewed by Panamanian counsel. Statutory references are assumptions to verify. Variables appear as `[[CORCHETES]]`. Clauses marked `[LAW-DEPENDENT]` must be rewritten against the final law.
> **ES:** Borrador interno. No constituye asesoría legal. Debe ser revisado y adaptado por abogado idóneo en Panamá y por la fiduciaria antes de cualquier uso.

# CONTRATO DE FIDEICOMISO DE ADMINISTRACIÓN INMOBILIARIA
## "FIDEICOMISO [[NOMBRE DEL INMUEBLE]]"

Entre los suscritos:

**[[NOMBRE DE LA SOCIEDAD PATROCINADORA]]**, sociedad anónima inscrita en el Registro Público de Panamá a Folio [[N°]], representada por [[CARGO DEL REPRESENTANTE]], en adelante **EL FIDEICOMITENTE** o **EL PATROCINADOR**; y

**[[NOMBRE DE LA FIDUCIARIA]]**, sociedad con licencia fiduciaria otorgada por la Superintendencia de Bancos de Panamá mediante Resolución [[N°]], representada por [[CARGO]], en adelante **EL FIDUCIARIO**;

convienen en celebrar el presente Contrato de Fideicomiso (el "Contrato"), sujeto a la Ley 1 de 5 de enero de 1984, modificada por la Ley 21 de 10 de mayo de 2017 `[A: verificar]`, y a las siguientes cláusulas:

### PRIMERA. Definiciones
Para efectos de este Contrato:
1. **Inmueble:** la finca inscrita en el Registro Público a Folio Real [[N°]], Código de Ubicación [[N°]], ubicada en [[DIRECCIÓN]], con todas sus mejoras, anexos y contratos de arrendamiento vigentes.
2. **Bienes Fideicomitidos:** el Inmueble, los aportes en dinero de los Beneficiarios, los cánones de arrendamiento, reservas, indemnizaciones de seguros y cualquier otro bien que ingrese al Fideicomiso.
3. **Participación Fiduciaria:** cada una de las [[NÚMERO TOTAL]] participaciones iguales en que se dividen los derechos económicos del Fideicomiso.
4. **Token:** representación digital de una (1) Participación Fiduciaria, emitida en la Red mediante el Contrato Inteligente, que sirve como mecanismo de registro y transferencia, sin constituir título independiente sobre el Inmueble.
5. **Registro de Beneficiarios:** libro oficial llevado por EL FIDUCIARIO en el que constan los Beneficiarios y sus Participaciones. **Prevalece sobre el Libro de Tokens.**
6. **Libro de Tokens:** el registro de tenencias de Tokens en la Red.
7. **Red:** la cadena de bloques [[NOMBRE DE LA RED]].
8. **Contrato Inteligente:** el programa con dirección [[DIRECCIÓN DEL CONTRATO]], auditado por [[AUDITOR]], que implementa las reglas de transferencia.
9. **Plataforma:** el proveedor tecnológico [[NOMBRE DEL PROVEEDOR]].
10. **Inversionista Elegible:** persona que ha superado la verificación de identidad, debida diligencia y criterios de elegibilidad establecidos en el Memorando de Oferta y en el Manual AML/KYC.
11. **Asamblea de Beneficiarios:** órgano integrado por los Beneficiarios conforme a la cláusula DÉCIMA.

### SEGUNDA. Constitución y objeto
EL FIDEICOMITENTE constituye el Fideicomiso, de carácter irrevocable, con el objeto de:
a) adquirir, mantener, administrar y arrendar el Inmueble;
b) recibir los aportes de los Beneficiarios y emitir a su favor las Participaciones Fiduciarias;
c) distribuir a los Beneficiarios los flujos netos, conforme a la Política de Distribuciones;
d) vender el Inmueble cuando lo decida la Asamblea de Beneficiarios y distribuir el producto neto; y
e) llevar el Registro de Beneficiarios y conciliarlo con el Libro de Tokens.

### TERCERA. Patrimonio separado
Los Bienes Fideicomitidos constituyen un patrimonio separado de los bienes de EL FIDUCIARIO, de EL FIDEICOMITENTE y de los Beneficiarios, y no responden por obligaciones de estos, salvo las del propio Fideicomiso.

### CUARTA. Beneficiarios
Son Beneficiarios las personas inscritas en el Registro de Beneficiarios como titulares de Participaciones Fiduciarias. Solo podrán ser Beneficiarios los Inversionistas Elegibles. EL PATROCINADOR suscribirá como mínimo [[PORCENTAJE DE COINVERSIÓN]] % de las Participaciones y las mantendrá durante [[PLAZO]] meses.

### QUINTA. Aporte del Inmueble y condición suspensiva
5.1 La adquisición del Inmueble por el Fideicomiso queda sujeta a que se alcance el Monto Mínimo de Colocación de [[MONTO MÍNIMO]] dentro del Período de Suscripción.
5.2 Si no se alcanza, EL FIDUCIARIO devolverá íntegramente los aportes recibidos, sin intereses ni deducciones, dentro de [[N°]] días hábiles.
5.3 La transmisión del Inmueble se formalizará mediante escritura pública inscrita en el Registro Público a nombre de EL FIDUCIARIO, en su calidad de fiduciario del Fideicomiso.

### SEXTA. Emisión y representación digital `[LAW-DEPENDENT]`
6.1 Por cada Participación Fiduciaria suscrita y pagada, EL FIDUCIARIO instruirá a la Plataforma la emisión de un (1) Token a la billetera asignada al Beneficiario.
6.2 El Token tiene carácter representativo. La titularidad legal de la Participación consta en el Registro de Beneficiarios.
6.3 Si existiera discrepancia entre el Registro de Beneficiarios y el Libro de Tokens, prevalecerá el Registro y EL FIDUCIARIO ordenará la corrección del Libro de Tokens.
6.4 Si la ley vigente reconociera efectos jurídicos al registro en tecnología de registro distribuido, las partes adecuarán esta cláusula mediante adenda, sin afectar los derechos económicos de los Beneficiarios.

### SÉPTIMA. Transferencias
7.1 Las Participaciones solo podrán transferirse a Inversionistas Elegibles previamente autorizados en el registro de identidad de la Plataforma.
7.2 Período de restricción inicial (lock-up): [[N°]] meses desde la emisión.
7.3 Toda transferencia surte efecto frente al Fideicomiso desde su inscripción en el Registro de Beneficiarios.
7.4 Cualquier transferencia a una billetera no autorizada será bloqueada por el Contrato Inteligente.

### OCTAVA. Transferencia forzosa, congelamiento y recuperación
EL FIDUCIARIO, con autorización de dos firmas (esquema de doble control), podrá ordenar a la Plataforma congelar, reasignar o reemitir Tokens en los siguientes casos:
a) orden judicial o de autoridad competente;
b) coincidencia confirmada en listas de sanciones o resultado adverso de debida diligencia;
c) pérdida de acceso a la billetera acreditada por el Beneficiario;
d) sucesión por causa de muerte o disolución de persona jurídica;
e) error material de registro.
Toda actuación quedará documentada y será informada al Beneficiario afectado, salvo prohibición legal.

### NOVENA. Obligaciones de EL FIDUCIARIO
a) Mantener el Inmueble a su nombre como fiduciario y custodiar la documentación;
b) abrir y administrar la Cuenta del Fideicomiso en [[BANCO]]; ningún fondo transitará por cuentas de EL PATROCINADOR;
c) contratar al Administrador de la Propiedad aprobado y supervisar su desempeño;
d) ejecutar las distribuciones conforme a la Política de Distribuciones;
e) llevar el Registro de Beneficiarios y conciliarlo diariamente con el Libro de Tokens;
f) contratar auditoría anual de estados financieros y avalúo independiente anual;
g) rendir informes trimestrales y anuales a los Beneficiarios;
h) cumplir las normas de prevención de blanqueo de capitales aplicables.

### DÉCIMA. Asamblea de Beneficiarios
10.1 Requieren aprobación de Beneficiarios que representen más de [[PORCENTAJE]] % de las Participaciones: la venta del Inmueble; endeudamiento superior a [[PORCENTAJE]] % del valor de avalúo; sustitución del Administrador o de EL PATROCINADOR; modificación de este Contrato que afecte derechos económicos; liquidación anticipada.
10.2 La convocatoria y votación podrán realizarse por medios electrónicos, incluida la Plataforma, quedando el acta en el registro de EL FIDUCIARIO.
10.3 EL PATROCINADOR no votará en asuntos en que tenga conflicto de interés.

### UNDÉCIMA. Distribuciones (cascada)
Los ingresos netos se aplicarán en este orden: (1) impuestos, tasas y gastos operativos del Inmueble; (2) honorarios de EL FIDUCIARIO; (3) reserva de mantenimiento y vacancia equivalente a [[N°]] meses de gastos; (4) honorario de administración; (5) distribución a Beneficiarios a prorrata, en fecha de registro, por transferencia bancaria en dólares [[o el medio que autorice la ley]]; (6) participación de desempeño de EL PATROCINADOR, si la hubiere, conforme al Memorando de Oferta.

### DUODÉCIMA. Honorarios
Los honorarios de EL FIDUCIARIO, EL PATROCINADOR y el Administrador constan en el Anexo B y en el Memorando de Oferta. Ningún otro cargo podrá imputarse al Fideicomiso sin aprobación de la Asamblea.

### DECIMOTERCERA. Duración y terminación
El Fideicomiso durará hasta la venta del Inmueble y la distribución final, con un plazo máximo de [[N°]] años, prorrogable por la Asamblea. A la terminación, los Tokens serán cancelados (quemados) y el Registro cerrado.

### DECIMOCUARTA. Información y confidencialidad
Los Beneficiarios tienen derecho a informes trimestrales, estados financieros auditados anuales, avalúo anual y acceso a actas. Los datos personales se tratarán conforme al Aviso de Privacidad (T11) y a la Ley 81 de 2019 `[A: verificar]`.

### DECIMOQUINTA. Cambio normativo `[LAW-DEPENDENT]`
Si una ley o reglamentación posterior exigiere modificar la estructura, el registro, la plataforma o los intermediarios, EL FIDUCIARIO podrá adoptar los ajustes necesarios para cumplirla, siempre que no se reduzcan los derechos económicos de los Beneficiarios, notificando con [[N°]] días de anticipación.

### DECIMOQUINTA BIS. Variante paraguas con compartimentos `[R: sujeto a opinión legal, C01 pregunta 11]`
Si se adopta la estructura paraguas: (a) el Fideicomiso se divide en Compartimentos, uno por inmueble, cada uno con su propio Anexo A, Registro de Beneficiarios, cuenta bancaria, Token y Asamblea; (b) los bienes, ingresos y obligaciones de cada Compartimento son separados y no responden por los de otro; (c) los costos comunes (honorarios del fiduciario, plataforma, auditoría) se asignan a prorrata del valor de avalúo de cada Compartimento; (d) los Beneficiarios de un Compartimento solo votan en asuntos de su Compartimento, salvo reformas a este Contrato que afecten a todos.

### DECIMOSEXTA. Ley aplicable y solución de controversias
Este Contrato se rige por las leyes de la República de Panamá. Toda controversia se resolverá mediante arbitraje de derecho administrado por [[CENTRO DE ARBITRAJE, p. ej. CeCAP]], en la ciudad de Panamá, en idioma español.

### DECIMOSÉPTIMA. Agente residente y domicilio
[[Datos de domicilio, agente residente y notificaciones]].

**Anexos:** A. Descripción del Inmueble y certificados registrales · B. Tabla de honorarios · C. Parámetros del Token (ver X01) · D. Política de Distribuciones (P02) · E. Política de Valoración (P03) · F. Manual AML/KYC (P01).

Firmado en la ciudad de Panamá, a los [[DÍA]] días de [[MES]] de [[AÑO]].

EL FIDEICOMITENTE ______________________  EL FIDUCIARIO ______________________
