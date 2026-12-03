# 03/12 11:30: IGEV01 02/12 = 345 (= último N publicado, 345; IGEV43 del 02/12 sin dato; Metricool sin dato del 03/12). Día 4 del RETO 10.000.
# Faltan 9.655 y quedan 29 días (03/12 → 01/01). Ritmo necesario: 333/día. +0: se dice tal cual, sin drama.
# Novedad visible: ESPECTÁCULO DE DRONES que dibuja '345' → '690' (lo que pasaría si cada uno trae a 1 amigo). Árbol con las 20 bolas, muñeco '29'.
# Sin premios ni sorteos.
CLOCK = dict(falta="9.655", secs=None, label="29 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
TREE = dict(seg="s2", at=[-3.2, 10.5], s=1, bulbs=20, old=20, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["345", "690"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[1.2, 8.6], s=1.15, sign="29")
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "MIRA LOS DRONES"))
SEGS = [
 dict(id="h", who="nar", say="¿Sabes cuántas ventanas se encendieron ayer en la ciudad? Ninguna.", cap="¿Cuántas se encendieron *AYER*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Seguimos siendo trescientas cuarenta y cinco, y la ciudad está igual que ayer.", cap="Seguimos en *345*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="El árbol aguanta con sus veinte bolas, esperando a que alguien encienda la siguiente.", cap="*20* bolas | esperando la siguiente", hold=.4),
 dict(id="s3", who="nar", cut=True, say="Pero mira lo que dibujan los drones: si cada uno se lo manda a un solo amigo, mañana seríamos seiscientos noventa.", cap="Si cada uno trae *1 AMIGO*: | *345* → *690*", hold=1.4),
 dict(id="cta", who="nar", cut=True, say="Faltan nueve mil seiscientas cincuenta y cinco, y quedan veintinueve días. Mándaselo ahora a un amigo, y mañana te enseño el resultado.", cap="Faltan *9.655* · *29 DÍAS* | Mándaselo a *1 AMIGO*"),
]
