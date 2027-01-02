# SERIE "PACO Y LA CIUDAD" — biblia y manual (desde 24/12/2026)
Carlos validó el capítulo 1 el 24/12. Desde el 26/12 (orden de Carlos del 25/12) son 3 VÍDEOS AL DÍA, mínimo 2, todos en este estilo 3D:
REPARTO DESDE EL 29/12 (órdenes de Carlos del 27 y 29/12; anula gag + truco + capítulo):
- 13:00 A: "¿SABÍAS QUE...?" (15-24 s): dato real y raro, o truco sin calculadora que abra con "¿Sabías que puedes saber...?". Dos fuentes. CTA hablado: mandárselo a alguien concreto o seguir.
- 17:30 B: truco estrella de calculadora con historia (18-24 s). CTA hablado: mandárselo a alguien concreto.
- 20:15 C: vídeo de seguidores, la primera frase SIEMPRE "¿Y si...?" (15-25 s; alternar META, CIUDAD y CURIOSIDAD REAL) con Paco, la abuela y la ciudad. Los líos de Paco se integran aquí; ya no hay capítulo aparte.
No se le envían los vídeos a Carlos: solo un resumen breve.

## Qué es
Mini serie de comedia y tensión en 3D. Paco (obrero: casco amarillo, bigote, bufanda roja, chaleco) construye la ciudad y cada día le cae un lío. Carlos rechazó los vídeos anteriores porque "no me los trago, me falta chicha": prohibidas las diapositivas, tarjetas, emojis sueltos y la voz leyendo sobre un fondo.

## Subtítulos completos (Carlos, 25/12) — OBLIGATORIOS en los 3 vídeos
- TODO lo que dice la voz va escrito, literal y sincronizado, en bloques de 2-4 palabras con la palabra que suena en amarillo. Ya no valen los rótulos que resumen (`capt`/`capAt`/`cap()`: no usarlos).
- Lo hace solo `cap02/subs.js`: lee `text` y `tl` de tl.json y se pinta con `subs(t, capY)` en part3.js. `capY` = altura por frase (1450-1640). `mk.sh` ya lo incluye.
- Comprobar en la hoja de pruebas que no tapan caras ni el botón de seguir y que se leen todas las frases.

## Personajes
- PACO: valiente, bruto e ingenioso; arregla todo con lo primero que pilla. No habla; se le lee en la cara.
- ABUELA CARMEN: serena pase lo que pase, siempre con la cazuela de croquetas. Es el contrapunto cómico.
- EL CONDUCTOR del autobús 24 "A CASA": en pánico permanente.

## Reglas de cada capítulo
1. Peligro o problema VISIBLE en el fotograma 0, con rótulo ya puesto. Sin saludo, resumen ni introducción.
2. Problema → intento → intento más absurdo → sorpresa → corte en el peor momento. Cada 2 s pasa algo nuevo (cap. 1: 14 planos en 28 s).
3. Se entiende sin haber visto el anterior (una frase de contexto como mucho) y sin sonido.
4. Resuelve pronto (primeros 8-10 s) lo que quedó pendiente y abre un lío nuevo. Nunca engañar: lo prometido se cumple.
5. 20-30 s. Frases de voz de 3 a 10 palabras. Humor de situación, nada de violencia, sangre ni crueldad.
6. No repetir la mecánica del puente: cambiar escenario, objeto y tipo de problema. Escenarios: noria, metro, puerto, grúa, azotea, plaza, estadio, túnel, globo.
7. Escena, personajes y chistes propios. Nada de marcas ni personajes ajenos.

## El seguidor cuenta
Cada seguidor nuevo es un tablón (o la pieza que toque) para Paco. Usar SOLO la cifra real de Metricool; si hay cero o no hay dato, no decir cifra ni agradecer nada. No inventar comentarios ni prometer cumplir lo que pidan.

## Cómo se hace (carpeta por capítulo: engine/serie/capNN)
- Trabajar en una copia fuera del repo: `cp -r engine/serie/cap01 /home/claude/capNN; cd /home/claude/capNN; ln -sfn /home/claude/tiktok/real/v3d/node_modules node_modules` (antes, `bash engine/setup.sh`).
- `voz.py`: frases y pausas → voz.wav y tl.json (tiempos). Whisper falla en frases muy cortas sueltas; vale lo que entienda en la mezcla final (`w.py`).
- `ep1.js`: escena Three.js, personajes (`person()`, `face()`), `cuts` = planos, posición por plano, cámaras `C`, subtítulos `capt`/`capAt` (los ids de voz deben coincidir).
- `node film.mjs st 0 1.5 3 > ev.txt`: fotogramas de prueba st_*.jpg (la 1.ª línea de ev.txt es EV, que usa son.py). `montage` y mirarlos.
- `son.py`: música, efectos y mezcla → mix.wav. Los eventos van atados a EV.
- Render, 2 procesos a la vez (~6,5 min): `node film.mjs v 0 420 p1.mp4 & node film.mjs v 420 <total*30> p2.mp4 & wait`; unir con concat `-c copy` y añadir audio con `-c:v copy -c:a aac`.
- El mp4 debe pesar menos de 45 MB.

## Errores ya vistos
- Luces demasiado fuertes queman las caras: PointLight interior ≤ 3.
- El sprite "?" y los halos tapan la cámara en primeros planos: ocultarlos.
- `ang` de face(): positivo = decidido/enfado; negativo = miedo. Las cejas de Paco no pueden subir (atraviesan el casco).
- Cuando Paco está tumbado, la cabeza va a rotation.x -1.5 para que se le vea la cara.
- Subtítulos en y=1450 (1565 si tapan a Paco); cronómetro en y=330; nada importante por debajo de y=1650.

## Continuidad
- CAP. 1 (24/12, 20:15): Nochebuena. El autobús 24 va sin frenos hacia un puente roto. Paco pone 2 tablones, el sofá y el árbol; falta 1 pieza y se tumba él de puente. Corte con el autobús a 0,1 s. PROMESA: "Mañana, el final".
- CAP. 2 (25/12, 20:15, 29,5 s, 21 planos): "La noria". Paco aguanta el peso, el autobús frena en una montaña de nieve, no se cae ni una croqueta y todos cenan en la plaza (promesa del cap. 1 cumplida en 9,6 s). Paco monta una noria de celebración, le sobra un tornillo y la noria se suelta con la abuela y el conductor dentro. Rompe la valla de Paco; él se mete dentro y la frena corriendo al revés como un hámster; la abuela le ofrece una croqueta, se distrae, la noria arranca, se acaba la calle, salta por la rampa y vuela sobre el mar con Paco colgado (y la croqueta en la mano). Corte: cae hacia el barco de un pescador que mira hacia arriba. PIEZA: un tornillo. PROMESA: "Mañana, el aterrizaje".
- CAP. 3 (26/12, 20:15, 28,3 s, 16 planos): "La isla". La noria cae de pie justo detrás del barco del pescador y encaja: queda un barco de vapor con noria de rueda (promesa cumplida en 3 s, todos bien a los 7,9 s; Paco cae en brazos del pescador). Al amanecer paran a desayunar en una isla; huele a croquetas, la isla abre un ojo y es una BALLENA. Paco le da una croqueta con la caña, le encanta (el conductor acaba encima del chorro), quiere toda la cazuela y la engancha con la lengua. La abuela no la suelta; Paco y el conductor tiran de ella; la palmera se parte. Corte: resbalan hacia la boca. PIEZA: un flotador. PROMESA: "Mañana, abuela contra ballena".
- CAP. 4 (27/12, 20:15, 26,9 s, 16 planos): "El ascensor". La abuela mira fijo a la ballena, la ballena suelta la cazuela, llora y pide perdón (promesa cumplida a los 6 s). La ballena los acerca a tierra. La abuela vive en el piso 30 y el ascensor no funciona; Paco encaja una cuchara de palo en el botón de subir y el de BAJAR sale volando. El ascensor pasa el 10, el 20 y el 30 (se ve al pescador y a la churrera), revienta la azotea y queda colgado de la antena. La abuela le da una croqueta a Paco. Corte: la antena se suelta y la cabina cae. PIEZA: un botón. PROMESA: "Mañana, la bajada".
- BAJADA CUMPLIDA (28/12, 20:15, vídeo C, 20,9 s): la cabina cae, un cojín no basta y 452 cojines (uno por seguidor) la paran. Todos bien a los 6-8 s y la croqueta vuelve a la cazuela. Hilo del ascensor cerrado: ya no hace falta acabar en suspense. No repetir ascensor que cae.

