# 22/12 11:30: IGEV01 21/12 = 441 (+2). Día 23 del RETO 10.000. Faltan 9.559, quedan 10 días (22/12 → 01/01): 956/día.
# Promesa de ayer cumplida: 'mañana sale otro tren con 11 asientos, los que faltan para 450' → TREN de 11 vagones, 2 ya ocupados (los +2) y 9 '?' dorados.
# LECTURA 21/12: la ciudad que CELEBRA (tren lleno) cayó a 147 de alcance; la que PIDE llenar asientos hizo 1.491 (20/12). Hoy vuelve a pedir.
# Novedad visible: la SUPERLUNA asoma tras la ciudad en s3 (ensayo para el jueves 24/12; mañana se dan las horas por ciudad). La TORRE pasa a s1 (bola en el peldaño 10).
CLOCK = dict(falta="9.559", secs=None, label="10 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="cta", fill=.42)
SNOW = dict(seg="h", ground=True)
TRAIN = dict(seg="s2", at=[-3.4, 21], r=4.9, cars=11, empty=9, label="450", hide="s3", hook=[[-3.4, 13.5, 51], [-3.4, 4.4, 21]], shot=[[-3.4, 10.5, 48], [-3.4, 3.2, 21]])
TOWER = dict(seg="s1", at=[3.2, 17], s=1, days=10, span=16, shot=[[2.4, 5.5, 41], [3.1, 6.7, 17]], hide="s2")
SUPERMOON = dict(seg="s3", at=[0, 43, -64], r=13, rise=26, dur=3.6, shot=[[0, 15, 40], [0, 26, -10]])
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=119, old=117, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-2.75, 13.0], s=.85, sign="10")
ADVENT = dict(seg="s1", day=22, last=31, txt="+2", col=0xFF4DE3FF, y=1430)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="SUBE A UN AMIGO AL TREN", rehook=None)
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a llenar este tren? Todavía le faltan nueve pasajeros.", cap="¿Me ayudas a *LLENARLO*?", hold=.2),
 dict(id="s1", who="nar", cut=True, say="Ayer se encendieron dos ventanas, y ya somos cuatrocientos cuarenta y uno. La bola del reloj baja otro peldaño: quedan diez días.", cap="*+2* | somos *441*", hold=.4),
 dict(id="s2", who="nar", cut=True, say="Dos asientos ya tienen dueño. Cada asiento de oro es una persona que nos falta, para llegar a cuatrocientos cincuenta.", cap="Faltan *9* para *450*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Y mira lo que sale por detrás de la ciudad. El jueves es Nochebuena, y llega la superluna.", cap="El jueves, *SUPERLUNA*", hold=.6),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, para que se suba. Y sígueme: mañana te digo a qué hora sale la Luna en tu ciudad.", cap="*9 ASIENTOS* | ¿subes a *ALGUIEN*?"),
]
