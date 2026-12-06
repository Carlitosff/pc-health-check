# 06/12 11:30: IGEV01 05/12 = 366 (+4 desde 362, el último N publicado). Día 7 del RETO 10.000.
# Faltan 9.634 y quedan 26 días (06/12 → 01/01). Ritmo necesario: 371/día. Cumple lo prometido ayer: se abre la casilla 6 con su ventana.
# Novedad visible: vuelven los DRONES (la edición con drones del 03/12 fue el reel con más envíos de la semana) y dibujan "366" → "+1" (un amigo);
# ventana 366 NARANJA con neón '+4'. Gancho en pregunta con 'tú' (la de ayer, en afirmación + calendario, cayó a 253 vistas). Sin premios ni sorteos.
CLOCK = dict(falta="9.634", secs=None, label="26 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
SPOT = dict(sweep=True, nodim=True)
SIGN = dict(lines=["+4", "366"], seg="s1", col="#fb923c", qy=3.1)
DRONES = dict(seg="s3", lines=["366", "+1"], at=[0, 20, 4], w=16)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=41, old=37, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="26")
ADVENT = dict(seg="s2", day=6, last=31, txt="+4", col=0xFFFB923C, y=1120)
FRESH = [dict(idx=365, color="#fb923c", nota="ventana 366, +4, casilla 6 del calendario de adviento, 06/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "MIRA LOS DRONES"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a encender una ventana más? Ayer solo se encendieron cuatro.", cap="¿Me *AYUDAS*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Pasamos de trescientas sesenta y dos a trescientas sesenta y seis, y la última se queda naranja.", cap="De *362* | a *366*: *+4*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Hoy abrimos la casilla seis del calendario. Quedan veintiséis días para Nochevieja.", cap="Casilla *6* | quedan *26 DÍAS*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Y los drones te piden una sola cosa: un amigo, solo uno.", cap="Solo *1 AMIGO*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Faltan nueve mil seiscientas treinta y cuatro. Si cada uno se lo manda a un amigo, mañana te enseño cuántas se encienden.", cap="Faltan *9.634* | Mándaselo a *1 AMIGO*"),
]