## Metas y promesas de seguidores (NO cambiarlas después; se cumplen en el vídeo de las 20:15 del día siguiente a alcanzarlas, dando las gracias)
- 500: la abuela estrena ASCENSOR NUEVO dorado (muro de 500 piezas acabado).
- 1.000: ESTADIO DE CROQUETAS con 1.000 seguidores en las gradas y una croqueta gigante.
- 10.000: la CIUDAD DESPEGA.
- 750, 1.500, 2.000, 3.000 y 5.000: sin promesa todavía.
Preguntas C ya usadas (no repetir en 14 días): 28/12 "¿Cuántos seguidores paran un ascensor?" + "¿Y si llegamos a 500?" (mezcla de QUÉ PASARÍA SI y META).
Dato del día: 452 seguidores (27/12), faltan 48.

- 29/12 "¿Y si os subís todos, uno encima de otro?" (CIUDAD): 466 seguidores, faltan 34 para 500. No añade promesa nueva; en el texto se recuerda la de 500.
Dato: 466 seguidores (28/12, +14 en un día).
- 30/12 "¿Y si la gravedad se apagara cinco segundos?" (CURIOSIDAD REAL, primera muestra propia): sin promesa nueva; el texto recuerda que faltan 35 para 500. Cerca de este tema: la Tierra que frena (extra del 29/12). No repetir gravedad ni giro de la Tierra hasta el 13/01.
Dato: 465 seguidores (29/12, −1), faltan 35. Siguiente C: META o CIUDAD (los tipos con cifra tocan el 31/12).

- 31/12 "¿Y si coméis las uvas todos juntos?" (CIUDAD, con corte real 462 → 500): sin promesa nueva. "Te guardo tus uvas" = los 38 cuencos dorados con hueco que se ven en la plaza; al llegar a 500 conviene enseñarlos llenos en el vídeo del ascensor dorado.
Dato: 462 seguidores (30/12, −3), faltan 38. No repetir uvas ni campanadas hasta el año que viene. Siguiente C: CURIOSIDAD REAL o META.

- 1/1 "¿Y si Paco no se corta el bigote en un año?" (CURIOSIDAD REAL). PROMESA NUEVA Y VIVA TODO 2027: el bigote de Paco crece un poco en cada vídeo hasta el 31/12. Lo hace solo `mkPaco()` en base/base.js según la fecha (`BIG`, de x1 a x2,1); no quitarlo ni cortárselo sin contarlo. Conviene recordarlo de vez en cuando (p. ej. cada mes, con la regla).
Dato: 460 seguidores (31/12, −2), faltan 40. No repetir bigote/pelo como tema hasta el 15/01. Siguiente C: META o CIUDAD.
- 2/1 "¿Y si empujáis todos la casa de la abuela?" (CIUDAD): la casa llega a la playa mirando al revés. PROMESA AÑADIDA A LA DE 500: entre todos se gira la casa y Carmen ve el mar. Al llegar a 500, el C del día siguiente enseña las dos cosas: casa girada + ascensor dorado (y los 38 cuencos llenos).
Dato: 461 seguidores (1/1, +1), faltan 39. No repetir mover/empujar edificios hasta el 16/01. Siguiente C: CURIOSIDAD REAL (sin gravedad ni giro de la Tierra hasta el 13/01) o META.
- IDEA GUARDADA para después del 13/01 (es gravedad): "¿Y si cavaras un túnel hasta el otro lado del mundo?" (desde España se sale cerca de Nueva Zelanda; contrastar los 38-42 min de caída).

## Pendiente de cumplir
- El bigote de Paco crece todo 2027 (prometido el 1/1, lo hace base.js solo).
- Nada más con fecha.
- DESDE EL 1/1/2027: rehacer las cuentas de los trucos que dependan del año (besos/bobos, pie, edad).
- El truco de la moneda (prometido el 28/12) se cumplió el 29/12 a las 13:00. Al llegar a 500, el C del día siguiente estrena el ascensor dorado.

## Personajes y decorados añadidos
- EL PESCADOR (cap. 2): chubasquero amarillo, barba blanca, calma total hasta que le cae algo encima.
- Decorado del cap. 2 en `cap02/part2.js`: plaza con ayuntamiento, calle de casas de colores (z 0..236), noria con 6 cabinas, valla que se rompe, rampa, mar con olas, barco. Reutilizable.

- EL CUÑADO (gag 26/12): polo rosa, tupé, gafas de sol en la frente, jersey azul al cuello. Aparca de oído. Su coche: rosa con rayas, matrícula CUÑAO 1. Los coches de Paco: PACO 1.
- LA CHURRERA (truco 26/12): dos moños, gorro blanco, delantal rojo. A Paco le gusta y no se atreve a pedirle el teléfono (hilo que se puede retomar).
- LA BALLENA (cap. 3): isla con palmera y arena encima, ojos con párpados, boca, lengua, cola. `cap03/escena.js`, grupo W3; `isl(q,x,z)` coloca a un personaje encima.
- Decorados nuevos: calle con coches aparcados, fuente con pato y grúa (aparca); plaza de noche con churrería y mesa (telefono); mar de noche y de amanecer, barco-noria (cap03).

- EL PRIMO TARDÓN (gag 27/12): pelo naranja de punta, pecas, jersey verde. Siempre dice "cinco minutos". `mkPri()` en sueltos/20261227_cinco. También hay un pingüino con bufanda, pájaro con nido y pollitos.
- PACO Y LA CHURRERA: el 27/12 le pide un beso, ella le tira un cubo de agua y luego le lanza un beso. El hilo sigue abierto.
- Decorados nuevos: calle con reloj, invierno y primavera, baño, pared de calcetines, nevera (cinco); balcón con cesta de grúa al atardecer (besos); rascacielos de 30 pisos, portal, panel de botones, cabina de ascensor, ciudad desde la azotea (cap04).

- LA VACA (A, 28/12): cabeza de person() con morro rosa, cuernos, cencerro y lengua `VA.len`; siempre impasible. Decorado: prado con granero, silo, valla y mesa de picnic (`20261228_vaca/a.js`). Tostadora, tostadas, cubo de agua, monigote de papel.
- LAS 30 EX (B, 28/12): `mkEx(i)`, abuelas distintas, en tres barcos. Decorado: muelle al atardecer con faro, mar, barril con vela, cartera de fotos en acordeón (`20261228_ex/a.js`).
- PIEZAS = SEGUIDORES (C, 28/12): `piezas(n,w,h,d)` = InstancedMesh de cojines con cara, uno por seguidor. También muro de 500 huecos, cabina dorada, estadio de 1.000 e isla-ciudad con cohetes (`20261228_ysi/b.js`).

- LA TÍA LOLI (B, 29/12): madre del primo tardón, rulos, bata rosa, brazos cruzados. `mkLoli()` en `20261229_madre`. El primo tiene 43 años y va de fiesta (corbata en la cabeza, americana de lentejuelas). También un gallo, 7 copas, cama infantil, sillón con lámpara y salón de madrugada con árbol.
- COCINA CON MONTAÑA DE PLATOS (A, 29/12): `pila()` y `pilas()` en `20261229_moneda`; fregadero con espuma, turbante y bola de cristal, puños gigantes (`puno()` en base/ext.js), gotas de sangre con cara.
- TORRE DE SEGUIDORES (C, 29/12): 466 personas en InstancedMesh, `pon(i,x,y,z,ry,rz)`; plaza con rascacielos, dos torres de hierro, nubes, avión del conductor, cazuela con globos (`20261229_torre`).

