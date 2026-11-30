# 30/11 11:30: IGEV01 29/11 = 325 (último dato de Metricool; 26/11 329, 27/11 327, 28/11 327). Último N publicado: 332 (2609, 18/11). Dato real.
# Decisión de Carlos 29/11: la ciudad se publica TODOS LOS DÍAS como marcador del RETO 10.000 ANTES DEL 1 DE ENERO (también si no crece).
# Esta edición: estreno del reto, se dice sin maquillar que se han apagado 7 ventanas (332 → 325). Novedad: los DRONES dibujan '10K' y '2027'.
# Faltan 9.675 y quedan 32 días (30/11 → 01/01). Promesa del reto: si llegamos, en Nochevieja se enciende la ciudad entera. Sin premios ni sorteos.
CLOCK = dict(falta="9.675", secs=None, label="32 DÍAS")  # v41: label sustituye a SIN RELOJ
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
DRONES = dict(seg="s3", lines=["10K", "2027"], at=[-1.5, 20, 4], w=12.5)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s2", "NUEVO RETO: 10.000"))
SEGS = [
 dict(id="h", who="nar", say="¿Nos ayudas a encender diez mil ventanas antes de Año Nuevo?", cap="¿Nos ayudas a encender *10.000*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Cada ventana es una persona que me sigue, y esta semana se han apagado siete: de trescientas treinta y dos, a trescientas veinticinco.", cap="Se apagan *7*: | de *332* a *325*", hold=.4),
 dict(id="s2", who="nar", cut=True, say="Así que hoy empieza el reto: diez mil ventanas antes del uno de enero.", cap="*10.000* antes | del *1 DE ENERO*", hold=.4),
 dict(id="s3", who="nar", cut=True, say="Si llegamos, en Nochevieja se enciende la ciudad entera, y los drones lo celebran.", cap="Si llegamos, | se enciende *TODA*", hold=1.6),
 dict(id="cta", who="nar", cut=True, say="Faltan nueve mil seiscientas setenta y cinco, y quedan treinta y dos días. Si cada uno se lo manda a un amigo, mañana esta ciudad brilla el doble.", cap="Faltan *9.675* · *32 DÍAS* | Mándaselo a *1 AMIGO*"),
]
