# 16/12 11:30: IGEV01 15/12 = 413 (+2 desde 411). Día 17 del RETO 10.000. Vuelven las 2 ventanas que se apagaron ayer; el 415 sigue a 2.
# Faltan 9.587, quedan 16 días (16/12 → 01/01): 599/día. Novedad visible: el TRINEO (SLEIGH, v57) ensaya y cruza por delante de la superluna.
CLOCK = dict(falta="9.587", secs=None, label="16 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
SUPERMOON = dict(seg="s2", at=[0, 43, -64], r=13, rise=8, dur=2.0, shot=[[0, 15, 40], [0, 26, -10]])
SLEIGH = dict(seg="s2", y=24.6, z=-18, span=27, dur=6.4, n=3, s=1.25, delay=.2)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=88, old=86, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["413", "415?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="16")
ADVENT = dict(seg="s1", day=16, last=31, txt="+2", col=0xFF4ADE80, y=1000)
FRESH = []
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "FALTAN 2"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas con las dos que faltan? Porque anoche, pasó algo bonito.", cap="¿Me ayudas? *FALTAN 2*", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Las dos ventanas que se habían apagado, se han vuelto a encender. Somos cuatrocientos trece.", cap="Han *VUELTO* | somos *413*", hold=.4),
 dict(id="s2", who="nar", cut=True, say="Y mira quién está ensayando la ruta por encima de la ciudad, para Nochebuena.", cap="¿*QUIÉN* pasa por ahí?", hold=1.4),
 dict(id="s3", who="nar", cut=True, say="No quiero que se salte ninguna casa. Para las cuatrocientas quince, nos faltan dos personas.", cap="Faltan *2* para *415*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y mañana te enseño si se han encendido. Quedan dieciséis días para Año Nuevo.", cap="Mándaselo a *1 AMIGO* | quedan *16 DÍAS*"),
]
