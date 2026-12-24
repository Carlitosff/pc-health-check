# 24/12 10:00: IGEV01 23/12 = 448 (+0, dato del 23 aún parcial: no se menciona ganancia). Meta 10.000, faltan 9.552, quedan 22 días.
# Meta pequeña pendiente (NUEVA PIEZA): PUENTE A MEDIAS; faltan 12 tramos = 12 personas para 460. Sustituye al tren (repetido 4 veces, 178 vistas ayer).
# COMPROMISO: la superluna detrás de la ciudad (prometido el 22 y el 23/12). Trineo cruzando la Luna: es Nochebuena.
CLOCK = dict(falta="9.552", secs=None, label="22 DÍAS")
SUPERMOON = dict(seg="h", at=[0, 41, -64], r=12, rise=12, dur=6)
BRIDGE = dict(seg="h", n=12, have=0, tu="s2", hide="cta", shots=dict(h=[[4.2, 16.5, 47], [0, 2.4, 28]], s1=[[0, 12, 48], [0, 15, 0]], s2=[[5.3, 8.4, 42.6], [.1, 2.7, 34.6]], s3=[[0, 7, 50], [0, 19, 0]]))
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=126, old=126, shot=[0.4, 3.4, 15.5, 3.1])
SLEIGH = dict(seg="s3", y=27.5, z=-22, span=24, dur=3.4, n=4, s=1, delay=.2)
FRESH = []
EXTRA = dict(badge="CONSTRUIMOS UNA CIUDAD", send=None, rehook=None)
assert 460 - 448 == 12 and 10000 - 448 == 9552
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a terminar este puente?", cap="Faltan *12* | ¿me *AYUDAS*?", hold=.2),
 dict(id="s1", who="nar", cut=True, say="Cada persona que sigue esta cuenta construye un trozo de la ciudad.", cap="1 seguidor = | un *TROZO*", hold=.3),
 dict(id="s2", who="nar", cut=True, say="Faltan doce piezas para cruzar. Una puede ser la tuya.", cap="Esta pieza | es la *TUYA*", hold=.5),
 dict(id="s3", who="nar", cut=True, say="Y mira qué superluna sale hoy detrás de la ciudad. Feliz Nochebuena.", cap="*SUPERLUNA* | de Nochebuena", hold=.4),
 dict(id="cta", who="nar", cut=True, say="Sígueme y pon tu pieza. Queremos ser diez mil antes del quince de enero.", cap="Pon | *TU PIEZA*"),
]