- NUTRIAS (A, 30/12): `mkNut(color,{s})` = person() con pelo, hocico, bigotes, barriga y cola; `tum(q,x,z,t)` tumba a cualquiera boca arriba flotando (cabeza al fondo, cámara alta). También mar turquesa con costa, mar de amanecer, algas `kelp()`, flotador flamenco y ojos cerrados de verdad (`eye:0` dibuja el arco). `20261230_nutrias`.
- LA SUEGRA DEL CUÑADO (B, 30/12): `mkSue()`, cardado lila, perlas y cuello de pelo. EL JARRÓN CON CARA: `mkJa()`, un diente, ojos desiguales, lazo; el regalo que nadie quiere (puede volver). Decorado: jardín nevado con casa amarilla, mesa y muñeco de nieve. Los siete dueños anteriores en fila (`FILA`). `20261230_suegra`.
- PLAZA DE CASAS DE TRES PISOS (C, 30/12): escala 1 m = 2,3 unidades, regla de 10 m, fuente, autobús 24 volando, comba, toldo de churros, patito, palomas y reloj de cuenta atrás `reloj(t)`. `20261230_gravedad`.

- DANESES (A, 31/12): `mkDan(i)`, tres rubios con jersey de rombos y gorro de fiesta; casa danesa con sofá rojo, banderines y ventana con casas de colores. EDIFICIO EN SECCIÓN de 5 pisos (`BL`, suelo k a y=-8k, `TAP` = trozo de suelo que se rompe, `yP(t)` = caída de Paco): reutilizable para cualquier cosa que atraviese casas. Bañera con espuma, discoteca del cuñado, tarta 2027, flotador de pato. `20261231_salto`.
- SÚPER CON CINTA DE CAJA (B, 31/12): estanterías instanciadas, cinta que se mueve, uvas/botellas/pescado, LA CAJERA DEL CHICLE `mkCaj()` (pelo morado, cascos, globo de chicle `q.bub`), teléfono rojo antiguo `TEL` con auricular `AUR`, corazones `COR`, pensamiento `PEN`. `20261231_llamame`.
- PLAZA DEL RELOJ (C, 31/12): torre con campana, 500 sitios (`PX`, `HUE` = huecos vacíos, `GEN` = seguidores), gente instanciada con MOFLETES (`pon(...,ch)`), `mof/hin` = mofletes de los protagonistas, 5.544 uvas de verdad en InstancedMesh, Luna con cráteres y Tierra con textura. `20261231_uvas`.

- COCINA CON ESTANTE, DORMITORIO DE TECHO BAJO Y PARED DE MEDIR (A, 1/1): `alto(P,k)` estira o encoge el cuerpo sin deformar la cabeza (k 0,5-2,7); `ventana()` día/noche y `noche(n)`; sacos con la hora; columna vertebral `COL`; tupé aplastable `TUP`. `20270101_altura`.
- BAR DE CHURROS POR DENTRO (B, 1/1): barra, botellas, mesa de cuadros, cuenta de papel que se desenrolla `papel()`, lista `lista()`, torres de platos `PIL`, cartera con polillas. `20270101_cuenta`.
- BIGOTE GIGANTE (C, 1/1): `big(f,w)` = 2 x 64 bloques a lo largo de cualquier curva (`curva([...])`), vale para mangueras, cuerdas o tentáculos. Baño con espejo y calendario `mes(i)`, azotea con tendedero, barranco, autobús 24 pequeño `BUS`, ciudad nevada desde el aire. `20270101_bigote`.

- CAMELLO (A, 2/1): `ca({x,y,z,ry,n,hy,hx,hz,b,h,e,t})` posa todo el animal (cuello, cabeza en ángulo de mundo, barriga, jorobas que se caen); mira a -x y su cabeza es la de person() con morro, así que `fq()` le pone cualquier cara. Grifo `GR`, bloque de grasa, piscina hinchable que se vacía `AG`, bañera `BA`, desierto, jardín y salón de Reyes de noche. `20270102_camello`.
- COMEDOR DE REYES (B, 2/1): roscón `ros(s)`, haba con cara `HAB(s)`, coronas `corona(P,y,s)`, venda `VEN`, lupa, carteles con número `NU`, `fila()` = seis personajes en dos alturas. `20270102_haba`.
- CASA DE CARMEN ENTERA (C, 2/1): `HO` con balcón a y=7,1, calle que pasa `calle(x)`, autobús 24 grande, puesto de churros, caracol, catalejo, playa. Gente instanciada que EMPUJA y camina: `pon(i,x,y,z,giro,inclinación,brazos,paso)`; 500 sitios en anillos `AN` con 39 huecos `HUE`. `20270102_casa`.

## Manual: novedades del 2/1/2027
- Las tres voces, 6 min cada una; el mini guion con 8 alternativas, 7 min. Renders: 5-7 min. Las tres escenas se escribieron y revisaron mientras tanto.
- Primera ronda de cámaras: casi todo se corta por los lados. A 9:16 con fov 52, media anchura = 0,27 x distancia. Calcularlo antes.
- La voz demo pronuncia mal "haba" (Whisper oye "aval" o "agua") y "con mucha sed". Funcionan "Y si tiene sed, puede beber..." y "no sale ni una gota". Evitar "haba" en la primera frase.
- El ruido de arrastre continuo tapaba la voz aunque la media diera 11,7 dB: ruido de fondo continuo ≤ ,12 y se remezcla sin volver a renderizar (`-c:v copy`).
- `voz.py | head` corta el proceso (BrokenPipe) después de guardar: no pasa nada, pero mejor mandar la salida a un log.

## Manual: novedades del 1/1/2027
- render.sh NO vuelve a unir la escena: después de tocar escena.js, `bash mk.sh` antes de renderizar.
- La instalación de la voz tardó ~6 min por los archivos pequeños de Hugging Face. Las tres voces, 17 min; un mini guion con 11 frases alternativas, 7-8 min. Las tres escenas se escribieron mientras tanto.
- La voz demo falla con "se afeita", "Luego, de día", "va aplastando" y "lo ves crecer"; se entienden bien "no se corta el bigote", "a lo largo del día te vas encogiendo", "resta el número que pensaste" y "Sígueme y verás cómo le crece".
- Etiquetas en los bordes de un plano cerrado: se cortan al acercarse la cámara. Mirar también el ÚLTIMO fotograma del plano.
- Arreglar un trozo: `node film.mjs v 60 145 px.mp4` y concat con trim (1 min en vez de 5).

## Manual: novedades del 31/12
- `base/pj.js` (nuevo, va en mk.sh detrás de ext.js): mkCun, mkChu, mkLoli, mkPri, mkSue, `chubas(F)` (gorro del pescador), `sudor/suda`. Ya no hace falta copiar personajes entre vídeos.
- Generar la voz en una subcarpeta `voz/` deja libre el tl.json aproximado para ensayar: los 3 vídeos se escribieron y revisaron mientras sonaba la voz. Después, mini guion con alternativas + une.py.
- La voz demo falla con "Esta abuela" (suena "esta buena"), "va a saltar" y "no se atreve a dar el suyo". Funcionan: "Carmen quiere...", "Así que la abuela salta...", "Mándaselo a quien nunca da el primer paso".
- 5.500 esferas instanciadas (8x6) doblan el render: 11-12 min frente a 4-5. Lanzar ese vídeo el último y no esperar con un solo comando de 10 min.
- Mirar hacia arriba desde el suelo: cam.up = (0,0,1) y personajes tumbados boca abajo (rotation.x = 1,57) asomados al agujero.
- Al poner algo en la mano cerca de la cámara, bajarlo a la altura de la boca: a la altura de la cara tapa un ojo.

