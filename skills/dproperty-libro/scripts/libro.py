#!/usr/bin/env python3
"""Libro interno Dproperty: preparar filas, validar el libro y generar reportes.

Uso:
  python libro.py plantilla SALIDA.xlsx
  python libro.py preparar FILAS.json [--libro LIBRO.xlsx|.csv] [--catalogos CAT.xlsx]
  python libro.py validar LIBRO.xlsx
  python libro.py reporte NOMBRE LIBRO.xlsx [--desde AAAA-MM-DD] [--hasta AAAA-MM-DD] [--salida OUT.xlsx]
        NOMBRE: negocios | comisiones | cuadro-financiero | pyg | simon | cobrar-pagar | caja | tarjeta | pendientes | todo
  python libro.py conciliar LIBRO.xlsx CONTABILIDAD.xlsx|.csv [--salida OUT.xlsx] [--dias 5]

LIBRO.xlsx es la Google Sheet descargada como Excel (pestaña "Libro" + pestañas de catálogos).
Todo en USD. Montos sin ITBMS en la columna "monto"; el ITBMS va aparte.
"""
import sys, os, json, csv, re, datetime as dt, collections, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogos as CAT

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
except ImportError:  # pragma: no cover
    openpyxl = None

# ---------------------------------------------------------------- columnas
COLUMNAS = [
    ("id", "Lo genera el script. Nunca se repite."),
    ("fecha_registro", "Fecha y hora en que se anotó."),
    ("registrado_por", "SH (Sandra Herrera) o SM (Silvia Márquez); ES solo para saldos iniciales y ajustes."),
    ("area", "COMISIONES (Sandra) u OFICINA (Silvia)."),
    ("tipo_registro", "Qué pasó. Ver lista de tipos."),
    ("fecha", "Fecha en que pasó (AAAA-MM-DD)."),
    ("negocio_id", "PROYECTO-UNIDAD, por ejemplo NAYAMARA-804. Une todas las filas de una venta."),
    ("tipo_negocio", "VENTA, ALQUILER o CESION."),
    ("proyecto", "Código del catálogo Proyectos."),
    ("unidad", "Unidad tal como la escribe el desarrollador."),
    ("cliente", "Nombre del comprador o arrendatario. Sin teléfono ni correo."),
    ("origen_cliente", "De dónde vino el cliente."),
    ("precio", "Precio de venta (o canon mensual en alquiler)."),
    ("pct_comision_total", "Comisión total que paga el desarrollador, fracción del precio (0.06 = 6%)."),
    ("pct_dproperty", "Parte de la comisión que queda en Dproperty, fracción del precio."),
    ("comercial", "Vendedores internos, códigos separados por + (FP+JDH)."),
    ("reparto_comercial", "Reparto entre vendedores, por ejemplo FP:50;JDH:50. Vacío = partes iguales."),
    ("pct_br_interno", "Parte de la comisión Dproperty para los vendedores internos (0.5, 0.35, 0.45)."),
    ("pct_dir_comercial", "Parte de la comisión Dproperty para dirección comercial (0.10 o 0)."),
    ("referido", "Nombre de quien refirió, si hay."),
    ("pct_referido", "Parte de la comisión Dproperty para el referido."),
    ("broker_externo", "Código del catálogo Brokers (NINGUNO si es venta directa)."),
    ("pct_broker_externo", "Comisión del broker externo, fracción del precio."),
    ("estado_negocio", "RESERVA, EN_REVISION, PROMESA_FIRMADA, EN_PROCESO, COMPLETA_10, CERRADO, CAIDO."),
    ("cobrado_previo", "Solo en negocios cargados al inicio: comisión ya cobrada antes de 2027, sin ITBMS."),
    ("hito", "PRIMER_50, SEGUNDO_50, UNICO, ANTICIPO u OTRO."),
    ("concepto", "Código del catálogo Conceptos (gastos y saldos)."),
    ("descripcion", "Para qué fue, en palabras simples. Obligatoria en gastos."),
    ("contraparte", "Quién paga o a quién se le paga: desarrollador, proveedor, broker."),
    ("persona", "Persona de Dproperty: quien gastó, quien cobra la comisión o a quien se reembolsa."),
    ("monto", "USD sin ITBMS. Siempre positivo; el tipo dice si entra o sale."),
    ("itbms", "ITBMS de la factura (7%)."),
    ("retencion", "ITBMS u otro valor retenido por quien paga."),
    ("total", "monto + itbms - retencion. Lo calcula el script."),
    ("medio_pago", "TRANSFERENCIA, TARJETA, CHEQUE, EFECTIVO, CAJA_MENUDA, REEMBOLSO, CRUCE_DE_CUENTAS."),
    ("cuenta", "Código del catálogo Cuentas (BANCO, TDC, CM-MIV...)."),
    ("referencia", "Número de transferencia, línea del estado de la tarjeta o cheque. Sirve para cuadrar con Nelly."),
    ("factura", "Número de factura emitida o recibida."),
    ("comprobante", "Enlace al recibo o SI/NO."),
    ("evento", "Código del catálogo Eventos, si el gasto es de un evento o feria."),
    ("vinculado_a", "id de otra fila relacionada (factura que se cobra, gasto que se reembolsa, fila que se anula)."),
    ("cuadro_silvia", "Sección del cuadro financiero de Silvia. Lo calcula el script."),
    ("linea_presupuesto", "Línea del presupuesto. Lo calcula el script."),
    ("bolsa_simon", "Bolsa del reparto de Simón (45/10/10/20/15). Lo calcula el script."),
    ("afecta_resultado", "SI/NO. Lo calcula el script."),
    ("afecta_caja", "ENTRA, SALE o NO. Lo calcula el script."),
    ("aprobado_por", "Código de quien aprobó una excepción."),
    ("estado_conciliacion", "PENDIENTE, CONCILIADO o DIFERENCIA frente a la contabilidad."),
    ("nota", "Cualquier aclaración."),
    ("via", "SKILL si la escribió Claude con esta skill; MANUAL si alguien la tocó a mano."),
]
COLS = [c for c, _ in COLUMNAS]
CALCULADAS = {"id", "fecha_registro", "total", "cuadro_silvia", "linea_presupuesto", "bolsa_simon", "afecta_resultado", "afecta_caja", "via"}
NUM = {"precio", "pct_comision_total", "pct_dproperty", "pct_br_interno", "pct_dir_comercial", "pct_referido", "pct_broker_externo", "cobrado_previo", "monto", "itbms", "retencion", "total"}

NEG = ["negocio_id", "fecha", "hito", "monto", "medio_pago", "cuenta", "referencia"]
TIPOS = {
    "NEGOCIO": dict(area="COMISIONES", caja="NO", res="NO", req=["fecha", "negocio_id", "tipo_negocio", "proyecto", "unidad", "cliente", "origen_cliente", "precio", "pct_comision_total", "pct_dproperty", "comercial", "pct_br_interno", "pct_dir_comercial", "broker_externo", "pct_broker_externo", "estado_negocio"],
                    txt="Venta, alquiler o cesión nueva (o cargada al inicio). No mueve dinero."),
    "CAMBIO_NEGOCIO": dict(area="COMISIONES", caja="NO", res="NO", req=["fecha", "negocio_id", "descripcion"],
                           txt="Cambio de estado o de condiciones de un negocio. Solo se llenan los campos que cambian."),
    "FACTURA_EMITIDA": dict(area="COMISIONES", caja="NO", res="SI", req=["fecha", "negocio_id", "hito", "contraparte", "monto", "itbms", "factura"],
                            txt="Factura de comisión al desarrollador."),
    "COBRO": dict(area="COMISIONES", caja="ENTRA", res="SI", req=NEG + ["itbms"],
                  txt="Entró dinero de una comisión."),
    "PAGO_COMISION_INTERNA": dict(area="COMISIONES", caja="SALE", res="SI", req=NEG + ["persona"], txt="Pago a un vendedor interno."),
    "PAGO_DIRECCION_COMERCIAL": dict(area="COMISIONES", caja="SALE", res="SI", req=NEG + ["persona"], txt="Pago de dirección comercial."),
    "PAGO_REFERIDO": dict(area="COMISIONES", caja="SALE", res="SI", req=NEG + ["contraparte"], txt="Pago a un referido."),
    "PAGO_BROKER_EXTERNO": dict(area="COMISIONES", caja="SALE", res="SI", req=["fecha", "hito", "contraparte", "monto", "medio_pago", "cuenta", "referencia", "factura"], txt="Pago a un broker externo (necesita su factura)."),
    "DEVOLUCION": dict(area="COMISIONES", caja="SALE", res="SI", req=["fecha", "negocio_id", "monto", "medio_pago", "cuenta", "referencia", "descripcion"], txt="Comisión devuelta al desarrollador (negocio caído)."),
    "GASTO": dict(area="OFICINA", caja="SEGUN_MEDIO", res="CONCEPTO", req=["fecha", "concepto", "descripcion", "contraparte", "persona", "monto", "medio_pago", "comprobante"], txt="Cualquier gasto de la empresa."),
    "PAGO_TARJETA": dict(area="OFICINA", caja="SALE", res="NO", req=["fecha", "cuenta", "monto", "referencia"], txt="Pago del estado de la tarjeta. No es gasto: los gastos son las líneas de la tarjeta."),
    "REEMBOLSO": dict(area="OFICINA", caja="SALE", res="NO", req=["fecha", "persona", "monto", "medio_pago", "cuenta", "vinculado_a"], txt="Se le devuelve a una persona lo que pagó de su bolsillo."),
    "INGRESO_OTRO": dict(area="OFICINA", caja="ENTRA", res="SI", req=["fecha", "concepto", "descripcion", "contraparte", "monto", "medio_pago", "cuenta"], txt="Dinero que entra y no es comisión (patrocinio de evento, otros)."),
    "TRASPASO": dict(area="OFICINA", caja="NO", res="NO", req=["fecha", "monto", "cuenta", "descripcion"], txt="Movimiento entre cuentas propias (por ejemplo, reponer caja menuda)."),
    "SALDO_INICIAL": dict(area="AMBAS", caja="NO", res="NO", req=["fecha", "concepto", "monto", "descripcion"], txt="Saldo al 31/12/2026: banco, por cobrar o por pagar."),
    "ANULACION": dict(area="AMBAS", caja="NO", res="NO", req=["fecha", "vinculado_a", "descripcion"], txt="Anula una fila equivocada. Nunca se borra ni se edita una fila: se anula y se escribe la correcta."),
}
SALIDAS_COM = {"PAGO_COMISION_INTERNA", "PAGO_DIRECCION_COMERCIAL", "PAGO_REFERIDO", "PAGO_BROKER_EXTERNO"}
CONCEPTOS_SALDO = [("POR_COBRAR_INICIAL", "AMBAS", "Comisión por cobrar al 31/12/2026", "", "Fuera del resultado", "Fuera del reparto", "NO"),
                   ("POR_PAGAR_INICIAL", "AMBAS", "Comisión o cuenta por pagar al 31/12/2026", "", "Fuera del resultado", "Fuera del reparto", "NO")]
