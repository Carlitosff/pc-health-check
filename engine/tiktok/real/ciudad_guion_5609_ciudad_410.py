# 18/12 11:30: IGEV01 17/12 = 410 (−1 desde 411). Día 19 del RETO 10.000. Faltan 9.590, quedan 14 días (18/12 → 01/01): 685/día.
# Novedad visible: APAGÓN (DREAM, v59): se va la luz ('así se queda la ciudad sin vosotros') y vuelve ventana a ventana con los 410 de hoy.
# Patinadores de oro: 5 = los que faltan para 415 (no ha entrado nadie: se dice).
CLOCK = dict(falta="9.590", secs=None, label="14 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
DREAM = dict(cut=.75, delay=.1, wave=1.5)
RINK = dict(seg="s2", at=[-3.4, 20.5], r=5, n=7, gold=5, hide="s3", hook=[[0, 12, 47], [0, 12.5, -8]], shot=[[-3.4, 10.5, 38], [-3.4, 3.4, 20]])
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=88, old=88, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["410", "415?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="14")
ADVENT = dict(seg="s1", day=18, last=31, txt="410", col=0xFF4DE3FF, y=1430)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "FALTAN 5"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a que no se apague? Así se queda la ciudad, cuando no estáis.", cap="¿Me ayudas? *SE APAGA*", hold=.2),
 dict(id="s1", who="nar", cut=True, say="Y así se ve hoy, con vosotros. Somos cuatrocientos diez, uno menos que ayer.", cap="Con vosotros: *410*", hold=.6),
 dict(id="s2", who="nar", cut=True, say="En la pista de hielo, los patinadores de oro siguen esperando a alguien. Ahora son cinco.", cap="*5 DE ORO* | sin nombre", hold=.9),
 dict(id="s3", who="nar", cut=True, say="Son las cinco personas que nos faltan, para llegar a cuatrocientas quince.", cap="Faltan *5* para *415*", hold=.9),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y que se quede con un patinador. Quedan catorce días para Año Nuevo.", cap="Mándaselo a *1 AMIGO* | quedan *14 DÍAS*"),
]
