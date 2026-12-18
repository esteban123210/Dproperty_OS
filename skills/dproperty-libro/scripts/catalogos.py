"""Catálogos por defecto del Libro Dproperty.

La verdad en uso es la pestaña de cada catálogo dentro de la Google Sheet.
Este archivo solo sirve para crear la plantilla y para trabajar cuando la hoja
no se puede leer. Lo marcado "POR CONFIRMAR" lo completa Esteban.
"""

PERSONAS = [
    # codigo, nombre, rol, area, recibe_comision, nota
    ("SH", "Sandra Herrera", "Control de comisiones", "COMISIONES", "NO", "Registra todo lo de comisiones"),
    ("SM", "Silvia Márquez", "Administración Panamá", "OFICINA", "NO", "Registra todo lo de oficina"),
    ("ES", "Esteban", "Dirección", "AMBAS", "NO", "Aprueba excepciones de gasto"),
    ("SR", "Simón", "Socio", "AMBAS", "NO", "Aprueba excepciones de tarifa de broker"),
    ("LAL", "Luz Adriana Lopera", "Dirección comercial y ventas", "COMISIONES", "SI", "Cobra comisión de vendedora y de dirección comercial"),
    ("FP", "Fernando Perdomo", "Vendedor", "COMISIONES", "SI", ""),
    ("EG", "Ernesto González", "Vendedor", "COMISIONES", "SI", ""),
    ("JDH", "Juan Diego Herrera", "Vendedor", "COMISIONES", "SI", ""),
    ("JCB", "Jean Carlos Barrios", "Vendedor", "COMISIONES", "SI", ""),
    ("JM", "Julián Murcia", "Vendedor", "COMISIONES", "SI", ""),
    ("MZ", "Martín Zuluaga", "Vendedor", "COMISIONES", "SI", ""),
    ("SZ", "Sandra Zuluaga", "Vendedora (alquileres)", "COMISIONES", "SI", "No confundir con Sandra Herrera (SH)"),
    ("MIV", "María Isabel Velásquez", "Equipo de apoyo", "OFICINA", "NO", "Caja menuda"),
    ("GR", "Gustavo Rojas", "Equipo de apoyo", "OFICINA", "NO", "Caja menuda"),
    ("GM", "Geilin Montalván", "Equipo de apoyo", "OFICINA", "NO", ""),
    ("VU", "Valentina Urrego", "Equipo de apoyo", "OFICINA", "NO", ""),
    ("LA", "Luz Abril", "Socia", "AMBAS", "NO", "POR CONFIRMAR: aparece como broker externo en algunos negocios"),
    ("DA", "Diego Apraez", "Socio", "AMBAS", "NO", "POR CONFIRMAR: ¿socio o broker? Silvia lo registra como broker, Elmer como comisión interna"),
]

BROKERS = [
    # codigo, nombre, empresa, tarifa_acordada (fracción del precio), tarifa_confirmada, factura_obligatoria, nota
    ("INV", "Invierte en Inmuebles", "Jaime Jaramillo", 0.025, "SI", "SI", "Desde 2026 cobra 2,5% (antes 2%)"),
    ("JL", "Juan Londoño", "", 0.025, "NO", "SI", "No se registra pago sin cuenta y factura. Saldo por pagar al 31/12/2026 en SALDO_INICIAL"),
    ("JS", "Juana Solórzano", "", 0.025, "NO", "SI", "En algunos negocios 1%"),
    ("LUC", "Luciano Ángel", "", 0.025, "NO", "SI", ""),
    ("DA", "Diego Apraez", "Socio", 0.025, "NO", "SI", "POR CONFIRMAR: ¿socio o broker?"),
    ("LA", "Luz Abril", "Socia", 0.025, "NO", "SI", "POR CONFIRMAR"),
    ("YB", "Yaneth Barbosa", "", 0.025, "NO", "SI", ""),
    ("CB", "Camilo Bermúdez", "", 0.025, "NO", "SI", ""),
    ("CZ", "Camilo Zuluaga", "", 0.025, "NO", "SI", "Aparece sobre todo como referido"),
    ("FA", "Francy Arias", "", 0.025, "NO", "SI", ""),
    ("REN", "Réntalo", "Carlos Réntalo / Jorge Facundo", 0.025, "NO", "SI", ""),
    ("MO", "Mónica de Obarrio", "", 0.025, "NO", "SI", ""),
    ("JDR", "Juan Diego Restrepo", "", 0.025, "NO", "SI", ""),
    ("AV", "Alexandra Vélez", "", 0.025, "NO", "SI", ""),
    ("MB", "Martín Bracamonte", "", 0.025, "NO", "SI", ""),
    ("AT", "Alejandro Toro", "", 0.005, "NO", "SI", "En Gesti 0,5%"),
    ("HC", "Héctor Cortés", "", 0.025, "NO", "SI", ""),
    ("NINGUNO", "Sin broker externo", "", 0.0, "SI", "NO", "Venta directa"),
]

