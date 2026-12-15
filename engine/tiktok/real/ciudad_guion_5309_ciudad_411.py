# 15/12 11:30: IGEV01 14/12 = 411 (−2 desde 413, el último N publicado). Día 16 del RETO 10.000.
# El deseo 415 NO se cumplió: se han apagado 2 ventanas. Se dice tal cual. Faltan 9.589 y quedan 17 días (15/12 → 01/01): 564/día.
# Novedad visible: la SUPERLUNA (real el 24/12) 'ensaya' y sube por detrás de la ciudad. Mini-meta: 415 (faltan 4). Muñeco '17', casilla 15.
CLOCK = dict(falta="9.589", secs=None, label="17 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
SUPERMOON = dict(seg="s2", at=[0, 43, -64], r=13, rise=28, dur=3.6, shot=[[0, 15, 40], [0, 26, -10]])
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=86, old=85, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["411", "415?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="17")
ADVENT = dict(seg="s1", day=15, last=31, txt="411", col=0xFF4DE3FF, y=1000)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "FALTAN 4"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a encender dos ventanas? Porque anoche, se apagaron.", cap="Anoche se *APAGARON 2*", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Éramos cuatrocientos trece, y ahora somos cuatrocientos once. También te enseño los días malos.", cap="De *413* a *411*", hold=.4),
 dict(id="s2", who="nar", cut=True, say="Pero mira lo que asoma por detrás: la superluna ya está ensayando para Nochebuena.", cap="Ensaya la *SUPERLUNA*", hold=1.2),
 dict(id="s3", who="nar", cut=True, say="Quiero recibirla con cuatrocientas quince ventanas encendidas, y nos faltan cuatro personas.", cap="Faltan *4* para *415*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y mañana te enseño si se han encendido. Quedan diecisiete días para Año Nuevo.", cap="Mándaselo a *1 AMIGO* | quedan *17 DÍAS*"),
]