## Manual: novedades del 30/12
- Mirar en voz.log lo que ENTIENDE Whisper en los pasos del truco, no solo la nota: "Y todo por cinco" sonaba "y dos por cinco" (0,94, sin aviso) y habría estropeado el truco.
- La voz demo falla con "la abuela" al principio de frase, "ni se ha", "le pilló", "Amaneció en" y "a quien no soltarías". Funcionan: "Pero Paco estaba saltando", "Despertó en alta mar", "Sígueme, porque...".
- Hacer un solo mini guion con 4-6 frases alternativas (4-5 min) sale mejor que repetir voces enteras. voces.sh en cola: 3 guiones en ~20 min; guardar cb.npz de cada uno.
- `Math.sin(Math.PI)` elevado a un decimal da NaN y tumba la escena: usar Math.max(0,...).
- Reloj o contador en pantalla: esquina izquierda (x=150, y=350); en el centro tapa cabezas.
- Render de 604-697 fotogramas: 4-5 min cada uno.

## Manual: novedades del 29/12
- `base/ext.js` (va detrás de base.js en mk.sh): `aim(P,i,x,y,z)` lleva la mano a un punto y estira el brazo; usar `rst(P)` en vez de `reset`. También `cielo`, `letr`, `puno`, `polvo`.
- `python3 ../base/tl0.py` crea un tl.json aproximado para montar y ver la escena mientras se genera la voz. Los tres vídeos se escribieron así.
- Lanzar las tres voces en cola con un solo script (8 min cada una). Las hojas de prueba (prev.sh) sí se pueden hacer a la vez; el render no.
- El instalador de Chatterbox puede quedarse parado 2 min por el límite de descargas de Hugging Face (429): espera solo, no hay que tocarlo.
- Primer plano de manos delante de personajes: bajar las manos a y=1 y subir a los personajes ,75, o las mangas tapan las caras.
- Cambiar una frase sin repetir el guion entero: guardar /tmp/cb.npz al acabar cada voz, mini guion con `cb/locutar.py mini.json mini.npz demo`, `python3 ../base/une.py cbA.npz mini.npz voz.npz j=j` y `CB_NPZ=voz.npz python3 ../base/voz.py`. Voces: 8 min por guion; render: 5-8 min por vídeo.
- "Friega", "Eiffel" y "os subís" las entiende mal Whisper en la mezcla aunque solas suenen bien (0,9-1,0). "Mándaselo a quien nunca friega" se entendió tras quitar el estruendo de encima.
- Gente que vuela hacia la cámara cruza el objetivo y mancha un fotograma suelto: mirar la hoja a 2 fps y hacer que entren siempre por detrás.
- Un golpe o ruido encima de la palabra clave hace que no se entienda: colocarlo justo después de la frase.

## Manual: novedades del 28/12
- Escena por trozos: a.js (decorado) + b.js (personajes, tiempos, cámaras), unidos con `cat` en escena.js. `python3 ../base/ts.py 0 b.3 f1.2` convierte "frase + segundos" en instantes para prev.sh.
- sfx.py tiene ahora moo, boing, splash, mel y wah.
- Con un barril o mesa delante, subir a los personajes 0,6: si no, solo se ven cabezas.
- En la ciudad del cap. 4 los personajes iban a y=1 y flotaban: los pies están en y=0. Dentro de la cabina, suelo = 0,18.
- Un cartel de papel en la espalda atraviesa la bufanda: z ≤ -0,95.
- Si la voz queda a menos de 7 dB del fondo, bajar `fx` y `mu` antes de finish().

## Manual: novedades del 27/12 (los 3 en ~30 min)
- Continuar un capítulo en el decorado del anterior: `cap04/ballena.js` es el escena.js del cap. 3 con `renderBal(t)` (tiempos antiguos en T3) y ganchos `OV` (cara, cámara, ballena). `ciudad.js` es lo nuevo; mk.sh los une.
- `render.sh` tarda ~1 min más en codificar después de los dos procesos: esperar a que `ffprobe` abra el mp4 antes de pasar qa.sh.
- La pupila de la ballena desaparece si se escala en z: escalar solo x e y.
- Los cambios de escala o posición se deshacen al principio del fotograma siguiente, nunca antes de `r.render`.
- Mirar siempre el fotograma 0 exacto: la palmera tapaba las caras y en t=0,5 ya no se notaba.

## Manual: novedades del 26/12 (los 3 en ~40 min)
- El capítulo 3 usa el motor de `sueltos/base` (base.js, subs.js, comp.js, sfx.py), no el del cap. 2: un solo escena.js. Más rápido. Para trabajar: copiar `engine/serie/` entera a /home/claude/s y trabajar en capNN (mk.sh y son.py leen ../sueltos/base).
- Renders de hoy: 503 fotogramas 3 min, 671 en 4 min, 848 en 5 min. De uno en uno (2 procesos cada uno); mientras, escribir la escena siguiente.
- Para arreglar un plano: `node film.mjs v ini fin px.mp4` y empalmar p1 con trim+concat.

## Manual: novedades del cap. 2
- El capítulo se monta por trozos: `head.js` (escena y personajes comunes; `mkPaco()`, `mkAbu()`, `mkDri()` crean copias), `part2.js` (decorado, línea de tiempo y cámaras del capítulo), `cap.js` (subtítulo) y `part3.js` (composición 2D). `bash mk.sh` los une en ep2.js. Para un capítulo nuevo: copiar la carpeta y reescribir sobre todo part2.js, voz.py y los eventos de son.py.
- `bash prev.sh 0 1.2 3.4 ...` genera sheet.jpg con esos instantes (1 s por fotograma). Es la forma rápida de ajustar cámaras: 3 rondas bastaron.
- Dos mundos en grupos (`B` puente, `C2` ciudad) y se enseña solo uno.
- Render de 885 fotogramas con 2 procesos: 7,5 min. Si se corrige un plano, renderizar solo ese tramo y empalmarlo con `trim` + `concat` en ffmpeg.
- Con crf 17 el vídeo salió en 56 MB: codificación final a `-b:v 10500k -maxrate 16M` (39,5 MB).
- son.py podía pasarse del máximo de int16: ahora normaliza a 0,95.

## Errores vistos en el cap. 2 (ya corregidos)
- Casas, coches y farolas tapaban cámaras laterales: el lado derecho de la calle (`HX`) se oculta en esos planos y los `props` a menos de 7,5 m también.
- Los listones y radios de la noria tapaban la cara de Paco y de la abuela: se ocultan solo los que quedan entre la cámara y el personaje.
- Saltos de continuidad: el autobús estaba pegado en un plano y lejos en el siguiente. Comprobar la distancia entre planos seguidos.
- Las velas con halo aditivo quemaban la mesa: halo ≤ 1,0 y opacidad ≤ ,5.
- El subtítulo tapa bocas con facilidad: `capY` permite una altura por frase (1450-1640).
- Whisper confunde "valla" con "bala" y "la frena" con "la frec": son fallos suyos con frases cortas; los subtítulos lo aclaran.

## Métricas por capítulo
Referencia, reels del 10 al 23/12: 68 reels, tiempo medio 11,6 s, skip 41,4 %, 3,3 envíos por 1.000 de alcance, mediana 1.270 vistas, ~0,8 seguidores por 1.000 vistas. No juzgar antes de 24 h.
- CAP. 1 (medido el 25/12 a las ~7:00, solo 11 h publicado, PROVISIONAL): 1.745 vistas, 1.440 de alcance, 38 me gusta, 0 comentarios, 0 envíos, 2 guardados, tiempo medio 14,6 s de 27,8 (53 %), skip 27,3 %, view rate 72,7 %. Pista (no regla): menos skip y más tiempo medio que la referencia, pero cero envíos.
- Seguidores: 448 (23/12) → 450 (24/12).

