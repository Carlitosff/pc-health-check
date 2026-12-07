# 07/12 11:30: IGEV01 06/12 = 377 (+11 desde 366, el último N publicado). Día 8 del RETO 10.000.
# Faltan 9.623 y quedan 25 días (07/12 → 01/01). Ritmo necesario: 385/día. Cumple lo prometido ayer ('mañana te enseño cuántas se encienden'): +11, el mejor día desde el 30/11.
# Novedad visible: el foco recorre las 11 nuevas una a una, ventana 377 MORADA con neón '+11', drones '+11' → '377', casilla 7 del adviento, árbol 52 bolas.
CLOCK = dict(falta="9.623", secs=None, label="25 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
SPOT = dict(sweep=True, nodim=True)
SIGN = dict(lines=["+11", "377"], seg="s1", col="#a78bfa", qy=3.1)
DRONES = dict(seg="s3", lines=["+11", "377"], at=[0, 20, 4], w=16)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=52, old=41, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="25")
ADVENT = dict(seg="s2", day=7, last=31, txt="+11", col=0xFFA78BFA, y=1120)
FRESH = [dict(idx=376, color="#a78bfa", nota="ventana 377, +11, casilla 7 del calendario de adviento, 07/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "MIRA LOS DRONES"))
SEGS = [
 dict(id="h", who="nar", say="¿Ves estas once ventanas nuevas? Las habéis encendido vosotros en un solo día.", cap="*+11* en un día", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Ayer os pedí un amigo cada uno, y pasamos de trescientas sesenta y seis a trescientas setenta y siete.", cap="De *366* | a *377*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Es el mejor día de la última semana. Hoy abrimos la casilla siete del calendario.", cap="Casilla *7* | quedan *25 DÍAS*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Los drones lo celebran, pero todavía estamos muy lejos de diez mil.", cap="Aún *MUY LEJOS*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Faltan nueve mil seiscientas veintitrés. ¿Me ayudas a superar las once de hoy? Mándaselo a un amigo, y mañana te enseño el número.", cap="Faltan *9.623* | Mándaselo a *1 AMIGO*"),
]