PROYECTOS = [
    # codigo, nombre, desarrollador, nota
    ("NAYAMARA", "Nayamara", "The Velopers", ""),
    ("BIOMA", "Bioma", "The Velopers", ""),
    ("CAVAROSA", "Cavarosa", "The Velopers", ""),
    ("DOVLE", "Dovle", "The Velopers", "También alquileres y cesiones"),
    ("DOVLESELVA", "Dovle Selva", "The Velopers", ""),
    ("SANFRANCISCO", "Proyecto San Francisco / San Francisco 74", "The Velopers", ""),
    ("BOREAL", "Boreal", "GK Properties", ""),
    ("GESTI65", "Gesti 65", "Sartoriale", ""),
    ("GESTI66", "Gesti 66", "Sartoriale", ""),
    ("GESTI68", "Gesti 68", "Sartoriale", ""),
    ("MOVA", "Mova", "Pacific Developers", "Comisión 2% o 2,5% según torre"),
    ("SKYPARC2", "Skyparc 2", "Urbania", ""),
    ("SKYPARC4", "Skyparc 4", "Urbania", ""),
    ("TR33", "TR33", "Urbania", ""),
    ("CDE2", "Costa del Este 2", "POR CONFIRMAR", ""),
    ("EBANO", "Ébano", "POR CONFIRMAR", ""),
    ("PLAYAESCONDIDA", "Playa Escondida", "Playa Escondida Resort", "Facturas con ITBMS y retención"),
    ("CELESTE", "Celeste", "Grupo Valor", ""),
    ("THEWOODS", "The Woods", "Grupo Valor", ""),
    ("LAMAISON", "La Maison", "Santa María Premium", ""),
    ("ETEREA", "Etérea", "AZ Developers", ""),
    ("ALTAIR", "Altair", "POR CONFIRMAR", ""),
    ("NEXT", "Next", "POR CONFIRMAR", ""),
    ("XTOWER", "Xtower", "POR CONFIRMAR", ""),
    ("THEHUB", "The Hub", "POR CONFIRMAR", ""),
    ("VICTORYWELLNESS", "Victory Wellness", "POR CONFIRMAR", ""),
    ("MARDELSUR", "Mar del Sur", "POR CONFIRMAR", ""),
    ("SEAPOINT", "Sea Point", "Shoreline Realty", ""),
    ("REVENTA", "Reventa o alquiler de terceros", "Propietario particular", "Usar para negocios fuera de proyectos"),
]

