from ilus import *
ADULTO = '#9AA3AE'
AREA = dict(clave='emociones', nombre='Autorregulación y emociones', color='#5C6BC0', edades='2–12 años',
            desc='Herramientas para que el niño reconozca lo que siente, ponga nombre a sus emociones y aprenda estrategias concretas para calmarse, esperar, tolerar la frustración y pedir ayuda.')
ACT = []
def A(t, edad, dur, nivel, obj, mat, pasos, facil, dificil, prec, il):
    ACT.append(dict(t=t, edad=edad, dur=dur, nivel=nivel, obj=obj, mat=mat, pasos=pasos, facil=facil, dificil=dificil, prec=prec, il=il))

A('Termómetro de las emociones', '5–12 años', '10 min', 'Intermedio',
  'Reconocer la intensidad de una emoción y elegir una estrategia según el nivel.',
  ['Termómetro dibujado en cartulina con 4 colores (verde, amarillo, naranja, rojo)', 'Pinza de ropa como marcador'],
  ['Dibujen juntos el termómetro: verde es tranquilo, rojo es muy enojado o muy nervioso.', 'Conversen qué se siente en el cuerpo en cada nivel.', 'Para cada color, elijan una estrategia: en amarillo respirar, en naranja salir a caminar.', 'Durante el día, el niño mueve la pinza para mostrar cómo está.', 'Cuando suba de nivel, recuérdale su estrategia.'],
  'Solo dos niveles: tranquilo y no tranquilo.', 'Usar el termómetro para varias emociones (enojo, miedo, tristeza) con escalas distintas.',
  'Ninguna en especial.',
  lambda c: [suelo(), termometro(420, 140, .67, 1.1), pinza_ropa(452, 90, COL['azul'], 90, 46), figura(260, 272, 'parado', 1, c, brazos=((60, 30), (-20, -40)), expr='calma')])

A('Ponle nombre a la cara', '3–8 años', '10 min', 'Básico',
  'Identificar y nombrar emociones básicas observando expresiones faciales.',
  ['Tarjetas con caras de emociones (alegría, tristeza, enojo, miedo, sorpresa)', 'Espejo'],
  ['Muestra una tarjeta y pregunta: «¿cómo se siente?».', 'Pide al niño que ponga la misma cara frente al espejo.', 'Pregunta: «¿cuándo te sentiste así?».', 'Hagan tú una cara y que él adivine la emoción.', 'Repasen todas las tarjetas.'],
  'Solo alegría y tristeza.', 'Emociones más sutiles: vergüenza, orgullo, aburrimiento, frustración.',
  'Ninguna en especial.',
  lambda c: [mesa(140, 22, 420), ''.join(carta(165 + i * 95, 60, 82, 96, '#fff', rot=(-6, 3, -2, 5)[i], contenido=carita(206 + i * 95, 108, 30, e, col)) for i, (e, col) in enumerate([('feliz', '#F2C94C'), ('triste', '#8EC5EA'), ('enojado', '#E8848C'), ('miedo', '#B9A6D6')])), espejo(300, 180, 100, 90)])

A('Respiración del cuadrado', '6–12 años', '5 min', 'Intermedio',
  'Aprender una técnica de respiración pausada para bajar la activación y recuperar la calma.',
  ['Un cuadrado dibujado en una hoja'],
  ['Pon el dedo en una esquina del cuadrado.', 'Recorre el primer lado inhalando mientras cuentas hasta 4.', 'Segundo lado: sostén el aire contando hasta 4.', 'Tercer lado: exhala despacio contando hasta 4; cuarto lado: espera contando hasta 4.', 'Repitan el cuadrado 4 o 5 veces.'],
  'Contar hasta 3 y sin retener el aire.', 'Hacerlo sin el dibujo, solo imaginando el cuadrado, en momentos de tensión real.',
  'Si se marea, vuelve a respirar normal. No forzar la retención del aire.',
  lambda c: [mesa(), hoja(240, 50, 220, 220, f'<rect x="280" y="90" width="140" height="140" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>' + texto(350, 80, 'inhala 1-2-3-4', c, 16) + texto(470, 165, 'sostén', c, 16) + texto(350, 260, 'exhala', c, 16)), brazo_mesa(300, 283, 98, c)])

