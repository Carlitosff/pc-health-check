# 11/12 11:30: IGEV01 10/12 = 406 (= último N publicado, 406; IGEV43 10/12 sin dato; Metricool sin dato del 11/12). Día 12 del RETO 10.000.
# +0: se dice tal cual, sin drama. La promesa de ayer ('mañana te enseño si llegamos a 416') NO se cumplió: se dice.
# Faltan 9.594 y quedan 21 días (11/12 → 01/01). Ritmo necesario: 457/día.
# Novedad visible (motor v52): LLUVIA DE ESTRELLAS FUGACES (METEORS) por las Gemínidas (IGN: máximo el 14/12 hacia las 15 h, mejores noches
# 13–14 y 14–15, hasta 150/h en el máximo). Mini-meta alcanzable: '+1' (drones '406' → '407?'). Casilla 11. Muñeco '21'.
CLOCK = dict(falta="9.594", secs=None, label="21 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
METEORS = dict(seg="h", until="cta", n=34, size=2.6, gap=0.45)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=81, old=81, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["406", "407?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="21")
ADVENT = dict(seg="s2", day=11, last=31, txt="+1?", col=0xFFFFD166, y=860)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "MI DESEO: +1"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas con un deseo? Ayer no se encendió ni una sola ventana.", cap="¿Me ayudas con un *DESEO*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Seguimos en cuatrocientas seis, y no llegamos a las cuatrocientas dieciséis. Pero mira el cielo.", cap="Ayer *+0* | pero mira el *CIELO*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Llegan las Gemínidas: el domingo y el lunes por la noche caen muchísimas estrellas fugaces.", cap="*GEMÍNIDAS* | domingo y lunes por la noche", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Mi deseo es pequeño: que mañana se encienda una sola ventana. Los drones ya tienen el número.", cap="Mi deseo: *UNA* ventana", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y mañana te enseño si se cumplió. Quedan veintiún días.", cap="Mándaselo a *1 AMIGO* | mañana, ¿*407*?"),
]