# concepto -> (area, descripcion, cuadro_silvia, linea_presupuesto, bolsa_simon, afecta_resultado)
CONCEPTOS = [
    ("ALQUILER_OFICINA", "OFICINA", "Alquiler de la oficina", "SERVICIOS FIJOS", "Oficina", "Gestión administrativa", "SI"),
    ("INTERNET_TELEFONO", "OFICINA", "Internet y telefonía fija (Tigo, Más Móvil)", "SERVICIOS FIJOS", "Oficina", "Gestión administrativa", "SI"),
    ("ELECTRICIDAD_GAS", "OFICINA", "Luz y gas (Naturgy)", "SERVICIOS FIJOS", "Oficina", "Gestión administrativa", "SI"),
    ("CELULARES_ADMIN", "OFICINA", "Celulares del equipo de administración", "SERVICIOS FIJOS", "Oficina", "Gestión administrativa", "SI"),
    ("AGUA", "OFICINA", "Agua (H dos O)", "SERVICIOS FIJOS", "Oficina", "Gestión administrativa", "SI"),
    ("SALARIO", "OFICINA", "Salario del equipo de apoyo", "SALARIOS", "Equipo de apoyo", "Gestión administrativa", "SI"),
    ("DECIMO_TERCER_MES", "OFICINA", "Décimo tercer mes", "DECIMO TERCER MES", "Equipo de apoyo", "Gestión administrativa", "SI"),
    ("CSS", "OFICINA", "Caja de Seguro Social", "CSS", "Equipo de apoyo", "Gestión administrativa", "SI"),
    ("PRESTACIONES", "OFICINA", "Vacaciones, liquidaciones y otras prestaciones", "SALARIOS", "Equipo de apoyo", "Gestión administrativa", "SI"),
    ("PAPELERIA", "OFICINA", "Papelería", "INSUMOS", "Oficina", "Gestión administrativa", "SI"),
    ("IMPRESIONES_OFICINA", "OFICINA", "Impresiones de oficina", "INSUMOS", "Oficina", "Gestión administrativa", "SI"),
    ("CAFETERIA", "OFICINA", "Café y comida de oficina", "INSUMOS", "Café y comida de oficina", "Gestión administrativa", "SI"),
    ("CAJA_MENUDA", "OFICINA", "Gasto menor pagado con caja menuda", "CAJA MENUDA", "Gastos menores", "Gestión administrativa", "SI"),
    ("REPARACION_MANTENIMIENTO", "OFICINA", "Reparación y mantenimiento", "REPARACION Y MANTENIMIENTO", "Oficina", "Gestión administrativa", "SI"),
    ("LIMPIEZA_FUMIGACION", "OFICINA", "Limpieza y fumigación", "GASTOS DE OPERACION", "Oficina", "Gestión administrativa", "SI"),
    ("SOFTWARE_CRM", "OFICINA", "CRM y programas", "GASTOS DE OPERACION", "Contador, abogados, banco y programas", "Gestión administrativa", "SI"),
    ("CONTADOR_LEGAL", "OFICINA", "Contador, abogados, servicio de planilla", "GASTOS DE OPERACION", "Contador, abogados, banco y programas", "Gestión administrativa", "SI"),
    ("FIANZA_LICENCIA", "OFICINA", "Fianzas y licencias de corredor", "GASTOS DE OPERACION", "Contador, abogados, banco y programas", "Gestión administrativa", "SI"),
    ("GREMIOS", "OFICINA", "Gremios (Acobir, Fedelonjas)", "GASTOS DE OPERACION", "Contador, abogados, banco y programas", "Gestión administrativa", "SI"),
    ("CARGOS_BANCARIOS", "OFICINA", "Comisiones y cargos del banco", "IMPUESTOS Y CARGOS BANCARIOS", "Contador, abogados, banco y programas", "Gestión administrativa", "SI"),
    ("TASA_UNICA", "OFICINA", "Tasa única de sociedad y tasas", "IMPUESTOS Y CARGOS BANCARIOS", "Contador, abogados, banco y programas", "Gestión administrativa", "SI"),
    ("ITBMS_DGI", "OFICINA", "ITBMS pagado a la DGI (no es gasto)", "IMPUESTOS Y CARGOS BANCARIOS", "Fuera del resultado", "Fuera del reparto", "NO"),
    ("IMPUESTO_RENTA", "OFICINA", "Impuesto sobre la renta (debajo de la utilidad)", "IMPUESTOS Y CARGOS BANCARIOS", "Fuera del resultado", "Fuera del reparto", "NO"),
    ("PORTALES", "OFICINA", "Portales inmobiliarios (Compre o Alquile, Encuentra 24)", "MARKETING", "Publicidad digital y portales", "Gastos", "SI"),
    ("PAUTA_DIGITAL", "OFICINA", "Pauta en redes y Google", "MARKETING", "Publicidad digital y portales", "Gastos", "SI"),
    ("AGENCIA_DISENO", "OFICINA", "Agencias, diseño, video, community manager, sitio web", "MARKETING", "Agencias, diseño e impresos", "Gastos", "SI"),
    ("IMPRESOS_COMERCIALES", "OFICINA", "Impresos y material comercial", "MARKETING", "Agencias, diseño e impresos", "Gastos", "SI"),
    ("ATENCION_CLIENTES", "OFICINA", "Regalos y atenciones a clientes", "GASTOS DE OPERACION", "Comidas con clientes", "Gastos", "SI"),
    ("COMIDA_CLIENTES", "OFICINA", "Comidas con clientes", "GASTOS DE REPRESENTACION", "Comidas con clientes", "Gastos", "SI"),
    ("VIAJE_TRABAJO", "OFICINA", "Pasajes, hotel y transporte de un viaje comercial sin feria", "GASTOS DE REPRESENTACION", "Viajes de trabajo", "Gastos", "SI"),
    ("FERIA_EXTERIOR", "OFICINA", "Ferias fuera de Panamá (inscripción, stand, viaje de la feria)", "EVENTOS INTERNACIONALES", "Ferias fuera de Panamá", "Gastos", "SI"),
    ("EVENTO_PANAMA", "OFICINA", "Eventos con inversionistas en Panamá (Club IEI, lanzamientos)", "EVENTOS LOCALES", "Eventos con inversionistas en Panamá", "Gastos", "SI"),
    ("PATROCINIO_EVENTO", "OFICINA", "Patrocinio recibido para un evento (resta al costo)", "EVENTOS LOCALES", "Eventos con inversionistas en Panamá", "Gastos", "SI"),
    ("GASTO_DIRECCION_COMERCIAL", "OFICINA", "Gasto de la dirección comercial con detalle", "GASTOS DE REPRESENTACION", "Gasto comercial de dirección", "Gestión comercial", "SI"),
    ("GASTO_SIN_DETALLE", "OFICINA", "TEMPORAL: gasto que aún no tiene explicación", "GASTOS DE REPRESENTACION", "Gasto comercial de dirección", "Gestión comercial", "SI"),
    ("VEHICULO", "OFICINA", "Combustible, mantenimiento y seguro del vehículo", "GASTOS DE OPERACION", "Gastos menores", "Gestión administrativa", "SI"),
    ("OTRO_GASTO", "OFICINA", "Otro gasto (explicar en la descripción)", "GASTOS DE OPERACION", "Gastos menores", "Gestión administrativa", "SI"),
    ("CAJA_BANCO", "AMBAS", "Saldo de banco o caja (solo SALDO_INICIAL)", "", "Fuera del resultado", "Fuera del reparto", "NO"),
    ("OTRO_INGRESO", "OFICINA", "Otro ingreso que no es comisión", "OTROS INGRESOS", "Otros ingresos", "Fuera del reparto", "SI"),
]

