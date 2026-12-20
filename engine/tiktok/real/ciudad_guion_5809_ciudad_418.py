# 20/12 11:30: IGEV01 19/12 = 418 (+0). Día 21 del RETO 10.000. Faltan 9.582, quedan 12 días (20/12 → 01/01): 799/día.
# Novedad visible: TREN DE NAVIDAD (TRAIN, v61): 7 asientos dorados vacíos = los 7 que faltan para 425. La bola de la TORRE baja al peldaño 12.
CLOCK = dict(falta="9.582", secs=None, label="12 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
TRAIN = dict(seg="s2", at=[-3.4, 21], r=4.3, cars=7, empty=7, label="425", hide="s3", hook=[[-3.4, 12.5, 48], [-3.4, 4.4, 21]], shot=[[-3.4, 9.5, 45], [-3.4, 3.2, 21]])
TOWER = dict(seg="s3", at=[3.2, 17], s=1, days=12, span=16, shot=[[2.4, 5.5, 41], [3.1, 6.7, 17]], hide="cta")
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=96, old=96, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-2.75, 13.0], s=.85, sign="12")
ADVENT = dict(seg="s1", day=20, last=31, txt="+0", col=0xFFFFC23A, y=1430)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="SUBE A UN AMIGO AL TREN", rehook=None)
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a llenar este tren? Tiene siete asientos vacíos.", cap="¿Me ayudas a *LLENARLO*?", hold=.2),
 dict(id="s1", who="nar", cut=True, say="Ayer no se encendió ninguna ventana nueva. Seguimos siendo cuatrocientos dieciocho, y te lo cuento igual.", cap="*+0* | seguimos *418*", hold=.3),
 dict(id="s2", who="nar", cut=True, say="Cada asiento de oro es una persona que nos falta, para llegar a cuatrocientos veinticinco.", cap="Faltan *7* para *425*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Y la bola del reloj ya ha bajado otro peldaño: quedan doce días para el Año Nuevo.", cap="Quedan *12 DÍAS*", hold=.5),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, para que se suba a este tren. Mañana te enseño cuántos asientos se han llenado.", cap="*7 ASIENTOS* | ¿subes a *ALGUIEN*?"),
]