## Gags y trucos sueltos (engine/serie/sueltos) — desde el 25/12
### Ya usados (no repetir en 14 días)
- 25/12 GAG "Los táperes de la abuela" (17:45, 18,4 s): Paco quiere irse, la abuela le apila táperes en el casco (croquetas, canelones, "por si acaso" y la sopa sin tapa), no cabe por la puerta, sale abierto de piernas, la abuela le lanza el pan y se cae todo; se queda a cenar con el cuenco de sombrero. "Y al irse..." enlaza con el principio (bucle). CTA: pásaselo a tu madre.
- 25/12 TRUCO "La croqueta imposible" (22:15, 24,4 s): talones a la pared, piernas rectas, coger algo a 30 cm sin caerse. Fuente: Scientific American / Science Buddies, "Balancing challenges". Paco y el conductor se caen, Paco tira la pared (la ventana le pasa por encima) y era la del baño del pescador. CTA: mándaselo a tu cuñado.
- 26/12 GAG "Aparcar de oído" (13:00, 16,8 s): el cuñado guía a Paco ("cabes de sobra"), rompe un parachoques ("es plástico"), Paco empuja la fila de coches en dominó y el último, el del cuñado, vuela a la fuente. Bucle: "Dale, dale...". CTA: a quien aparca de oído.
- 26/12 TRUCO "El teléfono del pescador" (17:30, 22,4 s): 5 primeras cifras del móvil ×40, +1, ×250, + 4 últimas, −250 = el móvil entero (comprobado con 200.000 números). En pantalla 123456789, que no existe en España. La abuela liga con el pescador. CTA: a quien no se atreve a pedirlo. El texto dice que se hace con la persona delante.
- 27/12 GAG "Cinco minutos" (13:00, 18 s): el primo dice que está llegando desde la bañera, eligiendo calcetines y en la puerta... de la nevera; a Paco lo cubre la nieve, le anida un pájaro y llega la primavera. Paco se va: "vuelvo en cinco minutos" y el primo queda como en el fotograma 0 (bucle). CTA: al que nunca llega.
- 27/12 TRUCO "Besos o bobos" (17:30, 23,6 s): año de nacimiento + años que cumple en 2026 (= 2026) × 25 − 112 = 50538, al revés BESOS; con + 158 = 50808, BOBOS. Comprobado para todos los nacidos entre 1920 y 2026. En 2027 hay que rehacer las cuentas. CTA: a quien quieras mucho o a tu cuñado.
- Trucos anteriores (calculadora y mentalismo, del 18 al 24/12): animal, regalo, cumpleaños, edad y hermanos, aniversario, tarjetas 1-31, número de pie. Ver used_topics.md.

- 28/12 A "¿Qué bebe la vaca?" (13:00, 22,5 s, inocentada, sin calculadora): di blanco diez veces, ¿qué bebe la vaca? leche (agua); di tostada diez veces, ¿qué metes en la tostadora? tostadas (pan). Paco se juega la croqueta con el cuñado y se la come la vaca. CTA: sígueme por el truco de la moneda.
- 28/12 B "Las ex del pescador" (17:30, 24,1 s, secuela directa del teléfono): ex × 5, + 3, × 2, + nota de 0 a 9, − 6 = ex y nota (308 = 30 ex y un 8). Comprobado con 0-199 ex y notas 0-9; no depende del año. CTA: a quien jura que solo tuvo dos. Siguiente secuela de esta pareja: no antes del 31/12.
- 29/12 A "¿Sabías que puedes saber en qué mano esconde la moneda?" (13:00): quien pierda friega. Puño en la frente 30 s; la mano más pálida suele tener la moneda. Fuentes: Bill Nye, "Go with the flow" (mano levantada 60 s = más pálida) y Peabody Kids, "Which Hand? Coin Trick" (30 s junto a la cabeza; a veces falla). CTA: a quien nunca friega.
- 29/12 B "¿A qué hora llegaste anoche?" (17:30): hora × 4, + 3, × 25, + copas, − 75 = hora y copas (607 = las 6 y 7 copas). Comprobado para horas 0-23 y copas 0-99; no depende del año. CTA: a quien jura que llegó pronto.
- 29/12 C "¿Y si os subís todos, uno encima de otro?" (20:15): 466 × 1,40 m de hombro = 652 m, casi dos torres Eiffel (330 m, toureiffel.paris). Faltan 34; a Paco le pica la nariz y estornuda.
- 30/12 A "¿Sabías que hay nutrias que duermen de la mano?" (13:00, 20,6 s): fuentes Discover Magazine (pasa, pero es raro en libertad; también se enrollan en algas), NOAA Ocean Today y ZME Science (bolsillo de piel bajo el brazo con comida y piedra favorita). Paco suelta a la churrera por una croqueta y despierta de la mano del pescador. CTA: a quien nunca soltarías.
- 30/12 B "¿Cuánto costó el regalo?" (17:30, 23,3 s): euros × 2, + 1, × 5, + veces que ya lo habían regalado (0-9), − 5 = euros y veces (57 = 5 euros y 7 veces). Comprobado para 0-9.999 euros y 0-9 veces; no depende del año. La suegra y el cuñado. CTA: a quien regala lo que le regalan.
- 30/12 C "¿Y si la gravedad se apagara cinco segundos?" (20:15, 20,1 s): quieto, ~25 cm en 5 s por el giro de la Tierra (½·ω²·R·cos²(lat)·t², a 40°); con un salto de 20 cm se sale a 2 m/s = 10 m. Principio (se sale en tangente, sin acelerar): Physics Van, Univ. de Illinois. La cuenta es propia. CTA: seguir.
- 31/12 A "¿Sabías que en Dinamarca entran en el año saltando?" (13:00, 23,0 s): se suben al sofá o a una silla y saltan a las doce; da buena suerte. Fuentes: VisitDenmark ("Jumping off the sofa or a chair at the stroke of midnight to bring good luck"), CPH Post (la idea es estar en el aire al cambiar el año), VisitCopenhagen, University Post. Descartado lo de romper platos en la puerta del vecino: solo lo daba una fuente periodística y no queda claro si se sigue haciendo. Paco salta desde un armario y atraviesa 4 pisos. CTA: a quien salte contigo esta noche.
- 31/12 B "Llámame" (17:30, 23,1 s, secuela directa del teléfono, MECÁNICA NUEVA: el resultado es siempre TU dato, piense lo que piense el otro): n + mitad de tu móvil, × 2, − n, − n = tu móvil. Impares: mitad del anterior y + 1 al final. Comprobado con 200.000 móviles de 6 y 7 y números 0-9.999; nunca pasa de 9 cifras (cabe en iPhone antiguos). En pantalla 111222333 → 222444666, que no existe en España. No depende del año. CTA: a quien nunca da el primer paso. Siguiente secuela de esta pareja: no antes del 4/1.
- 31/12 C "¿Y si coméis las uvas todos juntos?" (20:15, 22,4 s): 462 × 12 = 5.544 uvas; mofletes, el cuñado con uvas en la nariz, explosión y Paco en la Luna. Corte: faltan 38 para 500. CTA: seguir.
- 1/1 A "¿Sabías que por la mañana eres más alto?" (13:00, 19,8 s): ~1,5 cm, los discos de la columna pierden agua con el peso. Fuentes: ScienceBlog (resume un estudio de resonancia de RSNA 2003: ~17 mm; 90 adultos en Ghana: 1,6 cm de media; más de la mitad en la primera hora) y NZ Herald / New Scientist (hasta 15 mm, medido ya en 1724). Paco llega a las croquetas solo recién levantado; Carmen ha crecido más. CTA: a quien dice que mide uno ochenta.
- 1/1 B "Que pague el cuñado" (17:30, 21,8 s, MECÁNICA NUEVA: resultado FORZADO + lista escrita antes): n × 2, + 18, ÷ 2, − n = siempre 9; el 9 de la lista es la víctima. Comprobado de 0 a 10.000; no depende del año. CTA: a quien nunca paga la cuenta.
- 1/1 C "¿Y si Paco no se corta el bigote en un año?" (20:15, 21,5 s): 0,3-0,5 mm al día, unos 15 cm al año. Fuentes: Healthline ("How Long Does It Take to Grow a Beard?") y Biology Insights. CTA: seguir para ver cómo le crece.
- 2/1 A "¿Sabías que la joroba del camello no lleva agua?" (13:00, 24,4 s): grasa, hasta 36 kg (80 libras); con hambre se queda floja y cae; 100 l en un cuarto de hora. Fuentes: National Geographic (80 libras de grasa; 30 galones en 13 minutos), Biblioteca del Congreso de EE. UU. (se pone floja y se cae; hasta 20 galones de una vez), Live Science. CTA: a quien les deja un vaso de agua a los camellos.
- 2/1 B "¿Quién tiene el haba?" (17:30, 24,2 s, MECÁNICA NUEVA: juego de grupo que encuentra un objeto escondido, solo 3 cuentas): número de persona × 20, + 2 si mano izquierda o + 4 si derecha, ÷ 2 = persona y mano (41 = el 4, izquierda). Comprobado de 1 a 200 personas; no depende del año. Lo de que pague quien encuentra el haba: Euronews. CTA: a quien se la traga por no pagar.
- 2/1 C "¿Y si empujáis todos la casa de la abuela?" (20:15, 22,7 s): 20, 200 y 400 empujando, la casa acaba en la playa al revés; 461 reales y 39 huecos. En el texto, las iglesias movidas sobre raíles en Bucarest (RFE/RL). CTA: seguir.
### Cómo se hacen (más rápido que un capítulo: ~35 min los dos)
- `sueltos/base`: base.js (motor, `mkPaco/mkAbu/mkDri/mkPes`, `hinge(P)` = torso que se dobla por la cadera con `P.up`, `reset`, `croq`, `steamUp`, `shotOf`), subs.js, comp.js (`base2d`, `pill`, `firma`), voz.py (lee guion.json), sfx.py (efectos + `music()` + `finish()`), qa.sh (hoja a 2 fps, volumen y Whisper).
- Copiar `sueltos/` a /home/claude/s (carpetas base y nombre), en la del vídeo `ln -sfn /home/claude/tiktok/real/v3d/node_modules node_modules`. Orden: guion.json → `python3 ../base/voz.py` → escena.js (un solo archivo) → `bash prev.sh 0 1.2 ...` → `python3 son.py` → `bash render.sh <fotogramas> salida.mp4` → `bash ../base/qa.sh salida.mp4`. Render: 6-8 min cada uno.
- Decorados reutilizables: comedor de la abuela con nevera, árbol, mesa y puerta (tapers); casa naranja de día con pared que cae, baño con bañera y cortina, calle con edificios (croqueta).
- A `hinge` no se le puede hacer `P.head.position.set(0,3,0)`: la cabeza cuelga de `P.up`.