EVENTOS = [
    # codigo, nombre, fecha, presupuesto, nota
    ("DUS27", "Feria de Düsseldorf 2027", "POR CONFIRMAR", "", "Única actividad en Europa"),
    ("BOG27", "Salón Inmobiliario de Bogotá 2027", "POR CONFIRMAR", "", ""),
    ("IEI27-1", "Club IEI: primer viaje 2027", "POR CONFIRMAR", "", "Meta: 70% de patrocinio"),
    ("IEI27-2", "Club IEI: segundo viaje 2027", "POR CONFIRMAR", "", "Meta: 70% de patrocinio"),
    ("IEI27-3", "Club IEI: tercer viaje 2027", "POR CONFIRMAR", "", "Meta: 70% de patrocinio"),
]

CUENTAS = [
    # codigo, nombre, tipo, ultimos4, titular
    ("BANCO", "Cuenta bancaria principal Dproperty", "BANCO", "POR CONFIRMAR", "Dproperty"),
    ("TDC", "Tarjeta corporativa Dproperty", "TARJETA", "POR CONFIRMAR", "POR CONFIRMAR"),
    ("CM-MIV", "Caja menuda María Isabel", "CAJA", "", "MIV"),
    ("CM-GR", "Caja menuda Gustavo", "CAJA", "", "GR"),
]

LISTAS = {
    "area": ["COMISIONES", "OFICINA"],
    "tipo_negocio": ["VENTA", "ALQUILER", "CESION"],
    "estado_negocio": ["RESERVA", "EN_REVISION", "PROMESA_FIRMADA", "EN_PROCESO", "COMPLETA_10", "CERRADO", "CAIDO"],
    "hito": ["PRIMER_50", "SEGUNDO_50", "UNICO", "ANTICIPO", "OTRO"],
    "medio_pago": ["TRANSFERENCIA", "TARJETA", "CHEQUE", "EFECTIVO", "CAJA_MENUDA", "REEMBOLSO", "CRUCE_DE_CUENTAS"],
    "origen_cliente": ["BROKER_EXTERNO", "REFERIDO", "CLUB_IEI", "FERIA", "EVENTO_PANAMA", "BASE_PROPIA", "PORTAL_WEB", "REDES_SOCIALES", "DESARROLLADOR", "OTRO"],
    "estado_conciliacion": ["PENDIENTE", "CONCILIADO", "DIFERENCIA"],
}
