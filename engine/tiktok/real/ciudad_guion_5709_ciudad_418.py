# 19/12 11:30: IGEV01 18/12 = 418 (+8 desde 410). Día 20 del RETO 10.000. META 415 CUMPLIDA. Faltan 9.582, quedan 13 días (19/12 → 01/01): 737/día.
# Novedad visible: TORRE DEL RELOJ (TOWER, v60): bola dorada que baja un peldaño al día hasta Nochevieja. Los 5 patinadores de oro ya tienen dueño (mark ♥).
# +8 = mejor día desde el +20 del 08/12 (comprobado: 09/12 +7, 10 +0, 11 +1, 12 +3, 13 +3, 14 −2, 15 +2, 16 −2, 17 −1).
CLOCK = dict(falta="9.582", secs=None, label="13 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
TOWER = dict(seg="s3", at=[3.2, 17], s=1, days=13, span=16, hook=[[2.4, 5.5, 43], [2.4, 6.6, 17]], shot=[[2.4, 5.5, 41], [3.1, 6.7, 17]], hide="cta")
RINK = dict(seg="s2", at=[-3.4, 20.5], r=5, n=7, gold=5, mark="♥", hide="s3", shot=[[-3.4, 10.5, 38], [-3.4, 3.4, 20]])
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=96, old=88, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-2.75, 13.0], s=.85, sign="13")
ADVENT = dict(seg="s1", day=19, last=31, txt="+8", col=0xFF4ADE80, y=1430)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=None)
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a que baje la bola? En la ciudad ya está puesto el reloj de Nochevieja.", cap="¿Me ayudas con *LA BOLA*?", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Ayer se encendieron ocho ventanas, el mejor día en más de una semana. Ya somos cuatrocientos dieciocho.", cap="*+8* | ya somos *418*", hold=.4),
 dict(id="s2", who="nar", cut=True, say="Y los cinco patinadores de oro que esperaban a alguien, por fin tienen dueño.", cap="Ya tienen *DUEÑO*", hold=.8),
 dict(id="s3", who="nar", cut=True, say="La bola baja un peldaño cada día, y la última noche del año, llegará hasta abajo.", cap="Baja *1 AL DÍA*", hold=.8),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo: faltan siete para cuatrocientos veinticinco, y quedan trece días.", cap="Faltan *7* para *425* | quedan *13 DÍAS*"),
]
