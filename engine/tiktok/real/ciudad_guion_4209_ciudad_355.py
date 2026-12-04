# 04/12 11:30: IGEV01 03/12 = 355 (+10 desde 345, el último N publicado). Día 5 del RETO 10.000.
# Faltan 9.645 y quedan 28 días (04/12 → 01/01). Ritmo necesario: 344/día. Se cumple lo prometido ayer ('mañana te enseño el resultado'): no fueron 690, fueron 355.
# Novedad visible: el foco recorre las 10 ventanas nuevas, la 355 se queda AZUL HIELO con cartel de neón '+10', y el árbol pasa de 20 a 30 bolas. Muñeco '28'.
# Sin premios ni sorteos.
CLOCK = dict(falta="9.645", secs=None, label="28 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
SPOT = dict(sweep=True, nodim=True)
SIGN = dict(lines=["+10", "355"], seg="s3", col="#38d6ff", qy=3.1)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=30, old=20, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="28")
FRESH = [dict(idx=354, color="#38d6ff", nota="ventana 355, +10 tras 3 días parados, 04/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "LA 355 TIENE CARTEL"))
SEGS = [
 dict(id="h", who="nar", say="Ayer os pedí que cada uno trajera a un amigo. ¿Sabes cuántas ventanas se han encendido?", cap="¿Cuántas se encendieron *HOY*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Diez. No fueron seiscientas noventa, pero pasamos de trescientas cuarenta y cinco a trescientas cincuenta y cinco.", cap="De *345* | a *355*: *+10*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="El foco las busca una a una por toda la ciudad, después de tres días a oscuras.", cap="El foco busca | las *10 NUEVAS*", hold=.4),
 dict(id="s3", who="nar", cut=True, say="Y la ventana trescientos cincuenta y cinco se queda azul para siempre, con su propio cartel.", cap="La *355* | se queda *AZUL*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="El árbol ya tiene treinta bolas. Faltan nueve mil seiscientas cuarenta y cinco, y quedan veintiocho días. Mándaselo a un amigo, y mañana encendemos la suya.", cap="Faltan *9.645* · *28 DÍAS* | Mándaselo a *1 AMIGO*"),
]
