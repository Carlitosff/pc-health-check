# 01/12 11:30: IGEV01 30/11 = 340 (+15 desde 325, el último N publicado; dato real de Metricool, 29/11 = 325). Día 2 del RETO 10.000.
# Faltan 9.660 y quedan 31 días (01/12 → 01/01). Ritmo necesario: 312/día.
# Novedad (v42): ÁRBOL DE NAVIDAD en la plaza: crece piso a piso y se le encienden 15 bolas, una por cada seguidor nuevo; al final, la estrella.
# Sigue nevando (SNOW) y el foco recorre las 15 ventanas nuevas. Sin premios ni sorteos.
CLOCK = dict(falta="9.660", secs=None, label="31 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SPOT = dict(sweep=True, nodim=True, shot=[6, 10, 24])
SNOW = dict(seg="h", ground=True)
TREE = dict(seg="s3", at=[-3.2, 10.5], s=1, bulbs=15, shot=[0.4, 3.4, 15.5, 3.1])
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "NUEVO: EL ÁRBOL"))
SEGS = [
 dict(id="h", who="nar", say="¿Eres tú una de las quince ventanas que se han encendido hoy?", cap="¿Eres tú una de las *15*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Ayer éramos trescientas veinticinco, y hoy ya somos trescientas cuarenta.", cap="De *325* | a *340*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="El foco las va encendiendo una a una, mientras sigue nevando sobre la ciudad.", cap="Las *15* nuevas, | una a una", hold=.4),
 dict(id="s3", who="nar", cut=True, say="Y como ya es diciembre, la ciudad estrena su árbol de Navidad, con una bola encendida por cada uno de vosotros.", cap="Una *BOLA* | por cada uno", hold=1.4),
 dict(id="cta", who="nar", cut=True, say="Faltan nueve mil seiscientas sesenta, y quedan treinta y un días. Si cada uno se lo manda a un amigo, mañana el árbol tiene el doble de bolas.", cap="Faltan *9.660* · *31 DÍAS* | Mándaselo a *1 AMIGO*"),
]