A('El abrazo de la mariposa', '4–12 años', '5 min', 'Básico',
  'Calmarse con un autoabrazo y golpecitos alternados en el pecho, una estrategia que puede usar solo.',
  ['Ninguno'],
  ['Cruza los brazos sobre el pecho, con las manos en los hombros.', 'Engancha los pulgares: ¡es una mariposa!', 'Da golpecitos suaves alternando una mano y la otra.', 'Respira despacio mientras sigues 1 o 2 minutos.', 'Pregunta cómo se siente ahora.'],
  'Hacerlo juntos, frente a frente, imitando al adulto.', 'Usarlo solo cuando se siente nervioso, por ejemplo antes de una prueba.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(330, 272, 'sentado_piernas_cruzadas', 1, c, brazos=((-30, 180), (-20, 175)), expr='calma'), f'<path d="M430 90 q-20 -30 -40 0 q20 30 40 0 q20 -30 40 0 q-20 30 -40 0" fill="{COL["amarillo"]}" opacity=".8"/>'])

A('5-4-3-2-1 con los sentidos', '7–12 años', '5–10 min', 'Intermedio',
  'Volver al presente cuando hay mucha preocupación, usando los sentidos para centrar la atención.',
  ['Ninguno'],
  ['Pide al niño que diga 5 cosas que ve.', 'Luego 4 cosas que puede tocar.', 'Después 3 cosas que escucha.', 'Sigue con 2 cosas que huele y 1 que saborea o le gusta.', 'Pregunta si se siente un poco más tranquilo.'],
  'Solo 3 cosas que ve y 2 que escucha.', 'Que lo haga en silencio, mentalmente, en la escuela.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(220, 272, 'sentado_piernas_cruzadas', 1, c, expr='calma'), ''.join(f'<circle cx="{330 + i * 66}" cy="140" r="28" fill="{col}"/>' + texto(330 + i * 66, 151, str(5 - i), '#fff', 28, 800) for i, col in enumerate([COL['azul'], COL['verde'], COL['amarillo'], COL['naranja'], COL['rojo']]))])

A('Yoga de animales', '4–10 años', '10–15 min', 'Básico',
  'Usar posturas sencillas y respiración para regular la energía del cuerpo y mejorar la conciencia corporal.',
  ['Colchoneta o toalla', 'Tarjetas de animales (opcional)'],
  ['Empiecen respirando juntos sentados.', 'Hagan la postura del gato: en cuatro puntos, arquear y redondear la espalda.', 'Sigan con el perro: manos y pies en el piso, cadera arriba.', 'Luego la cobra: boca abajo, levantar el pecho apoyando las manos.', 'Terminen acostados boca arriba, quietos, respirando 1 minuto.'],
  'Dos posturas y mantenerlas pocos segundos.', 'Encadenar 5 posturas en un «cuento» de animales y sostener cada una 5 respiraciones.',
  'Sin forzar posturas. Evitar si hay dolor de espalda o lesiones.',
  lambda c: [suelo(), colchoneta(140, 560, color='#E3E6F5'), figura(300, 250, 'gateo', 1, c, piernas=((90, 180), (90, 180))), texto(320, 120, 'gato', c, 20), forma('corazon', 480, 150, 40, COL['rosa'])])

A('Cuento para relajarse', '4–10 años', '10 min', 'Básico',
  'Bajar la activación antes de dormir o después de un momento intenso con una relajación guiada.',
  ['Colchoneta o cama', 'Voz suave'],
  ['El niño se acuesta boca arriba y cierra los ojos si quiere.', 'Cuenta despacio una historia: «estás en una playa tibia…».', 'Nombra partes del cuerpo que se ponen pesadas y blandas: pies, piernas, barriga, brazos.', 'Incluye respiraciones lentas en la historia: «las olas suben y bajan».', 'Termina invitándolo a moverse despacio y abrir los ojos.'],
  'Historia de 3 minutos con un peluche sobre la barriga.', 'Que el niño invente y guíe su propio lugar tranquilo.',
  'Ninguna en especial.',
  lambda c: [suelo(), colchoneta(160, 540, color='#E3E6F5'), figura(300, 250, 'boca_arriba', -1, c, expr='calma'), figura(470, 272, 'sentado_piernas_cruzadas', -1, ADULTO, tipo='adulto'), onda(140, 90, 330, 10, 60, COL['celeste'], 6), onda(160, 120, 310, 10, 60, COL['celeste'], 6)])

A('Diario de emociones', '6–12 años', '10 min', 'Intermedio',
  'Registrar emociones del día, reconocer qué las provocó y qué ayudó a manejarlas.',
  ['Cuaderno', 'Lápices de colores', 'Pegatinas de caras (opcional)'],
  ['Cada noche, el niño elige una emoción que sintió hoy.', 'La dibuja o pega una cara.', 'Escribe o dicta qué pasó.', 'Anota qué hizo y si le ayudó.', 'Una vez por semana, miren juntos el diario sin juzgar.'],
  'Solo pintar una cara por día.', 'Agregar la intensidad del 1 al 10 y una estrategia nueva para probar.',
  'Respeta su privacidad si no quiere compartir algo.',
  lambda c: [mesa(), f'<rect x="220" y="60" width="260" height="190" rx="8" fill="#fff" stroke="#DDDDDD" stroke-width="3"/><line x1="350" y1="60" x2="350" y2="250" stroke="#DDDDDD" stroke-width="3"/>', carita(285, 120, 40, 'feliz'), carita(285, 205, 26, 'triste', '#8EC5EA'), ''.join(f'<rect x="370" y="{90 + i * 28}" width="{90 - (i % 2) * 20}" height="8" rx="4" fill="#C9CDD4"/>' for i in range(5)), lapiz(450, 220, -40, 80, COL['morado'])])

A('Frascos de colores de las emociones', '3–7 años', '10 min', 'Básico',
  'Asociar emociones con colores y separar lo que siente para poder nombrarlo.',
  ['Frascos o vasos de colores (amarillo, azul, rojo, verde)', 'Pompones o papelitos'],
  ['Asigna un color a cada emoción: amarillo alegría, azul tristeza, rojo enojo, verde calma.', 'Cuenta situaciones: «se te cayó el helado».', 'El niño pone un pompón en el frasco de la emoción que sentiría.', 'Pregunta: «¿qué te ayudaría?».', 'Al final, miren qué frasco tiene más.'],
  'Solo dos frascos: alegre y triste.', 'Situaciones mezcladas en las que se puede sentir dos cosas a la vez.',
  'Pompones grandes si hay niños pequeños.',
  lambda c: [mesa(), ''.join(vaso_lado(215 + i * 75, 130, 58, 90, col) + carita(244 + i * 75, 175, 16, e, '#fff') for i, (col, e) in enumerate([(COL['amarillo'], 'feliz'), (COL['azul'], 'triste'), (COL['rojo'], 'enojado'), (COL['verde'], 'calma')])), pelota(300, 100, 14, COL['azul']), brazo_mesa(330, 310, 110, c)])

A('Caras de plastilina', '3–7 años', '10–15 min', 'Básico',
  'Expresar emociones modelando caras, uniendo motricidad fina y lenguaje emocional.',
  ['Plastilina de colores', 'Plato o tapa redonda'],
  ['Hagan una bola aplastada para la cara.', 'Pregunta: «¿qué emoción vamos a hacer?».', 'Modelen ojos, cejas y boca según la emoción.', 'Comparen cómo cambian la boca y las cejas entre caras.', 'Hagan una cara para cada miembro de la familia según cómo se siente hoy.'],
  'Usar caras dibujadas y solo poner la boca de plastilina.', 'Modelar emociones combinadas: sorprendido y feliz.',
  'Plastilina no tóxica.',
  lambda c: [mesa(), carita(270, 140, 55, 'enojado', '#F4C9A3'), carita(420, 140, 55, 'feliz', '#E8C9A0'), pelota(300, 240, 18, COL['rosa']), f'<rect x="360" y="225" width="80" height="18" rx="9" fill="{COL["azul"]}"/>'])

A('Escala del 1 al 5', '5–12 años', '10 min', 'Intermedio',
  'Medir cuán grande es un problema y ajustar la reacción a su tamaño real.',
  ['Escala dibujada del 1 al 5 con colores', 'Tarjetas con problemas cotidianos'],
  ['Expliquen la escala: 1 es un problema muy pequeño, 5 es una emergencia.', 'Lee una tarjeta: «se rompió la punta del lápiz».', 'El niño ubica el problema en la escala.', 'Conversen: ¿qué reacción corresponde a ese tamaño?', 'Usen la escala en situaciones reales del día.'],
  'Escala de 3 niveles: pequeño, mediano y grande.', 'Que el niño proponga problemas para cada nivel y las reacciones adecuadas.',
  'Ninguna en especial.',
  lambda c: [suelo(), ''.join(f'<rect x="{170 + i * 76}" y="{200 - i * 30}" width="66" height="{72 + i * 30}" rx="8" fill="{col}"/>' + texto(203 + i * 76, 240, str(i + 1), '#fff', 28, 800) for i, col in enumerate(['#4E9F3D', '#8BC27A', '#F2C94C', '#E07A3F', '#E05A47'])), carta(250, 40, 120, 60, '#fff', rot=-5, contenido=texto(310, 78, 'lápiz roto', c, 16)), flecha(320, 105, 210, 180, -30)])

A('Sacudir el cuerpo', '4–10 años', '5 min', 'Básico',
  'Descargar tensión o energía acumulada con una pausa de movimiento intenso y luego calma.',
  ['Música animada (opcional)'],
  ['De pie, sacudan una mano contando hasta 5.', 'Sigan con la otra mano, una pierna, la otra pierna.', 'Sacudan todo el cuerpo a la vez: ¡como un perro mojado!', 'De repente, quédense quietos y respiren profundo.', 'Repitan contando hasta 4, 3, 2 y 1.'],
  'Sacudir solo las manos sentado.', 'Alternar sacudidas rápidas y lentas al ritmo de la música.',
  'Espacio despejado. Sin saltos si hay vecinos abajo o piso resbaloso.',
  lambda c: [suelo(), figura(330, 272, 'brazos_lados', 1, c), ''.join(f'<path d="M{x} {y} q8 -8 0 -16" stroke="#9AA3AE" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in [(250, 140), (240, 160), (420, 140), (430, 160), (300, 280), (370, 280)]), texto(500, 80, '¡5, 4, 3…!', c, 20)])

A('Caminar en silencio con la campana', '5–12 años', '5–10 min', 'Intermedio',
  'Practicar la atención plena caminando despacio y escuchando un sonido hasta que se apaga.',
  ['Campana, cuenco o un vaso de vidrio y una cuchara'],
  ['Hagan sonar la campana y escuchen en silencio hasta que el sonido desaparezca.', 'El niño levanta la mano cuando ya no oye nada.', 'Caminen muy despacio por la habitación, sintiendo cada pie en el piso.', 'Al sonar la campana, se detienen y respiran.', 'Terminen conversando qué notaron.'],
  'Solo escuchar la campana 3 veces.', 'Caminar con un saquito en la cabeza o llevando un vaso con agua.',
  'Piso despejado.',
  lambda c: [suelo(), campana(450, 110, 1.3), ''.join(f'<path d="M{490 + i * 18} {90 - i * 6} q14 20 0 40" stroke="#9AA3AE" stroke-width="4" fill="none"/>' for i in range(3)), figura(280, 272, 'caminar', 1, c, expr='calma')])

A('El semáforo para resolver problemas', '6–12 años', '10–15 min', 'Intermedio',
  'Usar un procedimiento de 3 pasos para manejar el enojo y resolver un conflicto.',
  ['Semáforo dibujado', 'Situaciones de ejemplo'],
  ['Rojo: «paro, respiro y me calmo».', 'Amarillo: «pienso qué pasa y qué puedo hacer».', 'Verde: «elijo la mejor solución y la pruebo».', 'Practiquen con situaciones inventadas, actuándolas.', 'Pega el semáforo en un lugar visible para usarlo en situaciones reales.'],
  'Usar solo el rojo: parar y respirar.', 'Analizar después un conflicto real con los 3 pasos.',
  'Ninguna en especial.',
  lambda c: [suelo(), semaforo(250, 150, 1.3, 0), figura(400, 272, 'parado', -1, c, brazos=((60, 30), (100, 80)), expr='calma'), texto(520, 100, 'respiro…', c, 20)])

A('La cajita de las preocupaciones', '5–12 años', '10 min', 'Básico',
  'Poner las preocupaciones fuera de la cabeza escribiéndolas y guardándolas, para hablarlas en un momento acordado.',
  ['Caja pequeña decorada', 'Papelitos y lápiz'],
  ['Decoren juntos la caja.', 'Cuando algo le preocupa, el niño lo escribe o lo dibuja en un papel.', 'Lo dobla y lo guarda en la caja.', 'Acuerden un momento del día para abrir la caja y hablar.', 'Al leer cada papel, piensen juntos si se puede hacer algo o dejarlo ir.'],
  'El adulto escribe lo que el niño cuenta.', 'Clasificar las preocupaciones en «puedo hacer algo» y «no depende de mí».',
  'Si las preocupaciones son intensas o persistentes, consulta con un profesional.',
  lambda c: [mesa(), caja_carton(270, 130, 160, 110), f'<rect x="320" y="150" width="60" height="10" rx="5" fill="#8A7550"/>', forma('corazon', 350, 200, 40, COL['rosa']), carta(300, 50, 80, 60, '#fff', rot=-10, contenido=''.join(f'<rect x="312" y="{66 + i * 14}" width="50" height="6" rx="3" fill="#C9CDD4"/>' for i in range(3))), brazo_mesa(420, 400, 95, c)])

A('Dibuja tu enojo', '5–10 años', '10–15 min', 'Básico',
  'Expresar el enojo de forma segura a través del dibujo y luego transformarlo.',
  ['Papel', 'Crayones o marcadores'],
  ['Cuando el niño esté más calmado, invítalo a dibujar cómo se ve su enojo: ¿un volcán?, ¿un monstruo?', 'Pregunta qué color, forma y tamaño tiene.', 'Pregunta qué lo hace crecer y qué lo hace más pequeño.', 'Dibujen al lado el enojo «más pequeño», después de calmarse.', 'Guarden el dibujo para recordarlo la próxima vez.'],
  'Solo pintar con el color del enojo, rayando fuerte.', 'Escribir una carta al enojo diciéndole qué hacer cuando aparezca.',
  'No hacerlo en plena rabieta: primero ayudar a calmarse.',
  lambda c: [mesa(), hoja(200, 50, 300, 220, '<path d="M250 230 L310 110 L370 230 Z" fill="#9AA3AE"/><path d="M290 150 L310 110 L330 150 Z" fill="#E05A47"/><path d="M300 110 q-10 -30 10 -45 M315 108 q10 -30 -5 -50" stroke="#E05A47" stroke-width="8" fill="none" stroke-linecap="round"/>' + carita(440, 190, 30, 'calma', '#8EC5EA')), crayon(460, 110, COL['rojo'], -30)])

A('La rueda de opciones', '6–12 años', '15 min', 'Intermedio',
  'Tener a mano un repertorio de estrategias de calma y elegir una cuando hace falta.',
  ['Plato de cartón', 'Lápices', 'Broche mariposa y una flecha de cartulina (opcional)'],
  ['Dividan el plato en 6 partes.', 'En cada parte, el niño dibuja una estrategia: respirar, abrazar un peluche, tomar agua, contar hasta 10, pedir ayuda, ir a un rincón tranquilo.', 'Coloquen la flecha en el centro.', 'Cuando se sienta mal, gira la rueda o elige una opción.', 'Practiquen cada estrategia en un momento tranquilo.'],
  'Rueda de 3 opciones con dibujos hechos por el adulto.', 'Que evalúe después cuál estrategia le funcionó mejor.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<circle cx="350" cy="155" r="105" fill="#fff" stroke="#DDDDDD" stroke-width="4"/>', ''.join(f'<line x1="350" y1="155" x2="{350 + 105 * math.cos(math.radians(a)):.0f}" y2="{155 + 105 * math.sin(math.radians(a)):.0f}" stroke="#DDDDDD" stroke-width="3"/>' for a in range(0, 360, 60)), ''.join(carita(350 + 65 * math.cos(math.radians(a + 30)), 155 + 65 * math.sin(math.radians(a + 30)), 15, 'calma', col) for a, col in zip(range(0, 360, 60), PAL)), cap(350, 155, 350, 80, 6, '#2F2F3A'), f'<circle cx="350" cy="155" r="8" fill="#2F2F3A"/>'])

A('¿Motor rápido, lento o justo?', '5–10 años', '10 min', 'Intermedio',
  'Reconocer el nivel de energía del cuerpo y aprender actividades para subirlo o bajarlo según la tarea.',
  ['Dibujo de un velocímetro o tres autos (rápido, lento, justo)'],
  ['Explica: nuestro cuerpo es como un motor que a veces va muy rápido, muy lento o justo.', 'Pregunta en qué momentos del día siente cada velocidad.', 'Hagan una lista de actividades que bajan el motor (respirar, abrazo fuerte) y que lo suben (saltar, tomar agua fría).', 'Durante el día, pregúntale: «¿cómo está tu motor?».', 'Elijan juntos una actividad para llegar a «justo».'],
  'Solo rápido y lento, con dibujos de animales (liebre y tortuga).', 'Que el niño elija la estrategia sin ayuda antes de hacer la tarea.',
  'Ninguna en especial.',
  lambda c: [suelo(), f'<path d="M230 220 A120 120 0 0 1 470 220" fill="none" stroke="#E7EAEE" stroke-width="40"/><path d="M230 220 A120 120 0 0 1 290 120" fill="none" stroke="{COL["celeste"]}" stroke-width="40"/><path d="M290 120 A120 120 0 0 1 410 120" fill="none" stroke="{COL["verde"]}" stroke-width="40"/><path d="M410 120 A120 120 0 0 1 470 220" fill="none" stroke="{COL["rojo"]}" stroke-width="40"/>', cap(350, 220, 360, 120, 8, '#2F2F3A'), f'<circle cx="350" cy="220" r="14" fill="#2F2F3A"/>', texto(230, 268, 'lento', '#555A63', 18), texto(350, 268, 'justo', '#555A63', 18), texto(470, 268, 'rápido', '#555A63', 18)])

A('Ritual de buenas noches', '2–8 años', '15–20 min', 'Básico',
  'Crear una secuencia fija antes de dormir que ayude al cuerpo a calmarse y anticipar el descanso.',
  ['Tarjetas con los pasos de la rutina (baño, pijama, dientes, cuento, luz baja)', 'Lámpara tenue'],
  ['Elijan juntos 4 o 5 pasos y su orden.', 'Pongan las tarjetas en la pared del cuarto.', 'Sigan la misma secuencia cada noche.', 'Bajen la luz y el volumen de la voz a medida que avanza.', 'Terminen siempre con el mismo gesto: una canción o una frase.'],
  'Rutina de 3 pasos acompañada por el adulto.', 'Que el niño dirija la rutina mirando las tarjetas.',
  'Evitar pantallas al menos 1 hora antes de dormir.',
  lambda c: [suelo(), f'<rect x="300" y="180" width="260" height="60" rx="10" fill="#E3E6F5"/><rect x="300" y="240" width="260" height="32" fill="{MADERA}"/><rect x="290" y="150" width="20" height="122" rx="6" fill="{MADERA}"/>', figura(470, 212, 'boca_arriba', -1, c, expr='calma'), f'<rect x="330" y="175" width="200" height="45" rx="12" fill="{COL["amarillo"]}" opacity=".7"/>', f'<path d="M150 70 a40 40 0 1 0 40 50 a32 32 0 1 1 -40 -50 Z" fill="{COL["amarillo"]}"/>', forma('estrella', 230, 60, 24, COL['amarillo'])])

A('Temporizador para los cambios', '3–8 años', '5 min', 'Básico',
  'Facilitar las transiciones entre actividades avisando con tiempo y de forma visual.',
  ['Temporizador visual o reloj de arena', 'Tarjeta de «lo que sigue»'],
  ['Antes de terminar una actividad, avisa: «en 5 minutos guardamos».', 'Pon el temporizador a la vista.', 'Muestra la tarjeta de lo que viene después.', 'Cuando suene, ayúdalo a cerrar: «una vuelta más y guardamos».', 'Felicita cuando logre hacer el cambio.'],
  'Aviso de 2 minutos con el adulto acompañando de cerca.', 'Que el niño ponga su propio temporizador.',
  'Ninguna en especial.',
  lambda c: [mesa(), reloj_arena(280, 150, 1.4), carta(380, 90, 110, 130, '#fff', contenido=texto(435, 120, 'después', c, 16) + f'<rect x="405" y="140" width="60" height="50" rx="6" fill="{COL["amarillo"]}"/>'), flecha(320, 150, 370, 150, -20)])

A('Tres cosas buenas de hoy', '5–12 años', '5 min', 'Básico',
  'Fortalecer las emociones positivas y el bienestar recordando cada día tres cosas buenas.',
  ['Cuaderno o frasco y papelitos'],
  ['Antes de dormir o en la cena, cada uno cuenta tres cosas buenas del día.', 'Pueden ser pequeñas: «comí algo rico», «jugué con mi perro».', 'Pregunta: «¿por qué crees que pasó?».', 'Escriban o dibujen las cosas y guárdenlas en un frasco.', 'Lean el frasco cuando haya un día difícil.'],
  'Una sola cosa buena con ayuda del adulto.', 'Agregar «algo que hice por otra persona».',
  'Ninguna en especial.',
  lambda c: [suelo(), f'<path d="M300 110 L420 110 L430 262 Q360 280 290 262 Z" fill="#DFF1FB" stroke="#8EC5EA" stroke-width="5"/><rect x="295" y="90" width="130" height="24" rx="6" fill="{MADERA}"/>', ''.join(forma(f, x, y, 30, col) for f, x, y, col in [('corazon', 330, 230, COL['rosa']), ('estrella', 380, 220, COL['amarillo']), ('circulo', 350, 180, COL['verde']), ('estrella', 400, 170, COL['naranja'])]), figura(200, 272, 'parado', 1, c, brazos=((60, 30), (-10, -20)))])

A('Esperar mi turno', '3–7 años', '10 min', 'Básico',
  'Practicar la espera en juegos por turnos con una señal visual clara de a quién le toca.',
  ['Juego de mesa sencillo o torre de bloques', 'Objeto que indica el turno (una corona de papel, un peluche)'],
  ['Expliquen: quien tiene la corona juega; los demás esperan.', 'Jueguen pasando la corona después de cada jugada.', 'Mientras espera, el niño puede contar, mirar o animar al otro.', 'Celebra cada vez que espera sin quitar el turno.', 'Alarguen un poco los turnos con la práctica.'],
  'Turnos muy cortos entre dos personas.', 'Juegos con 3 o 4 jugadores y turnos más largos.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(220, 272, 'sentado_piernas_cruzadas', 1, ADULTO, tipo='adulto', brazos=((30, 0), (20, -10))), figura(480, 272, 'sentado_piernas_cruzadas', -1, c), f'<path d="M455 150 L462 128 L472 142 L482 124 L492 142 L502 128 L509 150 Z" fill="{COL["amarillo"]}" transform="translate(-6 0)"/>', bloque(330, 232, 40, COL['azul']), bloque(330, 192, 40, COL['rojo']), bloque(335, 152, 30, COL['verde'])])

A('Saber perder', '5–10 años', '15 min', 'Intermedio',
  'Tolerar la frustración de perder un juego usando frases y gestos preparados de antemano.',
  ['Juego de mesa o de cartas corto'],
  ['Antes de jugar, acuerden qué se dice al ganar y al perder: «¡buen juego!».', 'Practiquen la frase y un saludo de manos.', 'Jueguen una partida corta.', 'Si pierde, recuérdale respirar y usar la frase.', 'Al final, nombren algo que les gustó del juego, sin importar quién ganó.'],
  'Juegos muy cortos y el adulto pierde primero mostrando cómo se hace.', 'Juegos largos o competitivos con varios jugadores.',
  'Si la frustración es muy intensa, para el juego y retómalo más tarde.',
  lambda c: [suelo(), figura(250, 272, 'parado', 1, ADULTO, tipo='adulto', brazos=((60, 20), (-5, -5))), figura(440, 272, 'parado', -1, c, brazos=((60, 20), (-5, -5)), expr='calma'), texto(345, 50, '¡buen juego!', c, 22)])

A('Tarjeta para pedir ayuda', '3–8 años', '10 min', 'Básico',
  'Contar con una forma clara de pedir ayuda o una pausa cuando no encuentra las palabras.',
  ['Tarjetas pequeñas con dibujos: «ayuda», «pausa», «no entiendo»', 'Cordón o llavero para llevarlas'],
  ['Hagan juntos las tarjetas con dibujos simples.', 'Expliquen cuándo usar cada una.', 'Practiquen con un juego: el adulto finge un problema y el niño elige la tarjeta.', 'Respondan siempre rápido cuando el niño muestra una tarjeta.', 'Compartan las tarjetas con la escuela si es útil.'],
  'Una sola tarjeta: «ayuda».', 'Que pase de la tarjeta a decir la frase en voz alta.',
  'Ninguna en especial.',
  lambda c: [suelo(), ''.join(carta(150 + i * 110, 60, 95, 120, '#fff', borde=col, contenido=texto(197 + i * 110, 162, t, col, 15)) + f'<circle cx="{197 + i * 110}" cy="105" r="28" fill="{col}" opacity=".85"/>' for i, (t, col) in enumerate([('ayuda', COL['rojo']), ('pausa', COL['amarillo']), ('no entiendo', COL['azul'])])), figura(540, 272, 'parado', -1, c, brazos=((60, 30), (-80, -90)))])

A('Adivina la emoción', '4–10 años', '10 min', 'Básico',
  'Expresar emociones con el cuerpo y reconocerlas en los demás, desarrollando la empatía.',
  ['Tarjetas con nombres o dibujos de emociones'],
  ['Un jugador saca una tarjeta sin mostrarla.', 'Representa la emoción con la cara y el cuerpo, sin hablar.', 'Los demás adivinan qué emoción es.', 'Pregunta: «¿qué podría haber pasado para sentirse así?».', 'Cambien de turno.'],
  'Emociones básicas con la ayuda del dibujo.', 'Emociones complejas (orgullo, vergüenza, celos) o pequeñas escenas con dos personajes.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(250, 272, 'brazos_arriba', 1, c, expr='o'), figura(450, 272, 'sentado_piernas_cruzadas', -1, ADULTO, tipo='adulto'), texto(380, 80, '¿sorpresa?', c, 22)])

A('Respiración del dragón', '4–8 años', '5 min', 'Básico',
  'Soltar tensión con exhalaciones largas y fuertes, de forma lúdica y controlada.',
  ['Tira de papel de seda o servilleta cortada en flecos'],
  ['Sostén la tira de papel frente a la boca del niño.', 'Inhalen por la nariz, llenando la barriga.', 'Soplen fuerte y largo como un dragón que echa fuego: ¡los flecos vuelan!', 'Hagan 3 respiraciones de dragón.', 'Terminen con 3 respiraciones suaves como un dragón dormido.'],
  'Soplar una pluma o una pelotita de papel.', 'Mantener los flecos en movimiento contando hasta 8.',
  'Si se marea, para y respira normal.',
  lambda c: [suelo(), figura(250, 272, 'sentado_piernas_cruzadas', 1, c, brazos=((-20, -30), (-10, -20)), expr='soplo'), ''.join(f'<path d="M{330} {120 + i * 12} q40 {(-1) ** i * 10} 90 {i * 4 - 10}" stroke="{col}" stroke-width="8" fill="none" stroke-linecap="round"/>' for i, col in enumerate([COL['rojo'], COL['naranja'], COL['amarillo'], COL['rojo']])), texto(490, 110, '¡fuuuu!', c, 22)])

A('Peluche en la barriga', '3–8 años', '5 min', 'Básico',
  'Aprender la respiración abdominal viendo cómo sube y baja un peluche sobre la barriga.',
  ['Peluche liviano', 'Colchoneta'],
  ['El niño se acuesta boca arriba con el peluche sobre la barriga.', 'Al inhalar por la nariz, el peluche sube.', 'Al exhalar despacio por la boca, el peluche baja.', 'Que observe el peluche subir y bajar 5 a 10 veces.', 'Pregunta cómo se siente el cuerpo al terminar.'],
  'Hacerlo sentado con la mano en la barriga.', 'Exhalar más largo que la inhalación, contando 3 para entrar y 5 para salir.',
  'Ninguna en especial.',
  lambda c: [suelo(), colchoneta(160, 540, color='#E3E6F5'), figura(320, 250, 'boca_arriba', -1, c, expr='calma'), f'<circle cx="345" cy="212" r="20" fill="#D9A066"/><circle cx="332" cy="196" r="8" fill="#D9A066"/><circle cx="358" cy="196" r="8" fill="#D9A066"/>', flecha(400, 200, 400, 140, 20), flecha(440, 140, 440, 200, 20)])

A('Mi rincón de calma', '3–10 años', '20 min', 'Básico',
  'Preparar juntos un espacio propio para recuperar la calma cuando lo necesite.',
  ['Esquina tranquila', 'Cojines o manta', 'Objetos que le calmen (peluche, libro, botella de la calma, auriculares)'],
  ['Elijan juntos una esquina tranquila de la casa.', 'Pongan cojines y una manta.', 'El niño elige 3 o 4 objetos que le ayudan a calmarse.', 'Expliquen que no es un castigo: es un lugar para sentirse mejor.', 'Cuando lo necesite, sugiere ir al rincón y acompáñalo si lo pide.'],
  'Un solo cojín y un peluche, acompañado por el adulto.', 'Que decida solo cuándo ir y cuánto tiempo quedarse.',
  'Nunca usar el rincón como castigo.',
  lambda c: [suelo(), f'<path d="M140 272 L140 80 L380 80" fill="none" stroke="#C9CDD4" stroke-width="5"/>', cojin(160, 220, 150, 52, '#B9A6D6'), cojin(150, 180, 70, 60, '#8EC5EA'), figura(260, 250, 'sentado_piernas_cruzadas', 1, c, expr='calma'), libro(320, 230, 50, 30, COL['verde']), botella(400, 272, 60, COL['celeste'], COL['morado'], '#B9A6D6')])

A('Espejo de emociones', '4–10 años', '10 min', 'Básico',
  'Imitar expresiones del otro para reconocer gestos y practicar la conexión emocional.',
  ['Ninguno'],
  ['Siéntense frente a frente.', 'Uno pone una cara de emoción y el otro la copia como un espejo.', 'Nombren juntos la emoción.', 'Pasen de una emoción a otra despacio: de triste a feliz.', 'Cambien quién dirige.'],
  'Emociones exageradas y fáciles.', 'Cambiar de emoción sin hablar y que el otro la nombre.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(250, 272, 'sentado_piernas_cruzadas', 1, ADULTO, tipo='adulto', expr='o'), figura(450, 272, 'sentado_piernas_cruzadas', -1, c, expr='o'), f'<line x1="350" y1="60" x2="350" y2="250" stroke="#C9CDD4" stroke-width="4" stroke-dasharray="10 8"/>'])

A('Pausa de agua y movimiento', '4–12 años', '3–5 min', 'Básico',
  'Hacer una pausa corta que combina beber agua y estiramientos para reorganizar el cuerpo y la atención.',
  ['Vaso de agua', 'Espacio para estirarse'],
  ['Cuando note cansancio o inquietud, propón una pausa.', 'Tomen un vaso de agua despacio.', 'Estírense hacia arriba como un árbol, luego hacia los lados.', 'Hagan 5 respiraciones lentas.', 'Vuelvan a la actividad.'],
  'Solo tomar agua y una respiración.', 'Que el niño reconozca cuándo necesita la pausa y la pida.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(270, 272, 'brazos_arriba', 1, c, expr='calma'), mesa_lado(400, 272, 150), vaso_lado(450, 160, 40, 42, COL['celeste'], True)])

A('Plan de calma personal', '7–12 años', '20 min', 'Avanzado',
  'Crear un plan escrito con señales de alarma y estrategias propias para manejar emociones intensas.',
  ['Hoja con tres columnas', 'Lápices'],
  ['Columna 1: «¿Cómo me doy cuenta de que me estoy alterando?» (señales del cuerpo).', 'Columna 2: «¿Qué puedo hacer yo?» (3 estrategias).', 'Columna 3: «¿A quién puedo pedir ayuda?».', 'Revisen el plan juntos y peguen una copia en su cuarto.', 'Después de un momento difícil, revisen si el plan funcionó y ajústenlo.'],
  'Plan con dibujos y una estrategia por columna.', 'Planes distintos para casa y para la escuela.',
  'Si las crisis son frecuentes o muy intensas, busca apoyo profesional.',
  lambda c: [mesa(), hoja(200, 45, 300, 225, ''.join(f'<rect x="{212 + i * 96}" y="60" width="86" height="30" rx="6" fill="{col}"/>' + ''.join(f'<rect x="{220 + i * 96}" y="{108 + j * 28}" width="{64 - j * 8}" height="8" rx="4" fill="#C9CDD4"/>' for j in range(4)) for i, col in enumerate([COL['rojo'], COL['verde'], COL['azul']]))), lapiz(460, 240, -40, 70, COL['morado'])])

A('Respiración de los cinco dedos', '4–10 años', '5 min', 'Básico',
  'Coordinar la respiración lenta con el recorrido del dedo por la mano, una estrategia visible y discreta.',
  ['La propia mano'],
  ['Abre una mano como una estrella sobre la mesa o la pierna.', 'Con el índice de la otra mano, sube por el costado del pulgar mientras inhalas.', 'Baja por el otro costado del pulgar mientras exhalas.', 'Sigue así por cada dedo, subiendo al inhalar y bajando al exhalar.', 'Al terminar los cinco dedos, pregunta cómo se siente.'],
  'Recorrer solo tres dedos, con el adulto guiando el ritmo.', 'Hacerlo con los ojos cerrados o recorrer las dos manos.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<g fill="{PIEL}"><ellipse cx="350" cy="190" rx="55" ry="60"/>' + ''.join(f'<rect x="{x - 13}" y="{y}" width="26" height="{h}" rx="13" transform="rotate({r} {x} {y + h})"/>' for x, y, h, r in [(300, 130, 70, -35), (322, 70, 90, -10), (350, 55, 100, 0), (378, 68, 90, 10), (400, 100, 75, 22)]) + '</g>', f'<path d="M282 150 Q262 100 300 95" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="8 6"/>', flecha(300, 95, 318, 120, 0, c, 5), texto(250, 80, 'inhalo', c, 18), texto(470, 230, 'exhalo', c, 18)])

A('Fuerte como roca, suave como algodón', '4–10 años', '5 min', 'Básico',
  'Diferenciar tensión y relajación en el cuerpo apretando y soltando músculos.',
  ['Ninguno (opcional: una pelota blanda)'],
  ['Sentados o acostados, aprieten los puños fuerte como una roca, contando hasta 5.', 'Suelten despacio: suaves como algodón.', 'Repitan con los brazos, los hombros hacia las orejas y la cara arrugada.', 'Terminen apretando todo el cuerpo y soltando.', 'Pregunta qué parte quedó más relajada.'],
  'Solo manos, con una pelota blanda para apretar.', 'Hacer la secuencia completa con los ojos cerrados y respiración lenta.',
  'Apretar sin dolor. Evitar si hay lesiones.',
  lambda c: [suelo(), figura(240, 272, 'parado', 1, c, brazos=((100, 60), (80, 120)), expr='enojado' if False else 'o'), texto(240, 52, 'roca', '#555A63', 22), figura(460, 272, 'parado', -1, c, brazos=((95, 92), (85, 88)), expr='calma'), texto(460, 52, 'algodón', c, 22), flecha(310, 160, 390, 160, -20)])

A('Mi semáforo de energía en la escuela', '7–12 años', '10 min', 'Intermedio',
  'Trasladar las estrategias de calma al aula con señales discretas acordadas con el docente.',
  ['Tarjeta pequeña con verde, amarillo y rojo', 'Acuerdo con el docente'],
  ['Hagan una tarjeta pequeña que pueda tener en el pupitre.', 'Acuerden estrategias discretas: respirar, apretar una pelota, pedir ir al baño a tomar agua.', 'Hablen con el docente para que conozca las señales.', 'El niño gira la tarjeta al color que siente.', 'Revisen juntos al final de la semana cómo funcionó.'],
  'Solo una señal acordada para pedir una pausa.', 'Que registre en la tarjeta cuántas veces usó cada estrategia.',
  'Coordinar siempre con el docente.',
  lambda c: [suelo(), mesa_lado(280, 272, 220, 90), silla(240, 272), figura(240, 272, 'sentado_silla', 1, c, brazos=((40, 0), (30, -10))), carta(380, 150, 90, 30, '#fff', contenido=''.join(f'<circle cx="{395 + i * 30}" cy="165" r="10" fill="{col}"/>' for i, col in enumerate([COL['verde'], COL['amarillo'], COL['rojo']])))])

A('Lo que hago bien', '5–12 años', '15 min', 'Básico',
  'Fortalecer la autoestima reconociendo cualidades y logros propios, base para tolerar los errores.',
  ['Cartulina grande', 'Hojas de papel verde recortadas', 'Marcadores y pegamento'],
  ['Dibujen un árbol con tronco y ramas en la cartulina.', 'En cada hoja de papel, el niño escribe o dibuja algo que hace bien o un logro.', 'Pega las hojas en el árbol.', 'Agreguen hojas nuevas cada semana.', 'Cuando algo le salga mal, miren el árbol juntos.'],
  'El adulto escribe lo que el niño cuenta y él pega las hojas.', 'Incluir hojas con «algo que me costó y logré mejorar».',
  'Ninguna en especial.',
  lambda c: [suelo(), f'<rect x="330" y="150" width="40" height="122" rx="8" fill="{MADERA}"/>', ''.join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="22" fill="{col}"/>' for x, y, col in [(300, 110, '#5DAE4B'), (350, 80, '#4E9F3D'), (400, 110, '#5DAE4B'), (270, 150, '#4E9F3D'), (430, 150, '#4E9F3D'), (350, 130, '#8BC27A')]), forma('estrella', 350, 80, 24, COL['amarillo']), forma('corazon', 270, 150, 22, COL['rosa']), figura(520, 272, 'parado', -1, c, brazos=((60, 30), (-60, -90)))])
