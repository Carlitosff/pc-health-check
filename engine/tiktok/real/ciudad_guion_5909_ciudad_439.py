# 21/12 11:30: IGEV01 20/12 = 439 (+21, RÉCORD del reto; el anterior, +20 el 08/12). Día 22 del RETO 10.000. Faltan 9.561, quedan 11 días (21/12 → 01/01): 869/día.
# Promesa de ayer cumplida: 'mañana te enseño cuántos asientos se han llenado' → los 7 y 14 más. Novedad visible: TREN LLENO (TRAIN.full, v62: chispas y pasajeros que saltan),
# árbol con 21 bolas nuevas (96 → 117), mini-meta nueva 450 (faltan 11) para el tren de mañana.
CLOCK = dict(falta="9.561", secs=None, label="11 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
TRAIN = dict(seg="s2", at=[-3.4, 21], r=4.3, cars=7, empty=0, full=True, label="439", hide="s3", hook=[[-3.4, 12.5, 48], [-3.4, 4.4, 21]], shot=[[-3.4, 9.5, 45], [-3.4, 3.2, 21]])
TOWER = dict(seg="s3", at=[3.2, 17], s=1, days=11, span=16, shot=[[2.4, 5.5, 41], [3.1, 6.7, 17]], hide="cta")
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=117, old=96, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-2.75, 13.0], s=.85, sign="11")
ADVENT = dict(seg="s1", day=21, last=31, txt="+21", col=0xFF4ADE80, y=1430)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="SUBE A UN AMIGO AL TREN", rehook=None)
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a sacar otro tren? Este se ha llenado en un solo día.", cap="¿Me ayudas con *OTRO TREN*?", hold=.2),
 dict(id="s1", who="nar", cut=True, say="Ayer se encendieron veintiuna ventanas nuevas, y ya somos cuatrocientos treinta y nueve. Es el mejor día de todo el reto.", cap="*+21* | ¡somos *439*!", hold=.3),
 dict(id="s2", who="nar", cut=True, say="Los siete asientos de oro se llenaron, y subieron catorce personas más que ya no cabían.", cap="Tren *LLENO* | y *14* de pie", hold=.6),
 dict(id="s3", who="nar", cut=True, say="La bola del reloj baja otro peldaño: quedan once días, y faltan nueve mil quinientos sesenta y uno para el diez mil.", cap="Quedan *11 DÍAS*", hold=.5),
 dict(id="cta", who="nar", cut=True, say="Mañana sale otro tren con once asientos, los que faltan para cuatrocientos cincuenta. Mándaselo a un amigo, y que se suba.", cap="*11 ASIENTOS* | ¿subes a *ALGUIEN*?"),
]