### Errores nuevos
- raw.githubusercontent guarda el 404 varios minutos si se mira la URL antes de que el push entre. Usar la URL con el SHA del commit (`/pc-health-check/<sha>/archivo.mp4`): responde al momento.
- Un interior sin techo deja ver el cielo: poner techo y vigas (sin sombra).
- Un golpe contra el dintel no se ve desde fuera: ayudarse de estrellas, sacudida y sonido.
- Dos sesiones pueden subir a la vez a media-tmp: `git pull --rebase` antes de cada push.

- 26/12: una cola de render que espera con `pgrep -f "film.mjs v"` se encuentra a sí misma y no arranca nunca. Esperar con `pgrep -x ffmpeg` o lanzar a mano.
- 26/12: chispas `glow` aditivas a .9 queman caras: opacidad ≤ .4 y escala ≤ .6.
- 26/12: en los planos verticales de grupo, dos personajes con separación ±2 a 10 de distancia se salen: fov 50-56 o acercarlos a ±1,7.
- 26/12: la pupila atraviesa el párpado cerrado de la ballena: ocultarla si el ojo está cerrado.

## Métricas por tipo de vídeo
- 2/1/2027, 6:40. SEGUIDORES 461 (1/1, +1). Del 23/12 al 1/1: +13, 1,4 al día. Para 10.000 el 15/01 harían falta ~734 al día: no se va a llegar.
  · SE ACABA EL PARÓN DE ~200 VISTAS: los tres del 1/1 pasan de 1.300 con menos de 19 h. Siguen parados Dinamarca 249, nutrias 237 y gravedad 279. Causa sin aclarar.
  · TRUCO CON CALCULADORA, más de 24 h: llámame (37 h) 1.765 vistas, 0,8 envíos y 3,0 guardados por 1.000, 12,8 s, skip 40,0 % · suegra 1.983, 0,7 y 0 · madre 2.296, 5,7 y 4,5 · ex 3.094, 2,4 y 6,2 · besos 1.886, 0 y 2,0. Mediana de los 5: 1.983 vistas y 0,8 envíos: POR DEBAJO DE LOS DOS CORTES. Cuenta (14 h, PROVISIONAL) 1.832, 0,8 y 2,3, skip 40,9 %. Cambiar la mecánica dos veces no ha arreglado el envío. El 2/1 se prueba un juego de grupo para una fecha concreta (Reyes).
  · LA FÓRMULA SIGUE SIN CONFIRMARSE: 9 trucos después del teléfono (22.716 vistas), ninguno pasa de 3.100.
  · "¿SABÍAS QUE...?", más de 24 h (4): wombat 1.987 y 5,1 envíos · moneda 1.834 y 0,7 · nutrias 237 y 0 · Dinamarca 249 y 0. Mediana 1.042 y 0,4. Altura (18 h, PROVISIONAL) 1.350, 0, skip 43,6 %. Con 5 muestras (3/1), comparar con los B y aplicar la regla de reparto.
  · "¿Y SI...?", más de 24 h (5): META ascensor 1.743 · CIUDAD torre 1.400, uvas 1.320 · CURIOSIDAD REAL Tierra 1.692, gravedad 279. Mediana 1.400, 0 envíos en todos. Ningún tipo gana con claridad. Bigote (11 h, PROVISIONAL) 1.777, 10,9 s, skip 26,8 %: el mejor arranque de los C.
  · PISTA DE SKIP: por debajo del 30 % están ascensor, wombat, moneda, uvas, bigote y ex; por encima del 40 %, llámame, cuenta, altura, nutrias y Dinamarca. Lo que retiene enseña algo físico y raro en el primer fotograma; lo que falla abre con gente de pie.
  · POR VOZ: todos los de los 4 últimos días son Chatterbox demo (237-2.296). Sin comparación limpia con Supertonic.
- 1/1/2027, 6:40. SEGUIDORES 460 (31/12, −2). Del 23 al 31/12: +12, 1,3 al día. Para 10.000 el 15/01 harían falta ~636 al día.
  · SEGUNDO DÍA CON VÍDEOS PARADOS EN ~200 VISTAS: Dinamarca 195 (18 h), nutrias 233 (42 h), gravedad 277 (35 h). El 31/12 fueron 3 vídeos sin extras: se descarta la cantidad como única causa. Los tres parados tienen skip 37-43 %; los que pasan de 1.800 del mismo formato, 28 %. PISTA: es el gancho. Pero la suegra (31 %) y "llámame" (39 %, 1.578) sí salieron, así que no basta para explicarlo.
  · TRUCO CON CALCULADORA, más de 24 h: la madre (62 h) 2.292 vistas, 5,7 envíos y 4,5 guardados por 1.000, 15,4 s · la suegra (38 h) 1.981, 0,7 y 0, 14,7 s. Los 5 últimos: con extras 1.981 vistas y 2,1 envíos; sin extras (suegra, madre, ex, besos, teléfono) 2.292 y 2,4. POR DEBAJO DEL CORTE DE ENVÍOS: formato quemándose. "Llámame" (mecánica nueva, 14 h, PROVISIONAL) 1.578, 0,9 y 3,4, skip 39,3 %: tampoco arranca. El 1/1 se cambia otra vez la mecánica (resultado forzado + lista). Si tampoco se envía, el B deja de ser "calculadora con pasos" todos los días.
  · LA FÓRMULA NO SE CONFIRMA: 7 trucos después del teléfono, ninguno pasa de 3.100 vistas.
  · "¿SABÍAS QUE...?" (más de 24 h): wombat 1.985, 5,1 envíos · moneda 1.834, 0,7 · nutrias 233, 0. Mediana 1.834 y 0,7.
  · "¿Y SI...?" (más de 24 h): ascensor 1.743 (META) · Tierra 1.692 y gravedad 277 (CURIOSIDAD REAL) · torre 1.398 (CIUDAD): 0 envíos en todos. Mediana 1.545. Uvas (CIUDAD, 11 h, PROVISIONAL) 657, 10,5 s, skip 28,2 %.
  · POR VOZ: Supertonic (ascensor, ex, vaca) 1.547-3.093; Chatterbox 195-2.292. Los parados son todos de Chatterbox, pero también lo son la madre y la suegra: sin conclusión.
