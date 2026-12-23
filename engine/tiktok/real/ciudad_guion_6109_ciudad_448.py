# 23/12 10:00: IGEV01 22/12 = 448 (+7). PRIMERA EDICIÓN con el nombre nuevo (@construimosunaciudad).
# Meta del día (pendiente, visible): el TREN de 11 tenía 9 '?' para 450 → hoy quedan 2 asientos de oro.
# Obligatorio hoy: decir que la cuenta se llama Construimos una ciudad; decir con honestidad que no llegamos a 10.000 en Año Nuevo y que el reto sigue hasta el 15 de enero.
# Novedad visible: DRONES dibujan la nueva fecha '15' 'ENE'. Cuenta atrás al 15/01: 23 días. Se quitan TOWER y ADVENT (eran de Nochevieja).
CLOCK = dict(falta="9.552", secs=None, label="23 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="cta", fill=.42)
SNOW = dict(seg="h", ground=True)
TRAIN = dict(seg="h", at=[-3.4, 21], r=4.9, cars=11, empty=2, label="450", hide="s2", hook=[[-3.4, 10.5, 48], [-3.4, 3.2, 21]], shot=[[-3.4, 10.5, 48], [-3.4, 3.2, 21]])
DRONES = dict(seg="s3", lines=["15", "ENE"], at=[0, 20, 4], w=16)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=126, old=119, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-2.75, 13.0], s=.85, sign="23")
FRESH = []
EXTRA = dict(badge="CONSTRUIMOS UNA CIUDAD", send=None, rehook=None)
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas con los dos últimos asientos de este tren?", cap="Faltan *2* | ¿me *AYUDAS*?", hold=.15),
 dict(id="s1", who="nar", cut=True, say="Esta cuenta ahora se llama Construimos una ciudad, y cada seguidor enciende una ventana. Gracias a los siete de ayer.", cap="Cada seguidor, | una *VENTANA* | somos *448*", hold=.3),
 dict(id="s2", who="nar", cut=True, say="Te debo una verdad: a diez mil no llegamos en Año Nuevo.", cap="A *10.000* | no llegamos en | *AÑO NUEVO*", hold=.3),
 dict(id="s3", who="nar", cut=True, say="El reto sigue hasta el quince de enero.", cap="El reto sigue | hasta el *15 DE ENERO*", hold=.4),
 dict(id="cta", who="nar", cut=True, say="Sígueme y enciende la tuya. Mañana, superluna detrás de la ciudad.", cap="La siguiente, | la *TUYA*"),
]