METAS_SIMON = [("Comisiones internas", 0.45), ("Gestión comercial", 0.10), ("Gestión administrativa", 0.10), ("Gastos", 0.20), ("Utilidad antes de impuestos", 0.15)]
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
MESES_LARGOS = ["ENERO", "FEBRERO", "MARZO", "ABRIL", "MAYO", "JUNIO", "JULIO", "AGOSTO", "SEPTIEMBRE", "OCTUBRE", "NOVIEMBRE", "DICIEMBRE"]

# ---------------------------------------------------------------- utilidades
def num(v):
    if v is None or v == "":
        return 0.0
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace("$", "").replace(" ", "")
    pct = s.endswith("%")
    s = s.rstrip("%")
    if s.count(",") and s.count("."):
        s = s.replace(",", "") if s.rfind(".") > s.rfind(",") else s.replace(".", "").replace(",", ".")
    elif s.count(","):
        s = s.replace(",", ".") if len(s.split(",")[-1]) != 3 else s.replace(",", "")
    try:
        x = float(s)
    except ValueError:
        return 0.0
    return x / 100 if pct else x

def fecha(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    if not v:
        return None
    s = str(v).strip()[:10]
    for f in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d"):
        try:
            return dt.datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None

def txt(v):
    return "" if v is None else str(v).strip()

def neg_id(proyecto, unidad):
    return (re.sub(r"[^A-Z0-9]", "", txt(proyecto).upper()) + "-" + re.sub(r"[^A-Z0-9]", "", txt(unidad).upper())).strip("-")

# ---------------------------------------------------------------- catálogos
CAT_TABS = {
    "Personas": (["codigo", "nombre", "rol", "area", "recibe_comision", "nota"], CAT.PERSONAS),
    "Brokers": (["codigo", "nombre", "empresa", "tarifa_acordada", "tarifa_confirmada", "factura_obligatoria", "nota"], CAT.BROKERS),
    "Proyectos": (["codigo", "nombre", "desarrollador", "nota"], CAT.PROYECTOS),
    "Conceptos": (["codigo", "area", "descripcion", "cuadro_silvia", "linea_presupuesto", "bolsa_simon", "afecta_resultado"], CAT.CONCEPTOS + CONCEPTOS_SALDO),
    "Eventos": (["codigo", "nombre", "fecha", "presupuesto", "nota"], CAT.EVENTOS),
    "Cuentas": (["codigo", "nombre", "tipo", "ultimos4", "titular"], CAT.CUENTAS),
}

def cat_default():
    out = {}
    for tab, (hdr, rows) in CAT_TABS.items():
        out[tab] = {r[0]: dict(zip(hdr, r)) for r in rows}
    return out

def cat_from_wb(wb):
    out = cat_default()
    for tab, (hdr, _) in CAT_TABS.items():
        if tab in wb.sheetnames:
            ws = wb[tab]
            rows = list(ws.iter_rows(values_only=True))
            if not rows:
                continue
            h = [txt(x).lower() for x in rows[0]]
            d = {}
            for r in rows[1:]:
                rec = {h[i]: r[i] for i in range(min(len(h), len(r))) if h[i]}
                if txt(rec.get("codigo")):
                    d[txt(rec["codigo"])] = rec
            if d:
                out[tab] = d
    return out

# ---------------------------------------------------------------- lectura del libro
def leer_libro(path):
    """Devuelve (filas, catalogos). Acepta .xlsx (pestaña Libro) o .csv."""
    if not path:
        return [], cat_default()
    if os.path.isdir(path):
        # Carpeta con Libro.csv y, si se tienen, Personas.csv, Brokers.csv, Proyectos.csv, Conceptos.csv, Eventos.csv, Cuentas.csv
        filas, cats = leer_libro(os.path.join(path, "Libro.csv")) if os.path.exists(os.path.join(path, "Libro.csv")) else ([], cat_default())
        for tab in CAT_TABS:
            fp = os.path.join(path, tab + ".csv")
            if os.path.exists(fp):
                with open(fp, newline="", encoding="utf-8-sig") as f:
                    d = {txt(r.get("codigo")): {k.lower(): v for k, v in r.items()} for r in csv.DictReader(f) if txt(r.get("codigo"))}
                if d:
                    cats[tab] = d
        return filas, cats
    if path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8-sig") as f:
            filas = [dict(r) for r in csv.DictReader(f)]
        return [normalizar(r) for r in filas if any(txt(v) for v in r.values())], cat_default()
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb["Libro"] if "Libro" in wb.sheetnames else wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    h = [txt(x) for x in rows[0]] if rows else []
    filas = []
    for r in rows[1:]:
        if not any(x not in (None, "") for x in r):
            continue
        filas.append(normalizar({h[i]: r[i] for i in range(min(len(h), len(r))) if h[i]}))
    return filas, cat_from_wb(wb)

def normalizar(r):
    o = {}
    for c in COLS:
        v = r.get(c)
        if c in NUM:
            o[c] = num(v) if txt(v) != "" else None
        elif c == "fecha":
            o[c] = fecha(v)
        else:
            o[c] = txt(v)
    o["tipo_registro"] = o["tipo_registro"].upper()
    return o

def vivas(filas):
    anuladas = {f["vinculado_a"] for f in filas if f["tipo_registro"] == "ANULACION"}
    return [f for f in filas if f["id"] not in anuladas and f["tipo_registro"] != "ANULACION"]

# ---------------------------------------------------------------- negocios
def negocios(filas):
    """Estado actual de cada negocio: fila NEGOCIO + cambios en orden de fecha."""
    neg = {}
    for f in sorted(filas, key=lambda x: (x["fecha"] or dt.date.min, x["fecha_registro"])):
        if f["tipo_registro"] == "NEGOCIO":
            neg[f["negocio_id"]] = dict(f, seguimiento=f["descripcion"])
        elif f["tipo_registro"] == "CAMBIO_NEGOCIO" and f["negocio_id"] in neg:
            n = neg[f["negocio_id"]]
            for c in COLS:
                if c in ("id", "fecha", "fecha_registro", "tipo_registro", "registrado_por", "descripcion", "via"):
                    continue
                v = f.get(c)
                if v not in (None, ""):
                    n[c] = v
            n["seguimiento"] = f["descripcion"]
    return neg

def partes(n):
    """Fracciones de cada peso cobrado (sin ITBMS) que corresponden a cada beneficiario."""
    tot = n.get("pct_comision_total") or 0
    ext = n.get("pct_broker_externo") or 0
    dp = n.get("pct_dproperty") or (tot - ext)
    f_ext = ext / tot if tot else 0.0
    f_dp = dp / tot if tot else 1.0
    f_int = f_dp * (n.get("pct_br_interno") or 0)
    f_dir = f_dp * (n.get("pct_dir_comercial") or 0)
    f_ref = f_dp * (n.get("pct_referido") or 0)
    return dict(ext=f_ext, dp=f_dp, int=f_int, dir=f_dir, ref=f_ref, neto=f_dp - f_int - f_dir - f_ref)

def reparto(n):
    cods = [c.strip().upper() for c in re.split(r"[+/,]", n.get("comercial") or "") if c.strip()]
    rep = {}
    for p in re.split(r"[;,]", n.get("reparto_comercial") or ""):
        if ":" in p:
            k, v = p.split(":", 1)
            rep[k.strip().upper()] = num(v) / (100 if num(v) > 1 else 1)
    if rep:
        return rep
    return {c: 1 / len(cods) for c in cods} if cods else {}

def comision_total(n):
    return (n.get("precio") or 0) * (n.get("pct_comision_total") or 0)

def devengado(filas, desde=None, hasta=None):
    """Lo que corresponde a cada beneficiario por cada cobro del periodo."""
    neg = negocios(filas)
    out = []
    for f in filas:
        if f["tipo_registro"] != "COBRO" or not en(f, desde, hasta):
            continue
        n = neg.get(f["negocio_id"], {})
        p = partes(n)
        m = f["monto"] or 0
        base = dict(negocio_id=f["negocio_id"], fecha=f["fecha"], hito=f["hito"], cobro=m)
        if p["ext"]:
            out.append(dict(base, tipo="PAGO_BROKER_EXTERNO", beneficiario=n.get("broker_externo", ""), monto=m * p["ext"]))
        for c, s in reparto(n).items():
            out.append(dict(base, tipo="PAGO_COMISION_INTERNA", beneficiario=c, monto=m * p["int"] * s))
        if p["dir"]:
            out.append(dict(base, tipo="PAGO_DIRECCION_COMERCIAL", beneficiario="LAL", monto=m * p["dir"]))
        if p["ref"]:
            out.append(dict(base, tipo="PAGO_REFERIDO", beneficiario=n.get("referido", ""), monto=m * p["ref"]))
    return out

def en(f, desde, hasta):
    d = f["fecha"]
    if d is None:
        return False
    return (desde is None or d >= desde) and (hasta is None or d <= hasta)

def beneficiario(f):
    if f["tipo_registro"] in ("PAGO_COMISION_INTERNA", "PAGO_DIRECCION_COMERCIAL"):
        return f["persona"].upper()
    return f["contraparte"]

def por_pagar(filas, hasta=None):
    """Saldo por pagar por (negocio, tipo, beneficiario), más los saldos iniciales."""
    debe = collections.defaultdict(float)
    for d in devengado(filas, None, hasta):
        debe[(d["negocio_id"], d["tipo"], d["beneficiario"])] += d["monto"]
    ini = {}
    for f in filas:
        if f["tipo_registro"] == "SALDO_INICIAL" and f["concepto"] == "POR_PAGAR_INICIAL":
            ini[f["id"]] = f
            debe[("SALDO_INICIAL:" + f["id"], "POR_PAGAR_INICIAL", f["contraparte"] or f["persona"])] += f["monto"] or 0
    for f in filas:
        if f["tipo_registro"] in SALIDAS_COM and (hasta is None or (f["fecha"] and f["fecha"] <= hasta)):
            if f["vinculado_a"] in ini:
                k = ("SALDO_INICIAL:" + f["vinculado_a"], "POR_PAGAR_INICIAL", ini[f["vinculado_a"]]["contraparte"] or ini[f["vinculado_a"]]["persona"])
            else:
                k = (f["negocio_id"], f["tipo_registro"], beneficiario(f))
            debe[k] -= f["monto"] or 0
    return {k: v for k, v in debe.items() if abs(v) > 0.5}

def por_cobrar(filas, hasta=None):
    neg = negocios(filas)
    cob = collections.defaultdict(float)
    for f in filas:
        if f["tipo_registro"] == "COBRO" and (hasta is None or (f["fecha"] and f["fecha"] <= hasta)):
            cob[f["negocio_id"]] += f["monto"] or 0
        if f["tipo_registro"] == "DEVOLUCION":
            cob[f["negocio_id"]] -= f["monto"] or 0
    out = []
    for k, n in neg.items():
        if n.get("estado_negocio") == "CAIDO":
            continue
        tot = comision_total(n)
        saldo = tot - (n.get("cobrado_previo") or 0) - cob[k]
        out.append(dict(negocio_id=k, proyecto=n.get("proyecto"), unidad=n.get("unidad"), estado=n.get("estado_negocio"), comision=tot,
                        cobrado_previo=n.get("cobrado_previo") or 0, cobrado_2027=cob[k], saldo=saldo))
    return out

# ---------------------------------------------------------------- preparar
def marcar_saldos(filas):
    """Un pago de una deuda que venía de 2026 no es gasto de 2027: ya se contó al cerrar 2026."""
    ini = {f["id"] for f in filas if f["tipo_registro"] == "SALDO_INICIAL" and f["concepto"] == "POR_PAGAR_INICIAL"}
    for f in filas:
        if f["tipo_registro"] in SALIDAS_COM and f["vinculado_a"] in ini:
            f["afecta_resultado"] = "NO"


def derivar(f, cats):
    t = TIPOS.get(f["tipo_registro"], {})
    con = cats["Conceptos"].get(f["concepto"], {})
    if f["tipo_registro"] in ("GASTO", "INGRESO_OTRO", "SALDO_INICIAL") and con:
        f["cuadro_silvia"] = txt(con.get("cuadro_silvia"))
        f["linea_presupuesto"] = txt(con.get("linea_presupuesto"))
        f["bolsa_simon"] = txt(con.get("bolsa_simon"))
    else:
        f["cuadro_silvia"], f["linea_presupuesto"], f["bolsa_simon"] = {
            "COBRO": ("COMISIONES", "Ingresos", "Facturación"),
            "FACTURA_EMITIDA": ("", "Ingresos", "Facturación"),
            "DEVOLUCION": ("COMISIONES", "Ingresos", "Facturación"),
            "PAGO_BROKER_EXTERNO": ("COMISIONES BROKERS", "Brokers externos", "Antes del reparto"),
            "PAGO_REFERIDO": ("COMISIONES REFERIDOS", "Brokers externos", "Antes del reparto"),
            "PAGO_COMISION_INTERNA": ("COMISIONES ASESORES DPROPERTY", "Comisiones a vendedores internos", "Comisiones internas"),
            "PAGO_DIRECCION_COMERCIAL": ("COMISIONES ASESORES DPROPERTY", "Dirección comercial", "Gestión comercial"),
        }.get(f["tipo_registro"], ("", "", ""))
    if t.get("res") == "CONCEPTO":
        f["afecta_resultado"] = txt(con.get("afecta_resultado")) or "SI"
    else:
        f["afecta_resultado"] = t.get("res", "NO")
    caja = t.get("caja", "NO")
    if caja == "SEGUN_MEDIO":
        caja = "NO" if f["medio_pago"] in ("TARJETA", "REEMBOLSO") else "SALE"
    f["afecta_caja"] = caja
    f["total"] = round((f["monto"] or 0) + (f["itbms"] or 0) - (f["retencion"] or 0), 2) if f["monto"] is not None else None
    return f

def preparar(entrada, libro=None, catpath=None):
    filas_libro, cats = leer_libro(libro) if libro else ([], cat_default())
    if catpath:
        cats = cat_from_wb(openpyxl.load_workbook(catpath, data_only=True, read_only=True))
    ahora = dt.datetime.now()
    res = []
    todas = list(filas_libro)
    for i, r in enumerate(entrada):
        f = normalizar(r)
        f["tipo_registro"] = f["tipo_registro"].upper()
        t = TIPOS.get(f["tipo_registro"])
        errores, avisos = [], []
        if not t:
            errores.append(f"tipo_registro '{f['tipo_registro']}' no existe. Opciones: {', '.join(TIPOS)}")
            res.append(dict(fila=f, errores=errores, avisos=avisos))
            continue
        if not f["area"]:
            f["area"] = t["area"] if t["area"] != "AMBAS" else ("COMISIONES" if f["registrado_por"] == "SH" else "OFICINA")
        if f["tipo_registro"] == "NEGOCIO" and not f["negocio_id"] and f["proyecto"] and f["unidad"]:
            f["negocio_id"] = neg_id(f["proyecto"], f["unidad"])
        if f["fecha"] is None:
            f["fecha"] = None
        f["id"] = f"{f['registrado_por'] or 'XX'}-{ahora:%Y%m%d-%H%M%S}-{i + 1:02d}"
        f["fecha_registro"] = ahora.strftime("%Y-%m-%d %H:%M")
        f["via"] = "SKILL"
        f["estado_conciliacion"] = f["estado_conciliacion"] or "PENDIENTE"
        derivar(f, cats)
        marcar_saldos(todas + [f])
        e_, a_ = revisar(f, cats, todas)
        errores += e_
        avisos += a_
        x = dict(fila=f, errores=errores, avisos=avisos)
        if f["tipo_registro"] == "COBRO" and not errores:
            x["reparto_de_este_cobro"] = [dict(tipo=d["tipo"], beneficiario=d["beneficiario"], monto=round(d["monto"], 2)) for d in devengado(todas + [f]) if d["negocio_id"] == f["negocio_id"] and d["fecha"] == f["fecha"] and d["hito"] == f["hito"]]
        res.append(x)
        todas.append(f)
    for x in res:
        x["tsv"] = "\t".join(celda(x["fila"].get(c)) for c in COLS)
        x["fila"] = {c: celda(x["fila"].get(c)) for c in COLS}
    return res

def celda(v):
    if v is None:
        return ""
    if isinstance(v, dt.date):
        return v.isoformat()
    if isinstance(v, float):
        return f"{v:.6f}".rstrip("0").rstrip(".") if abs(v) < 1 else f"{v:.2f}"
    return str(v)

def revisar(f, cats, todas):
    """Errores (bloquean) y avisos (se muestran y se piden aprobar)."""
    e, a = [], []
    t = TIPOS[f["tipo_registro"]]
    for c in t["req"]:
        if f.get(c) in (None, ""):
            e.append(f"Falta {c}: {dict(COLUMNAS)[c]}")
    if f["tipo_registro"] == "SALDO_INICIAL" and f["concepto"] in ("POR_PAGAR_INICIAL", "POR_COBRAR_INICIAL") and not (f["contraparte"] or f["persona"] or f["negocio_id"]):
        e.append("El saldo inicial por cobrar o por pagar necesita contraparte, persona o negocio_id.")
    if f["registrado_por"] not in ("SH", "SM", "ES"):
        e.append("registrado_por debe ser SH (Sandra Herrera), SM (Silvia Márquez) o ES (Esteban).")
    if t["area"] == "COMISIONES" and f["registrado_por"] == "SM":
        a.append("Este tipo lo registra Sandra (comisiones). Confirmar que Silvia lo anota por encargo.")
    if t["area"] == "OFICINA" and f["registrado_por"] == "SH":
        a.append("Este tipo lo registra Silvia (oficina). Confirmar que Sandra lo anota por encargo.")
    if f["fecha"] and f["tipo_registro"] not in ("NEGOCIO", "SALDO_INICIAL", "CAMBIO_NEGOCIO") and f["fecha"] < dt.date(2027, 1, 1):
        a.append("Fecha anterior al 1/1/2027: el libro empieza en 2027. Lo anterior va como SALDO_INICIAL.")
    if f["fecha"] and f["fecha"] > dt.date.today() + dt.timedelta(days=1):
        a.append("Fecha en el futuro.")
    for c in ("monto", "itbms", "retencion", "precio"):
        if f.get(c) is not None and f[c] < 0:
            e.append(f"{c} no puede ser negativo: el tipo de registro ya dice si entra o sale.")
    # catálogos
    def chk(campo, tab, obligatorio_existe=True):
        v = f.get(campo)
        if v and v not in cats[tab]:
            (e if obligatorio_existe else a).append(f"{campo} '{v}' no está en el catálogo {tab}. Opciones: {', '.join(list(cats[tab])[:40])}")
    chk("proyecto", "Proyectos")
    chk("concepto", "Conceptos")
    chk("evento", "Eventos")
    chk("cuenta", "Cuentas")
    if f["tipo_registro"] in ("NEGOCIO", "CAMBIO_NEGOCIO"):
        chk("broker_externo", "Brokers")
        for c in re.split(r"[+/,]", f["comercial"] or ""):
            if c.strip() and c.strip().upper() not in cats["Personas"]:
                e.append(f"Vendedor '{c.strip()}' no está en Personas.")
    if f["tipo_registro"] in ("PAGO_COMISION_INTERNA", "PAGO_DIRECCION_COMERCIAL", "GASTO", "REEMBOLSO") and f["persona"] and f["persona"].upper() not in cats["Personas"]:
        e.append(f"persona '{f['persona']}' no está en Personas.")
    if f["tipo_registro"] == "PAGO_BROKER_EXTERNO" and f["contraparte"] and f["contraparte"] not in cats["Brokers"]:
        e.append(f"El broker '{f['contraparte']}' no está en el catálogo Brokers (usar su código).")
    for c in ("tipo_negocio", "estado_negocio", "hito", "medio_pago", "origen_cliente"):
        if f.get(c) and f[c] not in CAT.LISTAS[c]:
            e.append(f"{c} '{f[c]}' no es válido. Opciones: {', '.join(CAT.LISTAS[c])}")
    # reglas de negocio
    if f["tipo_registro"] == "NEGOCIO":
        tot, dp, ext = f["pct_comision_total"] or 0, f["pct_dproperty"] or 0, f["pct_broker_externo"] or 0
        if tot > 1.5 or dp > 1.5:
            a.append("Porcentajes deben ir en fracción (0.06 = 6%).")
        if f["tipo_negocio"] == "VENTA" and abs(dp + ext - tot) > 0.0006:
            a.append(f"Dproperty ({dp:.3%}) + broker externo ({ext:.3%}) no suman la comisión total ({tot:.3%}).")
        b = cats["Brokers"].get(f["broker_externo"])
        if b and ext > num(b.get("tarifa_acordada")) + 1e-9 and not f["aprobado_por"]:
            a.append(f"Broker {f['broker_externo']} por encima de su tarifa acordada ({num(b.get('tarifa_acordada')):.2%}). Necesita aprobado_por (SR).")
        if b and txt(b.get("tarifa_confirmada")).upper() != "SI":
            a.append(f"La tarifa de {f['broker_externo']} está por confirmar en el catálogo.")
        if f["broker_externo"] and f["broker_externo"] != "NINGUNO" and f["origen_cliente"] not in ("BROKER_EXTERNO", ""):
            a.append("Hay broker externo pero el origen del cliente no es BROKER_EXTERNO. Confirmar.")
        if f["comercial"]:
            s = sum(reparto(f).values())
            if abs(s - 1) > 0.001:
                e.append(f"El reparto entre vendedores suma {s:.0%}, debe sumar 100%.")
        if any(x["tipo_registro"] == "NEGOCIO" and x["negocio_id"] == f["negocio_id"] for x in todas):
            e.append(f"Ya existe el negocio {f['negocio_id']}. Usar CAMBIO_NEGOCIO, o agregar -2 si es una reventa de la misma unidad.")
    if f["tipo_registro"] in ("CAMBIO_NEGOCIO", "COBRO", "FACTURA_EMITIDA", "PAGO_COMISION_INTERNA", "PAGO_DIRECCION_COMERCIAL", "PAGO_REFERIDO", "DEVOLUCION") or (f["tipo_registro"] == "PAGO_BROKER_EXTERNO" and f["negocio_id"]):
        if f["negocio_id"] and not any(x["tipo_registro"] == "NEGOCIO" and x["negocio_id"] == f["negocio_id"] for x in todas):
            e.append(f"El negocio {f['negocio_id']} no existe en el libro. Primero se registra el NEGOCIO.")
    if f["tipo_registro"] == "PAGO_BROKER_EXTERNO":
        if not f["negocio_id"] and not f["vinculado_a"]:
            e.append("El pago a broker necesita negocio_id o vinculado_a (id del saldo inicial que se paga).")
        if not f["factura"] and not f["aprobado_por"]:
            e.append("No se paga a un broker sin su factura. Si es una excepción, poner aprobado_por (SR).")
    if f["tipo_registro"] in SALIDAS_COM and f["negocio_id"] and todas:
        pend = por_pagar(todas)
        k = (f["negocio_id"], f["tipo_registro"], beneficiario(f))
        if (f["monto"] or 0) > pend.get(k, 0) + 1:
            a.append(f"Este pago (${f['monto'] or 0:,.2f}) es mayor que lo pendiente según lo cobrado (${pend.get(k, 0):,.2f}). Puede ser un anticipo: confirmar y poner aprobado_por.")
    if f["tipo_registro"] == "GASTO":
        if len(f["descripcion"]) < 12:
            e.append("La descripción debe decir para qué fue el gasto (cliente, proyecto o motivo).")
        if f["concepto"] == "GASTO_SIN_DETALLE":
            a.append("GASTO_SIN_DETALLE es temporal: la persona tiene 7 días para dar el motivo; luego se anula y se registra bien.")
        if f["medio_pago"] == "TARJETA" and not f["cuenta"]:
            e.append("Gasto con tarjeta: falta la cuenta (TDC).")
        if f["medio_pago"] == "TARJETA" and not f["referencia"]:
            a.append("Gasto con tarjeta sin referencia (línea del estado): será difícil cuadrarlo con Nelly.")
        if txt(f["comprobante"]).upper() in ("NO", "") and not f["aprobado_por"]:
            a.append("Gasto sin comprobante: necesita aprobado_por (ES).")
        if f["concepto"] in ("FERIA_EXTERIOR", "EVENTO_PANAMA", "PATROCINIO_EVENTO") and not f["evento"]:
            a.append("Gasto de evento o feria sin código de evento.")
    if f["tipo_registro"] in ("REEMBOLSO", "ANULACION") or (f["tipo_registro"] == "COBRO" and f["vinculado_a"]):
        ids = {x["id"] for x in todas}
        for v in re.split(r"[;, ]+", f["vinculado_a"] or ""):
            if v and v not in ids:
                e.append(f"vinculado_a '{v}' no existe en el libro.")
    # duplicados
    for x in todas:
        if x is f or x["tipo_registro"] != f["tipo_registro"] or x["tipo_registro"] in ("NEGOCIO", "CAMBIO_NEGOCIO"):
            continue
        if x["monto"] and f["monto"] and abs(x["monto"] - f["monto"]) < 0.01 and x["fecha"] and f["fecha"] and abs((x["fecha"] - f["fecha"]).days) <= 3 \
                and (x["negocio_id"], x["persona"], x["contraparte"]) == (f["negocio_id"], f["persona"], f["contraparte"]):
            a.append(f"Posible duplicado de {x['id']} (mismo tipo, monto, persona y fecha cercana).")
    return e, a

# ---------------------------------------------------------------- Excel
HF = None
def estilos():
    global HF
    if HF is None and openpyxl:
        HF = dict(font=Font(bold=True, color="FFFFFF", name="Arial"), fill=PatternFill("solid", fgColor="111111"))
    return HF

def hoja(wb, nombre, hdr, filas, money=(), pct=(), anchos=None, titulo=None):
    ws = wb.create_sheet(re.sub(r"[:\\/?*\[\]]", " -", nombre)[:31])
    r0 = 1
    if titulo:
        ws.cell(1, 1, titulo).font = Font(bold=True, size=13, name="Arial")
        r0 = 3
    for j, h in enumerate(hdr, 1):
        c = ws.cell(r0, j, h)
        c.font, c.fill = estilos()["font"], estilos()["fill"]
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for i, f in enumerate(filas, r0 + 1):
        for j, v in enumerate(f, 1):
            c = ws.cell(i, j, v)
            c.font = Font(name="Arial", bold=bool(f and isinstance(f[0], str) and (f[0].startswith("TOTAL") or f[0].startswith("SUBTOTAL") or f[0].startswith("SALDO") or f[0].startswith("Utilidad") or f[0].startswith("Facturación neta"))))
            if hdr[j - 1] in money or (j - 1) in money:
                c.number_format = '$#,##0.00;($#,##0.00);-'
            if hdr[j - 1] in pct or (j - 1) in pct:
                c.number_format = '0.0%'
    for j in range(1, len(hdr) + 1):
        ws.column_dimensions[get_column_letter(j)].width = (anchos[j - 1] if anchos and j - 1 < len(anchos) else 16)
    ws.freeze_panes = ws.cell(r0 + 1, 1)
    ws.sheet_view.showGridLines = False
    return ws

def nuevo_wb():
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    return wb

# ---------------------------------------------------------------- reportes
def rep_negocios(wb, filas, desde, hasta, cats):
    neg = negocios(filas)
    cobros = collections.defaultdict(list)
    for f in filas:
        if f["tipo_registro"] == "COBRO":
            cobros[f["negocio_id"]].append(f)
    hdr = ["#", "ESTATUS", "TIPO", "CCIAL", "REFERIDO", "BR EXTERNO", "FECHA DE INICIO", "PROYECTO", "UNIDAD", "PRECIO", "COMPRADOR/ ARRENDATARIO", "ORIGEN DEL CLIENTE",
           "%", "VALOR COMISION TOTAL", "%DPROPERTY", "COMISION D-P", "% BR EXTERNO", "COMISION BR EXTERNO", "% REFERIDO", "COMISION REFERIDO", "% BR INTERNO", "COMISION BR INTERNO",
           "DIR CCIAL", "COMISION DP NETA"]
    for k in range(1, 6):
        hdr += [f"abono {k}", "fecha", f"Recaudo {k}"]
    hdr += ["Cobrado antes de 2027", "Recaudo", "Saldo", "PROCESO Y SEGUIMIENTO", "negocio_id"]
    out = []
    for i, (k, n) in enumerate(sorted(neg.items(), key=lambda x: (x[1]["fecha"] or dt.date.min)), 1):
        if desde and n["fecha"] and n["fecha"] < desde and n.get("estado_negocio") in ("CERRADO", "CAIDO"):
            continue
        tot = comision_total(n)
        precio = n.get("precio") or 0
        dpv = precio * (n.get("pct_dproperty") or 0)
        extv = precio * (n.get("pct_broker_externo") or 0)
        refv = dpv * (n.get("pct_referido") or 0)
        intv = dpv * (n.get("pct_br_interno") or 0)
        dirv = dpv * (n.get("pct_dir_comercial") or 0)
        row = [i, n.get("estado_negocio"), n.get("tipo_negocio"), n.get("comercial"), n.get("referido"), n.get("broker_externo"), n["fecha"], n.get("proyecto"), n.get("unidad"), precio,
               n.get("cliente"), n.get("origen_cliente"), n.get("pct_comision_total"), tot, n.get("pct_dproperty"), dpv, n.get("pct_broker_externo"), extv, n.get("pct_referido"), refv,
               n.get("pct_br_interno"), intv, dirv, dpv - intv - dirv - refv]
        cs = sorted(cobros[k], key=lambda x: x["fecha"] or dt.date.min)
        for j in range(5):
            row += [cs[j]["monto"], cs[j]["fecha"], cs[j]["total"]] if j < len(cs) else [None, None, None]
        rec = sum(c["monto"] or 0 for c in cs)
        row += [n.get("cobrado_previo") or 0, rec, tot - rec - (n.get("cobrado_previo") or 0), n.get("seguimiento"), k]
        out.append(row)
    money = {"PRECIO", "VALOR COMISION TOTAL", "COMISION D-P", "COMISION BR EXTERNO", "COMISION REFERIDO", "COMISION BR INTERNO", "DIR CCIAL", "COMISION DP NETA", "Cobrado antes de 2027", "Recaudo", "Saldo"} | {f"abono {k}" for k in range(1, 6)} | {f"Recaudo {k}" for k in range(1, 6)}
    hoja(wb, "Control de negocios", hdr, out, money=money, pct={"%", "%DPROPERTY", "% BR EXTERNO", "% REFERIDO", "% BR INTERNO"}, titulo="Cuadro de control de negocios (generado del Libro Dproperty)")

def rep_comisiones(wb, filas, desde, hasta, cats):
    neg = negocios(filas)
    ev = collections.defaultdict(list)
    for f in filas:
        if f["negocio_id"] and f["tipo_registro"] in {"COBRO"} | SALIDAS_COM:
            ev[(f["negocio_id"], f["hito"] or "OTRO")].append(f)
    pend = por_pagar(filas, hasta)
    pend_neg = collections.defaultdict(float)
    for (nid, _, _), v in pend.items():
        pend_neg[nid] += v
    proy = collections.defaultdict(list)
    for k, n in neg.items():
        proy[n.get("proyecto") or "SIN PROYECTO"].append((k, n))
    hdr = ["#", "CCIAL", "REFERIDO", "BR EXTERNO", "FECHA DE INICIO", "PROYECTO", "UNIDAD", "PRECIO", "COMPRADOR", "% Comision Total", "Valor comision", "% Comision Dproperty", "Valor Comision Dproperty",
           "% Comision Broker externo", "Valor Comision Br externo"]
    for h in ("Primer pago 50%", "Segundo pago 50%"):
        hdr += [f"{h}: valor", "Fecha cobro", "Valor recibido por Dproperty", "Pago a broker Dproperty", "Direccion comercial", "Pago referido", "Pago Br. Externo", "Fecha de pago"]
    hdr += ["Otros cobros/pagos", "Saldo por cobrar", "Comisiones por pagar", "ESTATUS"]
    money = {"PRECIO", "Valor comision", "Valor Comision Dproperty", "Valor Comision Br externo", "Valor recibido por Dproperty", "Pago a broker Dproperty", "Direccion comercial",
             "Pago referido", "Pago Br. Externo", "Otros cobros/pagos", "Saldo por cobrar", "Comisiones por pagar", "Primer pago 50%: valor", "Segundo pago 50%: valor"}
    for p in sorted(proy):
        out = []
        for i, (k, n) in enumerate(sorted(proy[p], key=lambda x: x[1]["fecha"] or dt.date.min), 1):
            precio = n.get("precio") or 0
            row = [i, n.get("comercial"), n.get("referido"), n.get("broker_externo"), n["fecha"], n.get("proyecto"), n.get("unidad"), precio, n.get("cliente"),
                   n.get("pct_comision_total"), comision_total(n), n.get("pct_dproperty"), precio * (n.get("pct_dproperty") or 0), n.get("pct_broker_externo"), precio * (n.get("pct_broker_externo") or 0)]
            usados = set()
            for h in ("PRIMER_50", "SEGUNDO_50"):
                fs = ev.get((k, h), [])
                usados.add(h)
                c = [x for x in fs if x["tipo_registro"] == "COBRO"]
                pg = lambda t: sum(x["monto"] or 0 for x in fs if x["tipo_registro"] == t)
                fp = max([x["fecha"] for x in fs if x["tipo_registro"] in SALIDAS_COM and x["fecha"]], default=None)
                row += [sum(x["monto"] or 0 for x in c) or None, c[0]["fecha"] if c else None, sum(x["total"] or 0 for x in c) or None,
                        pg("PAGO_COMISION_INTERNA") or None, pg("PAGO_DIRECCION_COMERCIAL") or None, pg("PAGO_REFERIDO") or None, pg("PAGO_BROKER_EXTERNO") or None, fp]
            otros = sum((x["monto"] or 0) * (1 if x["tipo_registro"] == "COBRO" else -1) for (nid, h), fs in ev.items() if nid == k and h not in usados for x in fs)
            cob = sum(x["monto"] or 0 for (nid, h), fs in ev.items() if nid == k for x in fs if x["tipo_registro"] == "COBRO")
            row += [otros or None, comision_total(n) - cob - (n.get("cobrado_previo") or 0), pend_neg.get(k, 0) or None, n.get("estado_negocio")]
            out.append(row)
        hoja(wb, p, hdr, out, money=money, pct={"% Comision Total", "% Comision Dproperty", "% Comision Broker externo"}, titulo=f"CONTROL COMISIONES {p}")
    rows = [[k[0], k[1], k[2], v] for k, v in sorted(pend.items())]
    rows.append(["TOTAL", "", "", sum(v for v in pend.values())])
    hoja(wb, "Por pagar", ["negocio_id / saldo inicial", "Tipo", "Beneficiario", "Pendiente USD"], rows, money={"Pendiente USD"}, anchos=[36, 28, 24, 16],
         titulo="Comisiones por pagar: lo que corresponde según lo cobrado, menos lo pagado")

def rep_cuadro_financiero(wb, filas, desde, hasta, cats):
    anio = (desde or dt.date.today()).year
    pend = sum(por_pagar(filas, dt.date(anio, 12, 31)).values())
    res = collections.OrderedDict()
    secciones = ["SERVICIOS FIJOS", "SALARIOS", "DECIMO TERCER MES", "CSS", "INSUMOS", "CAJA MENUDA", "REPARACION Y MANTENIMIENTO", "GASTOS DE REPRESENTACION", "GASTOS DE OPERACION",
                 "IMPUESTOS Y CARGOS BANCARIOS", "MARKETING", "EVENTOS LOCALES", "EVENTOS INTERNACIONALES"]
    com_sec = [("COMISIONES ASESORES DPROPERTY", ("PAGO_COMISION_INTERNA", "PAGO_DIRECCION_COMERCIAL")), ("COMISIONES BROKERS", ("PAGO_BROKER_EXTERNO",)), ("COMISIONES REFERIDOS", ("PAGO_REFERIDO",))]
    resumen = collections.defaultdict(float)
    saldo_ant = 0.0
    for m in range(1, 13):
        d0 = dt.date(anio, m, 1)
        d1 = (dt.date(anio + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1))
        fs = [f for f in filas if en(f, d0, d1)]
        if not fs and m > dt.date.today().month and anio >= dt.date.today().year:
            continue
        rows = [[f"COMISIONES {MESES_LARGOS[m - 1]} {anio}", "", None]]
        tc = 0
        for f in fs:
            if f["tipo_registro"] == "COBRO":
                rows.append(["", f"{f['negocio_id']} ({f['hito']})", f["monto"]])
                tc += f["monto"] or 0
            if f["tipo_registro"] == "DEVOLUCION":
                rows.append(["", f"DEVOLUCION {f['negocio_id']}", -(f["monto"] or 0)])
                tc -= f["monto"] or 0
        rows.append([f"TOTAL COMISIONES {MESES_LARGOS[m - 1]}", "", tc])
        resumen["COMISIONES"] += tc
        rows.append(["", "", None])
        tg = 0
        for s in secciones + ["OTROS INGRESOS"]:
            lines = [f for f in fs if f["tipo_registro"] in ("GASTO", "INGRESO_OTRO") and f["cuadro_silvia"] == s]
            if not lines:
                continue
            rows.append([s, "", None])
            st = 0
            for f in lines:
                sign = -1 if f["tipo_registro"] == "INGRESO_OTRO" else 1
                v = sign * (f["total"] or 0)
                rows.append(["", f"{f['contraparte']}: {f['descripcion']}" + (f" ({f['medio_pago']})" if f["medio_pago"] in ("TARJETA", "REEMBOLSO") else ""), v])
                st += v
            rows.append([f"SUBTOTAL {s}", "", st])
            resumen[s] += st
            tg += st
        for s, tipos in com_sec:
            lines = [f for f in fs if f["tipo_registro"] in tipos]
            if not lines:
                continue
            rows.append([s, "", None])
            st = 0
            for f in lines:
                who = cats["Personas"].get(f["persona"].upper(), {}).get("nombre") if f["persona"] else f["contraparte"]
                rows.append(["", f"{who or f['contraparte']} {f['negocio_id']}" + (" DIR. COMERCIAL" if f["tipo_registro"] == "PAGO_DIRECCION_COMERCIAL" else ""), f["monto"]])
                st += f["monto"] or 0
            rows.append([f"SUBTOTAL {s}", "", st])
            resumen[s] += st
            tg += st
        rows.append([f"TOTAL GASTOS {MESES_LARGOS[m - 1]}", "", tg])
        saldo_ant += tc - tg
        rows.append([f"SALDO REMANENTE ACUMULADO", "", saldo_ant])
        hoja(wb, MESES_LARGOS[m - 1], ["CONCEPTO", "DESCRIPCION", "VALOR"], rows, money={"VALOR"}, anchos=[42, 70, 16], titulo=f"CUADRO FINANCIERO DPROPERTY {anio}")
    rows = [["COMISIONES RECIBIDAS (sin ITBMS)", "", resumen.pop("COMISIONES", 0)]]
    for s, v in resumen.items():
        rows.append([f"SUBTOTAL {s}", "", v])
    tg = sum(resumen.values())
    rows += [["TOTAL GASTOS", "", tg], ["SALDO REMANENTE", "", rows[0][2] - tg], ["COMISIONES PENDIENTES POR PAGAR (incluye brokers sin factura)", "", pend],
             ["SALDO DESPUES DE PAGAR LO PENDIENTE", "", rows[0][2] - tg - pend]]
    ws = hoja(wb, f"RESUMEN {anio}", ["CONCEPTO", "DESCRIPCION", "VALOR"], rows, money={"VALOR"}, anchos=[52, 20, 16], titulo=f"CUADRO FINANCIERO DPROPERTY {anio}: RESUMEN")
    wb.move_sheet(ws, -(len(wb.sheetnames) - 1))
    nota = ws.cell(len(rows) + 6, 1, "Gastos con ITBMS incluido (lo que salió). Comisiones sin ITBMS. Los gastos con tarjeta aparecen línea por línea en el mes del gasto; el pago de la tarjeta no se repite.")
    nota.font = Font(italic=True, name="Arial", color="666666")

def resultado_mensual(filas, anio, base):
    lineas = collections.defaultdict(lambda: [0.0] * 12)
    for f in filas:
        if not f["fecha"] or f["fecha"].year != anio or f["afecta_resultado"] != "SI":
            continue
        m = f["fecha"].month - 1
        t = f["tipo_registro"]
        v = f["monto"] or 0
        if t == "COBRO" and base == "cobrada":
            lineas["Ingresos"][m] += v
        elif t == "FACTURA_EMITIDA" and base == "facturada":
            lineas["Ingresos"][m] += v
        elif t == "DEVOLUCION":
            lineas["Ingresos"][m] -= v
        elif t in ("PAGO_BROKER_EXTERNO", "PAGO_REFERIDO"):
            lineas["Brokers externos y referidos"][m] += v
        elif t == "PAGO_COMISION_INTERNA":
            lineas["Comisiones a vendedores internos"][m] += v
        elif t == "PAGO_DIRECCION_COMERCIAL":
            lineas["Dirección comercial"][m] += v
        elif t == "GASTO":
            lineas["G:" + (f["linea_presupuesto"] or "Sin clasificar")][m] += v
        elif t == "INGRESO_OTRO":
            lp = f["linea_presupuesto"] or "Otros ingresos"
            if lp == "Otros ingresos":
                lineas["Otros ingresos"][m] += v
            else:
                lineas["G:" + lp][m] -= v
    return lineas

def rep_pyg(wb, filas, desde, hasta, cats):
    anio = (desde or dt.date.today()).year
    for base in ("cobrada", "facturada"):
        L = resultado_mensual(filas, anio, base)
        def r(lbl, vals):
            return [lbl] + [round(x, 2) for x in vals] + [round(sum(vals), 2)]
        ing, brk = L["Ingresos"], L["Brokers externos y referidos"]
        neto = [a - b for a, b in zip(ing, brk)]
        rows = [r("Ingresos" + (" cobrados" if base == "cobrada" else " facturados"), ing), r("(−) Brokers externos y referidos", brk), r("Facturación neta", neto),
                r("(−) Comisiones a vendedores internos", L["Comisiones a vendedores internos"]), r("(−) Dirección comercial", L["Dirección comercial"])]
        gastos = [0.0] * 12
        for k in sorted(x for x in L if x.startswith("G:")):
            rows.append(r("   " + k[2:], L[k]))
            gastos = [a + b for a, b in zip(gastos, L[k])]
        rows.append(r("Total gasto operativo", gastos))
        rows.append(r("(+) Otros ingresos", L["Otros ingresos"]))
        util = [n - a - b - g + o for n, a, b, g, o in zip(neto, L["Comisiones a vendedores internos"], L["Dirección comercial"], gastos, L["Otros ingresos"])]
        rows.append(r("Utilidad antes de impuestos", util))
        tn = sum(neto)
        for row in rows:
            row.append(row[-1] / tn if tn else None)
        hoja(wb, f"PyG base {base}", ["Concepto"] + MESES + ["Total", "% de la facturación neta"], rows, money=set(MESES) | {"Total"}, pct={"% de la facturación neta"},
             anchos=[40] + [13] * 13 + [12], titulo=f"Estado de resultados {anio}, base {base}. Comisiones según lo pagado.")

def rep_simon(wb, filas, desde, hasta, cats):
    anio = (desde or dt.date.today()).year
    d0, d1 = desde or dt.date(anio, 1, 1), hasta or dt.date(anio, 12, 31)
    dev = devengado(filas, d0, d1)
    cobros = sum(f["monto"] or 0 for f in filas if f["tipo_registro"] == "COBRO" and en(f, d0, d1)) - sum(f["monto"] or 0 for f in filas if f["tipo_registro"] == "DEVOLUCION" and en(f, d0, d1))
    ext = sum(d["monto"] for d in dev if d["tipo"] in ("PAGO_BROKER_EXTERNO", "PAGO_REFERIDO"))
    neto = cobros - ext
    b = collections.defaultdict(float)
    b["Comisiones internas"] = sum(d["monto"] for d in dev if d["tipo"] == "PAGO_COMISION_INTERNA")
    b["Gestión comercial"] = sum(d["monto"] for d in dev if d["tipo"] == "PAGO_DIRECCION_COMERCIAL")
    for f in filas:
        if f["tipo_registro"] in ("GASTO", "INGRESO_OTRO") and en(f, d0, d1) and f["afecta_resultado"] == "SI" and f["bolsa_simon"] in ("Gestión comercial", "Gestión administrativa", "Gastos"):
            b[f["bolsa_simon"]] += (f["monto"] or 0) * (-1 if f["tipo_registro"] == "INGRESO_OTRO" else 1)
    otros = sum(f["monto"] or 0 for f in filas if f["tipo_registro"] == "INGRESO_OTRO" and en(f, d0, d1) and f["bolsa_simon"] == "Fuera del reparto")
    b["Utilidad antes de impuestos"] = neto - sum(b[k] for k, _ in METAS_SIMON[:4]) + otros
    rows = [["Ingresos cobrados", None, cobros, None, None], ["(−) Brokers externos y referidos (lo que les corresponde de lo cobrado)", None, ext, ext / cobros if cobros else None, None],
            ["Facturación neta cobrada", 1.0, neto, 1.0 if neto else None, None]]
    for k, meta in METAS_SIMON:
        real = b[k] / neto if neto else None
        dif = (b[k] - meta * neto) if k != "Utilidad antes de impuestos" else (meta * neto - b[k])
        rows.append([k, meta, b[k], real, dif])
    hoja(wb, "Reparto de Simón", ["Bolsa", "Meta %", "USD", "% real", "Diferencia USD (+ = de más)"], rows, money={"USD", "Diferencia USD (+ = de más)"}, pct={"Meta %", "% real"},
         anchos=[60, 10, 16, 10, 22], titulo=f"Reparto de Simón del {d0} al {d1}: comisiones según lo que corresponde por lo cobrado (lo pendiente cuenta como pagado)")

def rep_cobrar_pagar(wb, filas, desde, hasta, cats):
    pc = por_cobrar(filas, hasta)
    rows = [[x["negocio_id"], x["proyecto"], x["unidad"], x["estado"], x["comision"], x["cobrado_previo"], x["cobrado_2027"], x["saldo"]] for x in sorted(pc, key=lambda x: -x["saldo"])]
    rows.append(["TOTAL", "", "", "", sum(x["comision"] for x in pc), sum(x["cobrado_previo"] for x in pc), sum(x["cobrado_2027"] for x in pc), sum(x["saldo"] for x in pc)])
    for f in filas:
        if f["tipo_registro"] == "SALDO_INICIAL" and f["concepto"] == "POR_COBRAR_INICIAL":
            rows.append([f["negocio_id"] or f["contraparte"], "saldo inicial", "", f["descripcion"], f["monto"], None, None, None])
    hoja(wb, "Por cobrar", ["negocio_id", "Proyecto", "Unidad", "Estado", "Comisión total", "Cobrado antes de 2027", "Cobrado desde 2027", "Saldo por cobrar"], rows,
         money={"Comisión total", "Cobrado antes de 2027", "Cobrado desde 2027", "Saldo por cobrar"}, anchos=[24, 16, 12, 16, 16, 18, 18, 16], titulo="Comisiones por cobrar (sin ITBMS)")
    pp = por_pagar(filas, hasta)
    porb = collections.defaultdict(float)
    for (_, _, ben), v in pp.items():
        porb[ben] += v
    rows = [[k, v] for k, v in sorted(porb.items(), key=lambda x: -x[1])] + [["TOTAL", sum(porb.values())]]
    hoja(wb, "Por pagar por persona", ["Beneficiario", "Pendiente USD"], rows, money={"Pendiente USD"}, anchos=[30, 16], titulo="Por pagar a vendedores, dirección comercial, referidos y brokers")

def rep_caja(wb, filas, desde, hasta, cats):
    anio = (desde or dt.date.today()).year
    ini = sum(f["monto"] or 0 for f in filas if f["tipo_registro"] == "SALDO_INICIAL" and f["concepto"] == "CAJA_BANCO")
    por = collections.defaultdict(lambda: [0.0] * 12)
    for f in filas:
        if f["fecha"] and f["fecha"].year == anio and f["afecta_caja"] in ("ENTRA", "SALE"):
            por[(f["afecta_caja"], f["tipo_registro"])][f["fecha"].month - 1] += (f["total"] if f["total"] is not None else f["monto"] or 0)
    rows, saldo = [], ini
    ent = [sum(v[m] for (s, _), v in por.items() if s == "ENTRA") for m in range(12)]
    sal = [sum(v[m] for (s, _), v in por.items() if s == "SALE") for m in range(12)]
    acc = []
    for m in range(12):
        saldo += ent[m] - sal[m]
        acc.append(saldo)
    rows.append(["Saldo inicial (banco y cajas al 31/12)", ini] + [None] * 12)
    for (s, t), v in sorted(por.items()):
        rows.append([("Entra: " if s == "ENTRA" else "Sale: ") + t] + [None] + v)
    rows.append(["SALDO al final del mes", None] + acc)
    hoja(wb, "Caja", ["Concepto", "Inicial"] + MESES, rows, money={"Inicial"} | set(MESES), anchos=[42, 14] + [13] * 12, titulo=f"Flujo de caja {anio} (con ITBMS)")

def rep_tarjeta(wb, filas, desde, hasta, cats):
    rows = []
    for f in sorted(filas, key=lambda x: x["fecha"] or dt.date.min):
        if f["tipo_registro"] == "GASTO" and f["medio_pago"] == "TARJETA" and en(f, desde, hasta):
            rows.append([f["fecha"], f["cuenta"], f["referencia"], f["persona"], f["contraparte"], f["descripcion"], f["concepto"], f["total"], f["comprobante"], f["id"]])
    hoja(wb, "Líneas de tarjeta", ["Fecha", "Cuenta", "Referencia", "Persona", "Comercio", "Para qué", "Concepto", "Total", "Comprobante", "id"], rows, money={"Total"},
         anchos=[12, 8, 16, 8, 24, 50, 24, 12, 14, 24], titulo="Gastos con tarjeta, línea por línea")
    mes = collections.defaultdict(lambda: [0.0, 0.0])
    for f in filas:
        if not f["fecha"] or not en(f, desde, hasta):
            continue
        k = f["fecha"].strftime("%Y-%m")
        if f["tipo_registro"] == "GASTO" and f["medio_pago"] == "TARJETA":
            mes[k][0] += f["total"] or 0
        if f["tipo_registro"] == "PAGO_TARJETA":
            mes[k][1] += f["total"] if f["total"] is not None else f["monto"] or 0
    rows = [[k, a, b, b - a] for k, (a, b) in sorted(mes.items())]
    hoja(wb, "Tarjeta: gastos vs pagos", ["Mes", "Gastos con tarjeta registrados", "Pagos de la tarjeta", "Diferencia (pagado sin explicar)"], rows,
         money={"Gastos con tarjeta registrados", "Pagos de la tarjeta", "Diferencia (pagado sin explicar)"}, anchos=[10, 24, 20, 26],
         titulo="Si la diferencia acumulada crece, hay gasto con tarjeta que nadie registró (mira también el mes siguiente: el pago llega después)")

def rep_pendientes(wb, filas, desde, hasta, cats):
    rows = []
    todas = []
    for f in filas:
        e, a = revisar(f, cats, todas + [x for x in filas if x is not f and x["fecha_registro"] <= f["fecha_registro"]])
        for m in e:
            rows.append(["ERROR", f["id"], f["registrado_por"], f["tipo_registro"], f["fecha"], m])
        for m in a:
            if "duplicado" in m or "sin comprobante" in m or "SIN_DETALLE" in m or "factura" in m or "tarifa" in m or "Fecha" in m or "mayor que lo pendiente" in m:
                rows.append(["AVISO", f["id"], f["registrado_por"], f["tipo_registro"], f["fecha"], m])
        if f["via"] != "SKILL":
            rows.append(["AVISO", f["id"], f["registrado_por"], f["tipo_registro"], f["fecha"], "Fila escrita a mano (no por la skill): revisar formato."])
    for tab, d in cats.items():
        for k, rec in d.items():
            if any("POR CONFIRMAR" in txt(v).upper() for v in rec.values()):
                rows.append(["CATALOGO", tab, k, "", None, "Dato por confirmar en el catálogo."])
    hoja(wb, "Pendientes", ["Nivel", "id / catálogo", "Registró", "Tipo", "Fecha", "Qué falta"], rows, anchos=[10, 26, 10, 22, 12, 100], titulo="Lo que hay que corregir o completar en el libro")

REPORTES = {"negocios": rep_negocios, "comisiones": rep_comisiones, "cuadro-financiero": rep_cuadro_financiero, "pyg": rep_pyg, "simon": rep_simon,
            "cobrar-pagar": rep_cobrar_pagar, "caja": rep_caja, "tarjeta": rep_tarjeta, "pendientes": rep_pendientes}

def reporte(nombre, libro, desde=None, hasta=None, salida=None):
    filas, cats = leer_libro(libro)
    for f in filas:
        derivar(f, cats)
    marcar_saldos(filas)
    filas = vivas(filas)
    wb = nuevo_wb()
    for n in (REPORTES if nombre == "todo" else [nombre]):
        REPORTES[n](wb, filas, desde, hasta, cats)
    salida = salida or f"Reporte {nombre} {dt.date.today()}.xlsx"
    wb.save(salida)
    return salida

# ---------------------------------------------------------------- conciliación
def leer_contab(path):
    if path.lower().endswith(".csv"):
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
    else:
        ws = openpyxl.load_workbook(path, data_only=True, read_only=True).worksheets[0]
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
    hi = next(i for i, r in enumerate(rows) if any(re.search(r"fecha", txt(x), re.I) for x in r))
    h = [txt(x).lower() for x in rows[hi]]
    def col(*pats):
        for p in pats:
            for i, x in enumerate(h):
                if re.search(p, x):
                    return i
        return None
    cf, cm = col(r"fecha"), col(r"^monto", r"importe", r"valor", r"total")
    cd, cc = col(r"d[eé]bito", r"cargo"), col(r"cr[eé]dito", r"abono")
    cx = col(r"coment", r"descrip", r"concepto", r"detalle", r"nombre")
    out = []
    for r in rows[hi + 1:]:
        if cf is None or cf >= len(r) or fecha(r[cf]) is None:
            continue
        m = num(r[cm]) if cm is not None else num(r[cd]) - num(r[cc]) if cd is not None else 0
        out.append(dict(fecha=fecha(r[cf]), monto=abs(m), texto=txt(r[cx]) if cx is not None else ""))
    return out

def conciliar(libro, contab, salida=None, dias=5):
    filas, cats = leer_libro(libro)
    filas = vivas(filas)
    cand = [f for f in filas if f["tipo_registro"] not in ("NEGOCIO", "CAMBIO_NEGOCIO", "SALDO_INICIAL") and (f["monto"] or 0) > 0]
    usadas, ok, solo_c = set(), [], []
    for c in sorted(leer_contab(contab), key=lambda x: x["fecha"]):
        best = None
        for f in cand:
            if f["id"] in usadas or not f["fecha"]:
                continue
            for v in {f["monto"], f["total"]}:
                if v and abs(v - c["monto"]) < 0.011:
                    d = abs((f["fecha"] - c["fecha"]).days)
                    if d <= dias and (best is None or d < best[0]):
                        best = (d, f)
        if best:
            usadas.add(best[1]["id"])
            ok.append([c["fecha"], c["monto"], c["texto"], best[1]["id"], best[1]["tipo_registro"], best[1]["descripcion"] or best[1]["negocio_id"], best[1]["persona"] or best[1]["contraparte"]])
        else:
            sug = [f for f in cand if f["id"] not in usadas and any(v and abs(v - c["monto"]) < 0.011 for v in {f["monto"], f["total"]})]
            solo_c.append([c["fecha"], c["monto"], c["texto"], "; ".join(f"{f['id']} ({f['fecha']}: {f['descripcion'] or f['negocio_id']})" for f in sug[:3]) or "Nada en el libro con ese monto: pedir el motivo a quien gastó"])
    solo_l = [[f["fecha"], f["total"] if f["total"] is not None else f["monto"], f["id"], f["tipo_registro"], f["descripcion"] or f["negocio_id"]] for f in cand
              if f["id"] not in usadas and f["afecta_caja"] in ("ENTRA", "SALE") or (f["id"] not in usadas and f["tipo_registro"] == "GASTO")]
    wb = nuevo_wb()
    hoja(wb, "Cuadra", ["Fecha contab.", "Monto", "Texto contabilidad", "id libro", "Tipo", "Motivo según el libro", "Persona / contraparte"], ok, money={"Monto"},
         anchos=[12, 14, 40, 24, 22, 50, 20], titulo="Movimientos que cuadran: el libro da el motivo de cada línea de la contabilidad")
    hoja(wb, "Solo en contabilidad", ["Fecha", "Monto", "Texto contabilidad", "Posibles filas del libro (otra fecha)"], solo_c, money={"Monto"}, anchos=[12, 14, 50, 90],
         titulo="Movimientos de la contabilidad sin fila en el libro")
    hoja(wb, "Solo en el libro", ["Fecha", "Monto", "id", "Tipo", "Motivo"], solo_l, money={"Monto"}, anchos=[12, 14, 24, 22, 60], titulo="Filas del libro que la contabilidad no tiene (o tiene con otro monto)")
    salida = salida or f"Conciliacion {dt.date.today()}.xlsx"
    wb.save(salida)
    return salida, len(ok), len(solo_c), len(solo_l)

# ---------------------------------------------------------------- plantilla
def plantilla(salida):
    wb = nuevo_wb()
    ws = wb.create_sheet("Libro")
    for j, c in enumerate(COLS, 1):
        x = ws.cell(1, j, c)
        x.font, x.fill = estilos()["font"], estilos()["fill"]
        ws.column_dimensions[get_column_letter(j)].width = 14 if c not in ("descripcion", "nota", "cliente") else 36
    ws.freeze_panes = "B2"
    for tab, (hdr, rows) in CAT_TABS.items():
        hoja(wb, tab, hdr, [list(r) for r in rows], anchos=[18] + [28] * (len(hdr) - 1))
    hoja(wb, "Listas", ["lista", "valores"], [[k, ", ".join(v)] for k, v in CAT.LISTAS.items()] + [["tipo_registro", ", ".join(TIPOS)]], anchos=[20, 120])
    hoja(wb, "Columnas", ["columna", "qué va"], [list(c) for c in COLUMNAS], anchos=[22, 110])
    hoja(wb, "Tipos", ["tipo_registro", "área", "entra/sale de caja", "afecta resultado", "obligatorios", "qué es"],
         [[k, v["area"], v["caja"], v["res"], ", ".join(v["req"]), v["txt"]] for k, v in TIPOS.items()], anchos=[26, 12, 14, 14, 70, 70])
    wb.save(salida)
    return salida

# ---------------------------------------------------------------- CLI
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("accion", choices=["plantilla", "preparar", "validar", "reporte", "conciliar"])
    p.add_argument("args", nargs="*")
    p.add_argument("--libro")
    p.add_argument("--catalogos")
    p.add_argument("--desde")
    p.add_argument("--hasta")
    p.add_argument("--salida")
    p.add_argument("--dias", type=int, default=5)
    a = p.parse_args(argv)
    if a.accion == "plantilla":
        print(plantilla(a.args[0] if a.args else "Libro Dproperty - plantilla.xlsx"))
    elif a.accion == "preparar":
        entrada = json.load(open(a.args[0], encoding="utf-8")) if a.args else json.load(sys.stdin)
        if isinstance(entrada, dict):
            entrada = [entrada]
        print(json.dumps(preparar(entrada, a.libro, a.catalogos), ensure_ascii=False, indent=1))
    elif a.accion == "validar":
        filas, cats = leer_libro(a.args[0])
        n = 0
        prev = []
        for f in filas:
            e, w = revisar(f, cats, prev)
            prev.append(f)
            for m in e:
                print(f"ERROR {f['id']}: {m}"); n += 1
            for m in w:
                print(f"AVISO {f['id']}: {m}")
        print(f"{len(filas)} filas, {n} errores")
    elif a.accion == "reporte":
        print(reporte(a.args[0], a.args[1], fecha(a.desde), fecha(a.hasta), a.salida))
    elif a.accion == "conciliar":
        print(conciliar(a.args[0], a.args[1], a.salida, a.dias))

if __name__ == "__main__":
    main()
