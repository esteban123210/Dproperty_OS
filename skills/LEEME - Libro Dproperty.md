# Libro interno Dproperty: instalación y uso

Para Esteban, Silvia Márquez y Sandra Herrera.

## Qué es

Una skill de Claude y una Google Sheet. Silvia y Sandra le cuentan a Claude lo que pasó ("pagamos la cena con el cliente de Ébano con la tarjeta", "nos pagaron el primer 50% de Nayamara 804"). Claude arma la fila con el formato correcto, revisa lo que falta, pide confirmación y la escribe en la hoja. De esa misma hoja salen el cuadro de control de negocios, el control de comisiones, el cuadro financiero, el estado de resultados, el reparto de Simón, lo por cobrar y por pagar, la caja y la conciliación con Nelly y Elmer.

- **Silvia** registra todo lo de oficina.
- **Sandra** registra todo lo de comisiones.
- **Nelly y Elmer** siguen siendo la contabilidad oficial. El libro explica cada línea de su contabilidad.

## Instalación (una vez, la hace Esteban)

### 1. La hoja
1. En Google Drive, con la **cuenta de la empresa** (no una personal): Archivo > Importar > subir `Libro Dproperty 2027 - plantilla.xlsx` > "Reemplazar hoja de cálculo". Quedan las pestañas Libro, Personas, Brokers, Proyectos, Conceptos, Eventos, Cuentas, Listas, Columnas y Tipos.
2. Nombre: **Libro Dproperty 2027**.
3. Compartir solo con Silvia y Sandra como editoras. Simón, si quiere, como lector. La hoja tiene nombres de clientes: no compartir con nadie más.
4. Proteger las pestañas de catálogo (Datos > Proteger hojas y rangos) para que solo Esteban las cambie.
5. Completar en los catálogos lo que dice **POR CONFIRMAR**:
   - últimos 4 dígitos del banco y de la tarjeta
   - quién tiene la tarjeta
   - tarifa de cada broker
   - Diego Apraez y Luz Abril: ¿socios o brokers?
   - desarrolladores que faltan
   - fechas de los eventos 2027

### 2. La skill, en el Claude de Silvia, de Sandra y en el tuyo
1. En Claude: Configuración > Capacidades. Activar **ejecución de código y creación de archivos**.
2. En la misma pantalla, en Skills: **subir `dproperty-libro.zip`**. Si la organización lo permite, el dueño de la cuenta puede activarla para todos.
3. En Configuración > Conectores: conectar **Google Drive** con la cuenta que tiene acceso a la hoja.
4. Probar: "Usa la skill dproperty-libro. Lee la hoja Libro Dproperty 2027 y dime cuántas filas tiene."

Si el conector no puede escribir en la hoja, la skill igual funciona: entrega la fila lista para pegar en la primera fila vacía de la pestaña Libro.

### 3. Carga inicial (antes del 10 de enero)
1. **Saldos al 31/12/2026:** pedir a Elmer el balance al 31/12. Reemplazar la caja provisional ($328.733,93 al 15/12) y confirmar lo por pagar a Juan Londoño ($131.383) y a los vendedores.
2. **Negocios en proceso:** el archivo `Carga inicial 2027 - PRIVADO.xlsx` (se manda aparte, no va en el zip) trae 465 negocios "En proceso" del archivo de Sandra, ya en el formato del libro. La pestaña Revisar dice qué le falta a cada uno. Lo principal:
   - 130 reservas sin unidad, casi todas de Costa del Este y San Francisco
   - 153 sin origen del cliente
   - "cobrado antes de 2027" sacado del control de comisiones: está para 238 negocios y vacío en 227 (Bioma no se pudo leer)

   Sandra lo revisa y lo pega en la pestaña Libro.

## Uso diario

Abrir Claude y hablar normal. La primera vez en cada conversación: "Usa la skill del libro Dproperty".

**Silvia, ejemplos:**
- "Luz pagó 340 con la tarjeta en Maito el 18, cena con el comprador de Ébano 19C."
- "Pagué la luz de enero, Naturgy, 287 con transferencia."
- "Llegó el estado de la tarjeta de enero" (y subir el PDF o la foto): Claude arma una fila por línea y marca las que nadie ha explicado.
- "Dame el cuadro financiero de enero."

**Sandra, ejemplos:**
- "Venta nueva: Boreal 16 B1, cliente Diana Olaya, 227.232, comisión 5%, sin broker, vendió LAL con FP 60/40, al 50%."
- "Entró el primer 50% de Nayamara 804, 10.404 más ITBMS, transferencia 123456." Claude responde cuánto hay que pagarle a cada uno.
- "Ya le pagué a Luciano lo de Nayamara 804, factura 88."
- "Dame el cuadro de control de negocios" o "¿qué le debemos a cada vendedor?"

**Esteban:** "Dame todos los reportes de marzo", "¿cómo vamos contra el reparto de Simón?", "Concilia con este mayor de Nelly."

## Reglas del libro

1. **Lo que no está en el libro no pasó.** No se paga una comisión, un reembolso ni la tarjeta sin su fila.
2. **Nunca se edita ni se borra una fila.** Se anula y se registra la correcta (Claude lo hace).
3. **Cada línea de la tarjeta lleva su motivo en 7 días.** Si no, queda como "gasto sin detalle" y sale en los pendientes.
4. **No se paga a un broker sin su factura.** Las excepciones las aprueba Simón.
5. **Cierre el día 10 de cada mes:** Silvia carga la tarjeta, Sandra revisa cobros y pagos, Claude concilia con Nelly y Elmer, y Esteban recibe el resumen.

## Lo que la skill no puede hacer

- No impide que alguien edite la hoja a mano. Lo detecta: cada fila escrita por la skill dice "SKILL" en la columna `via`, y el reporte de pendientes muestra las que no. El historial de versiones de Google muestra quién cambió qué.
- No reemplaza a Nelly y Elmer: el libro es control interno.
- Si el catálogo dice algo equivocado (por ejemplo, la tarifa de un broker), los cálculos salen equivocados. Mantener los catálogos al día es tarea de Esteban.
