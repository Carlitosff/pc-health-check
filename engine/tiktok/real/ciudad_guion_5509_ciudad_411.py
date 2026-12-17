# 17/12 11:30: IGEV01 16/12 = 411 (−2 desde 413). Día 18 del RETO 10.000. Se dice tal cual, pero el gancho es la PISTA (los ganchos 'se apagaron' dieron 156 de alcance).
# Faltan 9.589, quedan 15 días (17/12 → 01/01): 640/día. Novedad visible: PISTA DE HIELO (RINK, v58) con 4 patinadores dorados = los que faltan para 415.
CLOCK = dict(falta="9.589", secs=None, label="15 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
RINK = dict(seg="s2", at=[-3.4, 20.5], r=5, n=7, gold=4, hide="s3", hook=[[-3.4, 9.5, 41], [-3.4, 5.6, 15]], shot=[[-3.4, 10.5, 38], [-3.4, 3.4, 20]])
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=88, old=88, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["411", "415?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="15")
ADVENT = dict(seg="s1", day=17, last=31, txt="411", col=0xFF4DE3FF, y=1000)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "FALTAN 4"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a llenar la pista de hielo? Se acaba de abrir en la ciudad.", cap="¿Me ayudas a *LLENARLA*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Cada ventana es una persona. Anoche se apagaron dos, y ahora somos cuatrocientas once.", cap="Hoy somos *411*", hold=.4),
 dict(id="s2", who="nar", cut=True, say="Por eso hay cuatro patinadores de oro, que todavía no tienen nombre.", cap="*4 DE ORO* | sin nombre", hold=1.2),
 dict(id="s3", who="nar", cut=True, say="Son las cuatro personas que nos faltan, para llegar a cuatrocientas quince.", cap="Faltan *4* para *415*", hold=.9),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y mañana te enseño quién patina. Quedan quince días para Año Nuevo.", cap="Mándaselo a *1 AMIGO* | quedan *15 DÍAS*"),
]
