# 05/12 11:30: IGEV01 04/12 = 362 (+7 desde 355, el último N publicado). Día 6 del RETO 10.000.
# Faltan 9.638 y quedan 27 días (05/12 → 01/01). Ritmo necesario: 357/día. Se cumple lo prometido ayer ('mañana encendemos la suya'): el foco enseña las 7 nuevas.
# Novedad visible: CALENDARIO DE ADVIENTO DEL RETO (casillas 5–31, hoy se abre la 5 con '+7'; la 31 en dorado = Nochevieja), ventana 362 VERDE con neón '+7', árbol 37 bolas, muñeco '27'.
# Sin premios ni sorteos.
CLOCK = dict(falta="9.638", secs=None, label="27 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
SPOT = dict(sweep=True, nodim=True)
SIGN = dict(lines=["+7", "362"], seg="s3", col="#4ade80", qy=3.1)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=37, old=30, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="27")
ADVENT = dict(seg="s2", day=5, last=31, txt="+7", col=0xFF4ADE80, y=1120)
FRESH = [dict(idx=361, color="#4ade80", nota="ventana 362, +7, primer día del calendario de adviento, 05/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "LA 362 SE QUEDA VERDE"))
SEGS = [
 dict(id="h", who="nar", say="¿Cuántas ventanas se encendieron ayer en nuestra ciudad? Hoy te lo enseño con un calendario.", cap="¿Cuántas se encendieron *AYER*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Siete. Pasamos de trescientas cincuenta y cinco a trescientas sesenta y dos.", cap="De *355* | a *362*: *+7*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Desde hoy, cada mañana abrimos una casilla de este calendario, hasta Nochevieja. Hoy toca la del cinco.", cap="Cada día, | una *CASILLA* | hasta *NOCHEVIEJA*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Y la ventana trescientos sesenta y dos se queda verde para siempre, con su propio cartel.", cap="La *362* | se queda *VERDE*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="El árbol ya tiene treinta y siete bolas. Faltan nueve mil seiscientas treinta y ocho, y quedan veintisiete días. Mándaselo a un amigo, y mañana abrimos la casilla seis con su ventana.", cap="Faltan *9.638* · *27 DÍAS* | Mándaselo a *1 AMIGO*"),
]