- 31/12, 6:40. SEGUIDORES 462 (30/12, −3; pico de 466 el 28/12). Del 23 al 30/12: +14, 2 al día. Para 10.000 el 15/01 harían falta ~636 al día: no se va a llegar.
  · AVISO GORDO: dos de los tres vídeos del 30/12 se han quedado parados en ~200 vistas (nutrias 213 con 18 h, gravedad 225 con 11 h; la suegra sí llegó a 1.970). Desde que es todo 3D no había pasado. Pistas sin probar: 6 vídeos el 29/12 (3 extras de madrugada) cansan a la cuenta, o el arranque de los dos es más flojo (skip 43,6 % y 40,5 %, los peores de la semana junto a los gags). Si vuelve a pasar con 3 al día y sin extras, mirar el gancho, no la cantidad.
  · BALANCE 24-30/12 (3D) FRENTE A 10-23/12 (68 reels, mediana 1.274 vistas, 3,5 envíos y 2,6 guardados por 1.000 de alcance, 11,3 s, skip 40,0 %). Solo reels con más de 24 h, medianas:
    truco de calculadora 3D (6): 2.086 vistas, 6,9 envíos y 16,7 guardados por 1.000, 14,4 s, skip 31,6 %. SIN el teléfono: 1.885 vistas; casi todo lo pone un solo vídeo · los 3 trucos de calculadora planos de antes: 3.251 vistas, 6,1 y 7,5, 15,0 s, skip 41,5 %.
    "¿Sabías que...?" (2): 1.910, 3,1 y 1,0, 12,9 s, skip 28,1 % · "¿Y si...?" (3: ascensor 1.742, Tierra 1.690, torre 1.397): 0 envíos en los tres, 11-12,5 s, skip 27-38 % · capítulos (4) 1.707, 0 envíos · gags (3) 2.004, 0,3 envíos, skip 39,7 % · seguidores antiguos (14) 300 vistas.
    CONCLUSIÓN: el 3D sube el suelo (de ~1.270 a ~1.700-2.000 vistas) y arregla el gancho (skip 40 → 30 %), pero no hace que se envíe ni que sigan. Solo la calculadora con un dato útil se envía y se guarda.
  · REGLA DEL B: los 5 últimos con más de 24 h, contando extras, dan 1.885 vistas y 2,1 envíos por 1.000 (por debajo del corte); sin extras, 3.092 y 4,8. Mecánica cambiada el 31/12 (tu dato sale siempre). La madre, ya con 38 h: 2.288 vistas, 5,8 envíos y 4,5 guardados por 1.000, 15,5 s. La suegra (14 h, PROVISIONAL) 1.970, 0,7 y 0.
- 30/12, 6:40. SEGUIDORES 465 (29/12, −1 con 6 vídeos publicados ese día). Del 23 al 29/12: +17, unos 3 al día. Hacen falta ~596 al día para 10.000 el 15/01.
  · TRUCO CON CALCULADORA, más de 24 h: teléfono (86 h) 22.450 vistas, 9,1 envíos y 23,8 guardados por 1.000, 17,8 s · ex del pescador (38 h) 3.080, 2,4 y 6,3, 16,4 s de 24,1, skip 29,4 % · besos (62 h) 1.882, 0 y 2,1 · extras de Carlos publicados de noche: cita (31 h) 1.816, 2,1 y 2,8; sueldo (30 h) 1.680, 0 y 0. Menos de 24 h (PROVISIONAL): la madre (14 h) 2.246, 5,9 y 4,6, 15,6 s.
  · AVISO DE LA REGLA: contando los extras, los 5 últimos con más de 24 h dan 1.882 vistas y 2,1 envíos por 1.000 de mediana: por debajo de 2.000 y de 3. Sin los extras (pie, teléfono, besos, ex) sigue por encima. DECISIÓN: el B del 30/12 ya estaba hecho con la mecánica de siempre; EL B DEL 31/12 CAMBIA DE MECÁNICA (no otra suma de 5 pasos que devuelve dos números). Ideas: predicción escrita antes en un papel dentro de la escena, o un resultado que se USA de verdad como el teléfono. Volver a medir "la madre" y "la suegra" con más de 24 h.
  · LA FÓRMULA NO SE CONFIRMA: copiándola, ningún truco posterior ha pasado de 3.080 vistas. Pista: lo que despegó fue la utilidad real del dato (un teléfono), no la estructura.
  · "¿SABÍAS QUE...?": wombat (extra de las 2:15, 29 h) 1.979 vistas, 5,1 envíos y 0 guardados por 1.000, 10,3 s, skip 28,2 % · moneda (18 h, PROVISIONAL) 1.827, 0,8 y 2,3, 15,4 s, skip 27,8 %. Pista: el dato raro se envía más que el truco sin calculadora.
  · "¿Y SI...?": META/CIUDAD ascensor (35 h) 1.736, 0 envíos, 11,9 s, skip 27,3 %, 8 comentarios · CIUDAD torre (11 h, PROVISIONAL) 1.359, 0, 10,7 s, skip 38,1 % · CURIOSIDAD REAL Tierra (extra de la 1:30, 30 h) 1.684, 0, 12,5 s, skip 31,5 %.
  · POR VOZ: Chatterbox demo entre 1.359 y 2.246 vistas con menos de 30 h; Supertonic (28/12) entre 1.545 y 3.080. Sin diferencia clara todavía.
- 29/12, 6:40. SEGUIDORES 466 (28/12, +14: el mejor día desde el +21 del 20/12). Pista, no prueba: es el primer día con el vídeo C de seguidores. Todo lo del 28/12 tiene menos de 24 h (PROVISIONAL).
  · TRUCO CON CALCULADORA: teléfono (62 h) 22.206 vistas, 14.089 alcance, 127 envíos (9,0 por 1.000), 337 guardados (23,9), 18,0 s, skip 24,3 % (ya casi no crece) · besos o bobos (38 h) 1.881, 0 envíos, 3 guardados, 13,3 s de 23,6, skip 31,6 % → el resultado neutro NO funciona (pista reforzada) · ex del pescador (13 h) 2.997, 5 envíos (2,5), 14 guardados (7,0), 16,5 s de 24,1 (69 %), skip 28,8 %.
  · Mediana de los 5 últimos con más de 24 h (cumpleaños/aniversario/pie/teléfono/besos): sigue por encima de 2.000 vistas y de 3 envíos por 1.000. No se cambia la mecánica.
  · TRUCO SIN CALCULADORA: vaca (18 h) 1.534 vistas, 0 envíos, 12,0 s de 22,5, skip 32,9 %.
  · ¿Y SI...? META/CIUDAD: 452 cojines (11 h) 1.721 vistas, 43 me gusta (3,2 % del alcance), 8 comentarios, 0 envíos, 12,0 s de 20,9 (57 %), skip 27,1 %. Muy por encima de los 160-470 de los antiguos vídeos de seguidores.
  · Extras de madrugada: sin medir hasta las 24 h.
- VOZ: Supertonic hasta el 28/12; Chatterbox demo desde el 29/12 (primeras muestras hoy).
- 28/12, 6:40. SEGUIDORES 452 (27/12, +2). TRUCO CON CALCULADORA: teléfono del pescador (38 h) 21.710 vistas, 13.775 alcance, 121 envíos (8,8 por 1.000), 330 guardados (24,0), 18,0 s de 22,4 (80 %), skip 24,0 %. Sigue creciendo. Besos o bobos (14 h, PROVISIONAL): 1.859 vistas, 0 envíos, 3 guardados, 13,3 s de 23,6 (57 %), skip 31,4 %. PISTA: la historia 3D sola no basta; el resultado de "besos" es un juego de palabras neutro, no un dato de la otra persona. Encaja con el punto 4 de la fórmula, pero falta que pase de 24 h. TRUCO SIN CALCULADORA: primera muestra el 28/12. SEGUIDORES META / QUÉ PASARÍA SI: primera muestra (mezcla) el 28/12. Formatos retirados: gag cinco minutos (18 h) 1.004 vistas, 9,7 s de 18, skip 40,1 %, 1 envío · CAP. 4 (11 h) 1.366, 8,6 s de 26,9, skip 38,1 %, 0 envíos · CAP. 3 (35 h) 1.587, 12,8 s, 0 · gag aparcar (42 h) 2.059, 11,0 s, 0.
- CONVERSIÓN (pista): el 26/12 y el 27/12 se ganaron +1 y +2 seguidores netos con más de 20.000 vistas del teléfono. El vídeo grande no ha traído seguidores.
- 27/12, 6:40. Seguidores 450 (26/12, +1). TELÉFONO DEL PESCADOR, con solo 14 h (PROVISIONAL): 16.072 vistas, 10.349 de alcance, 336 me gusta, 6 comentarios, 68 envíos (6,6 por 1.000), 208 guardados (20 por 1.000), 17,1 s de 22,4 (76 %), skip 24,5 %. Es el mejor reel de los últimos 7 días en vistas, envíos, guardados y skip. PISTA fuerte: calculadora + dato de la otra persona + historia. Con 34-38 h: gag táperes 1.999 vistas, 9,5 s de 18,4, skip 39,6 %, 0 envíos · croqueta imposible 1.850, 10,1 s de 24,4, 34,4 %, 0 · CAP. 2 1.885, 14,4 s de 29,5, 28,3 %, 0. Con menos de 19 h (PROVISIONAL): gag aparcar 2.049, 11,0 s de 16,8, 33,4 %, 0 · CAP. 3 1.442, 12,7 s de 28,3, 28,9 %, 0. Con más de 60 h: CAP. 1 1.787, 14,4 s, 0 · pie 4.668, 16 envíos, 33 guardados. Los capítulos no crecen (1.787, 1.885, 1.442) y ni ellos ni los gags se envían. Las vistas no se convierten en seguidores: ese es el problema a resolver.
- 26/12, 6:40. Seguidores 449 (25/12, −1). Medidos con 34-38 h: CAP. 1 1.777 vistas, 14,5 s, skip 27,9 %, 0 envíos · truco del pie 4.589 vistas, 12,6 s, skip 38,7 %, 16 envíos (4,5 por 1.000 de alcance), 33 guardados. Con menos de 14 h (PROVISIONAL): CAP. 2 1.856 vistas, 14,5 s de 29,5, skip 28,1 %, 0 envíos · gag táperes 1.988 vistas, 9,5 s de 18,4, skip 39,4 %, 0 envíos · croqueta imposible 1.580 vistas, 10,4 s de 24,4, skip 32,3 %, 0 envíos. Pistas: los capítulos retienen (skip 28 %) pero no se envían; solo la calculadora con un resultado de la otra persona se envía (pie 16, aniversario 16, cumpleaños 27). El reto físico no se envió. Ninguno trae seguidores todavía.
- 25/12, 16:00: seguidores 450 (24/12, +2). Metricool aún devolvía los datos de la mañana para los reels del 24/12 (<24 h, provisional): capítulo 1.745 vistas, 14,6 s, 0 envíos; truco del pie 3.729 vistas, 12,6 s, 14 envíos (4,9 por 1.000 de alcance). Pista, no regla. El gag suelto en 3D se estrena hoy: sin datos.

## VOZ: Chatterbox castellano (28/12/2026, pedida por Carlos)
- VOZ DE TODOS LOS VÍDEOS DESDE EL 29/12: `VOZ="chatterbox:demo"` en `base/voz.py`: la voz de chica de la demo oficial de Chatterbox es-ES, elegida por Carlos ("se escucha mucho mejor"). No volver a "viva" (locutor "dave", CC0), que solo salió en el vídeo de la cita.
- PENDIENTE antes de vender la cuenta o monetizar: el modelo es MIT, pero no consta la licencia de la grabación de la demo (`es_es_f1.wav`). Motivo: Supertonic sonaba con acento raro e iba de 4,6 a 8,1 sílabas/s según la frase.
- `cb/locutar.py`: hasta 3 tomas por frase, Whisper elige y el ritmo queda a ~6,6 sílabas/s. 5-9 min por guion en esta máquina. No lanzarlo a la vez que un render (7 GB de memoria).
- Si falla, el vídeo entero sale con Supertonic (`supertonicR:5` con `tts2/ritmo.py`) y se imprime AVISO. Hugging Face está permitido desde el 28/12.
- Whisper escribe "Nacevija" o "mandáselo": son fallos suyos con palabras raras, los subtítulos lo aclaran.
- Al medir, separar los vídeos con Supertonic (hasta el 28/12) de los de Chatterbox.

## Vídeo extra entregado a Carlos (29/12, lo sube ÉL a mano; no programarlo ni repetirlo)
- "La cita de la churrera" (24,8 s, `sueltos/20261229_cita`): día × 5, + 4, × 20, + hora (0-23), − 80 = día y hora (3121 = el 31 a las 21). Comprobado para todos los días y horas. Paco cena en Nochevieja con la churrera y la abuela se apunta. Cuenta como truco usado, pareja usada y decorado usado (plaza con churrería): el B del 29/12 debe llevar OTRO truco, otra pareja y otro decorado.
- Decorado nuevo: mesa de Nochevieja con uvas, copas, gorros de fiesta y fuegos artificiales.

## Vídeos extra pedidos por Carlos (publicados por Metricool la madrugada del 29/12: 00:45 sueldo, 01:30 Tierra, 02:15 wombat). NO son los 3 del día: el 29/12 hay que hacer igualmente los de las 13:00, 17:30 y 20:15. No repetir tema en 14 días ni medirlos antes de 24 h (salieron de madrugada: compararlos con cuidado)
- TRUCO "El sueldo de Paco": sueldo × 2, + 5, × 50, + edad, − 250 = sueldo y edad (1242 = 12 croquetas y 42 años). Obra de día, cuñado, abuela.
- "¿Y si la Tierra frenara de golpe?": 1.280 km/h a la latitud de España, avión, ola, abuela en el polo.
- "¿Sabías que hay un animal que hace caca en cubos?": el wombat; Paco hace ladrillos con ellos.
- Reutilizable: obra de día y mesa con nómina (`20261229_sueldo/dec.js` va dentro de escena.js), cuñado; Tierra con textura (`tex.jpg`, film.mjs sirve .jpg), ciudad que pasa volando, avión, ola, vaca voladora, polo con oso (`20261229_tierra`); wombat `mkWom()`, desierto australiano, carretilla, casa de cubos (`20261229_wombat`).
- Errores: el viento y el avión tapaban la voz aunque la media voz/fondo fuera de 11 dB. Pasar Whisper SIEMPRE sobre el mp4 final y comparar con el guion frase a frase; ruido continuo ≤ ,06. Al volar tumbado, `P.g.position` son los pies: la cabeza queda ~3,5 a la derecha.
- Para rehacer solo unas frases: mini guion con `cb/locutar.py`, unir las claves `k_` en el npz y montar con voz.py.
- Con menos tiempo: el vídeo se ensaya con un tl.json aproximado mientras se genera la voz.
