from ilus import *
ADULTO = '#9AA3AE'
AREA = dict(clave='temprana', nombre='Estimulación temprana', color='#A04B8E', edades='0–2 años',
            desc='Juegos para bebés y niños pequeños que acompañan los grandes logros de los primeros dos años: mirar, agarrar, sentarse, gatear, caminar, explorar y empezar a hacer solos.')
ACT = []
def A(t, edad, dur, nivel, obj, mat, pasos, facil, dificil, prec, il):
    ACT.append(dict(t=t, edad=edad, dur=dur, nivel=nivel, obj=obj, mat=mat, pasos=pasos, facil=facil, dificil=dificil, prec=prec, il=il))

A('Seguir el sonajero con la mirada', '0–4 meses', '3–5 min', 'Básico',
  'Estimular el seguimiento visual y el control de la cabeza moviendo un objeto llamativo frente al bebé.',
  ['Sonajero o juguete de colores contrastantes', 'Manta firme'],
  ['Acuesta al bebé boca arriba sobre la manta, tranquilo y despierto.', 'Muestra el sonajero a unos 25–30 cm de su cara y espera a que lo mire.', 'Muévelo despacio hacia un lado y luego hacia el otro.', 'Si lo sigue, haz también movimientos lentos hacia arriba y hacia abajo.', 'Termina con unos segundos de juego libre y sonrisas.'],
  'Mover el objeto solo unos centímetros y hacerlo sonar para atraer su atención.', 'Hacer círculos lentos o pasar el sonajero de un lado a otro por encima de su cabeza.',
  'Haz pausas si el bebé gira la cara, llora o bosteza: son señales de que necesita descansar.',
  lambda c: [suelo(), colchoneta(140, 560), figura(330, 250, 'boca_arriba', -1, c, tipo='bebe'), f'<g transform="rotate(-20 420 130)"><rect x="415" y="120" width="10" height="50" rx="5" fill="{COL["amarillo"]}"/></g>', pelota(410, 108, 20, COL['rojo']), flecha(360, 70, 470, 70, -25)])

A('Caras frente a frente', '0–6 meses', '3–5 min', 'Básico',
  'Favorecer el contacto visual, la imitación de gestos y el vínculo a través de juegos de caras.',
  ['Ninguno: solo tu cara y tu voz'],
  ['Sostén al bebé recostado sobre tus piernas, mirando hacia ti, a unos 30 cm.', 'Háblale despacio y con voz cantada mientras te mira.', 'Haz un gesto sencillo: sacar la lengua, abrir la boca o sonreír.', 'Espera unos segundos a que intente imitarte.', 'Celebra cualquier respuesta: un sonido, una sonrisa o un movimiento.'],
  'Solo mirarse y hablarle sin pedir imitación.', 'Alternar turnos de sonidos: tú haces «aaa», él responde, tú repites su sonido.',
  'Hazlo cuando el bebé esté tranquilo y alimentado, nunca para despertarlo.',
  lambda c: [suelo(), figura(300, 272, 'sentado_suelo', 1, ADULTO, tipo='adulto'), figura(420, 205, 'boca_arriba', -1, c, tipo='bebe'), texto(440, 100, '¡hola!', c, 22)])

A('Masaje de bebé', '0–12 meses', '5–10 min', 'Básico',
  'Ofrecer estímulos táctiles y de presión suave que ayudan a la calma, la conciencia corporal y el vínculo.',
  ['Toalla suave', 'Aceite vegetal apto para bebés (opcional)', 'Habitación cálida'],
  ['Acuesta al bebé boca arriba sobre la toalla, en una habitación templada.', 'Frota tus manos para calentarlas y pide «permiso» con la mirada y la voz.', 'Desliza las manos despacio por piernas y pies, de arriba hacia abajo.', 'Sigue por la barriga con círculos suaves en el sentido del reloj, y luego brazos y manos.', 'Termina abrazándolo envuelto en la toalla.'],
  'Masajear solo los pies o las manos, con la ropa puesta.', 'Incluir la espalda con el bebé boca abajo sobre tus piernas, mientras le cantas.',
  'No masajear si tiene fiebre, la piel irritada o acaba de comer. Detente si llora o se pone tenso.',
  lambda c: [suelo(), colchoneta(140, 560, color='#F3E3C3'), figura(270, 250, 'boca_arriba', -1, c, tipo='bebe'), figura(470, 272, 'arrodillado', -1, ADULTO, tipo='adulto', brazos=((150, 140), (160, 150)))])

A('La bicicleta', '0–6 meses', '3–5 min', 'Básico',
  'Promover el movimiento de las piernas, la conciencia de la cadera y la relajación de la barriga.',
  ['Manta firme'],
  ['Acuesta al bebé boca arriba y tómalo suavemente de los tobillos o las pantorrillas.', 'Lleva una rodilla hacia la barriga y luego estírala, como pedaleando.', 'Alterna las piernas despacio, al ritmo de una canción.', 'Después junta las dos rodillas hacia la barriga y suelta.', 'Deja que patee libremente al terminar.'],
  'Mover una sola pierna, pocas veces.', 'Ofrecer tus manos como «pedal» para que él empuje con los pies.',
  'Movimientos suaves, sin forzar. Evitar justo después de comer.',
  lambda c: [suelo(), colchoneta(140, 560), figura(300, 250, 'bicho_bolita', 1, c, tipo='bebe'), flecha(360, 120, 400, 160, 30), flecha(400, 100, 360, 70, 30)])

A('Agarrar el aro', '2–6 meses', '3–5 min', 'Básico',
  'Pasar del reflejo de prensión al agarre voluntario y llevar las manos a la línea media.',
  ['Aro de plástico o sonajero liviano', 'Manta firme'],
  ['Acuesta al bebé boca arriba, con las manos libres.', 'Toca su palma con el aro para que abra la mano.', 'Ofrece el aro a la altura de su pecho, en el centro.', 'Espera a que lo tome; si lo suelta, vuelve a ofrecerlo.', 'Cuando lo agarre, tira muy suavemente para que lo sostenga.'],
  'Usar un aro de tela o un pañuelo, fáciles de rodear con los dedos.', 'Ofrecerlo más arriba o a un costado para que estire el brazo a buscarlo.',
  'Juguetes grandes, livianos y sin piezas que se suelten.',
  lambda c: [suelo(), colchoneta(140, 560), figura(320, 250, 'boca_arriba', -1, c, tipo='bebe', brazos=((-80, -80), (-70, -75))), f'<circle cx="352" cy="140" r="22" fill="none" stroke="{COL["rojo"]}" stroke-width="9"/>'])

A('Patadas al globo', '3–8 meses', '5 min', 'Básico',
  'Estimular las patadas intencionales, la fuerza de las piernas y la relación causa y efecto.',
  ['Globo inflado o pelota liviana', 'Cinta o cuerda', 'Manta firme'],
  ['Acuesta al bebé boca arriba.', 'Cuelga el globo de una silla o sostenlo a la altura de sus pies.', 'Toca sus pies con el globo para que lo sienta.', 'Espera a que patee y lo mueva.', 'Celebra cada patada con la voz: «¡pum!».'],
  'Sostener el globo en la mano y acercarlo a sus pies.', 'Alejarlo un poco para que tenga que estirar las piernas.',
  'Supervisión constante: un globo reventado es un riesgo de asfixia. Retíralo al terminar.',
  lambda c: [suelo(), colchoneta(140, 560), figura(300, 250, 'bicho_bolita', -1, c, tipo='bebe'), globo(220, 120, 30, COL['amarillo']), texto(170, 70, '¡pum!', c, 22)])

A('De boca arriba a de lado', '3–7 meses', '5 min', 'Básico',
  'Preparar el giro del cuerpo motivando al bebé a girar hacia los lados para alcanzar un juguete.',
  ['Juguete llamativo', 'Manta firme'],
  ['Acuesta al bebé boca arriba.', 'Muéstrale el juguete y llévalo lentamente hacia un costado, a la altura del piso.', 'Si gira la cabeza y el hombro, ayúdalo empujando suavemente desde la cadera.', 'Déjalo de lado unos segundos jugando con el juguete.', 'Repite hacia el otro lado.'],
  'Ayudar más en la cadera y el hombro para completar el giro.', 'Dejar el juguete un poco más lejos para que complete el giro hasta boca abajo.',
  'Hazlo sobre el piso, nunca en una cama o sofá de donde pueda caer.',
  lambda c: [suelo(), colchoneta(140, 560), figura(300, 250, 'boca_arriba', -1, c, tipo='bebe'), flecha(300, 150, 390, 190, -40), pelota(440, 232, 18, COL['rojo'])])

A('Sentado con apoyo', '4–8 meses', '5–10 min', 'Básico',
  'Fortalecer el tronco y el equilibrio sentado con apoyos que se retiran poco a poco.',
  ['Cojines o almohada en forma de U', 'Juguetes'],
  ['Sienta al bebé en el piso rodeado de cojines detrás y a los costados.', 'Pon un juguete delante, entre sus piernas.', 'Deja que se apoye en las manos si lo necesita.', 'Cuando se mantenga estable, retira un cojín por vez.', 'Quédate cerca para sostenerlo si se inclina.'],
  'Sentarlo entre tus piernas, con su espalda apoyada en tu barriga.', 'Ofrecer el juguete hacia los costados para que gire el tronco sin caer.',
  'Siempre en el piso y con supervisión. Si se cansa, vuelve a acostarlo.',
  lambda c: [suelo(), cojin(255, 210, 50, 62, '#E8C9A0'), cojin(225, 244, 110, 30, '#D9C08F'), figura(300, 272, 'sentado_suelo', 1, c, tipo='bebe'), bloque(380, 242, 30, COL['azul'])])

A('Alcanzar el juguete', '4–9 meses', '5 min', 'Básico',
  'Estimular el alcance con brazos y manos y la coordinación entre lo que ve y lo que toca.',
  ['2 o 3 juguetes de colores', 'Manta'],
  ['Coloca al bebé sentado con apoyo o boca abajo sobre los antebrazos.', 'Pon un juguete frente a él, apenas fuera de su alcance.', 'Anímalo con la voz a buscarlo.', 'Deja que lo tome y lo explore unos segundos.', 'Cambia el juguete de lugar: más a la derecha o más a la izquierda.'],
  'Poner el juguete al alcance de la mano.', 'Ponerlo un poco más lejos para que se incline o se arrastre.',
  'Juguetes sin piezas pequeñas. No dejar que se frustre demasiado: si no llega, acércalo.',
  lambda c: [suelo(), figura(280, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-10, -10), (-5, 0))), bloque(380, 232, 34, COL['amarillo']), pelota(430, 252, 18, COL['verde'])])

A('De una mano a la otra', '5–9 meses', '5 min', 'Básico',
  'Practicar el paso de objetos entre las manos, base de la coordinación entre ambos lados del cuerpo.',
  ['Juguetes livianos y fáciles de agarrar (cubo, aro, sonajero)'],
  ['Sienta al bebé con apoyo.', 'Dale un juguete en una mano.', 'Ofrece un segundo juguete a esa misma mano.', 'Observa si pasa el primero a la otra mano para recibir el nuevo.', 'Si no lo hace, guía suavemente el gesto.'],
  'Ofrecer el juguete en el centro, para que lo tome con las dos manos.', 'Ofrecer juguetes de distintas formas y tamaños.',
  'Sin piezas pequeñas ni cuerdas largas.',
  lambda c: [suelo(), figura(330, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-20, -60), (-10, -40))), bloque(352, 176, 26, COL['rojo']), flecha(350, 150, 400, 150, -25)])

A('Tambor de ollas', '6–14 meses', '5–10 min', 'Básico',
  'Golpear objetos para descubrir sonidos, coordinar el brazo y disfrutar de la causa y el efecto.',
  ['Ollas o recipientes de plástico boca abajo', 'Cuchara de madera'],
  ['Sienta al bebé en el piso con las ollas delante.', 'Golpea tú primero: «pum, pum».', 'Ofrécele la cuchara y espera a que lo intente.', 'Prueba sonidos fuertes y suaves, rápidos y lentos.', 'Terminen guardando todo juntos.'],
  'Golpear con la mano abierta.', 'Imitar ritmos sencillos: dos golpes y pausa.',
  'Cuchara sin astillas. Cuidado con golpes en los dedos y con el ruido excesivo.',
  lambda c: [suelo(), figura(260, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-30, 30), (-40, 40))), f'<rect x="330" y="232" width="90" height="40" rx="6" fill="{GRIS}"/><rect x="320" y="226" width="110" height="10" rx="5" fill="#7E8792"/>', nota(450, 160, c), nota(500, 130, c)])

A('¿Dónde está? ¡Aquí está!', '6–12 meses', '5 min', 'Básico',
  'Trabajar la permanencia del objeto y la atención compartida con el clásico juego de esconderse.',
  ['Pañuelo o paño liviano'],
  ['Sienta al bebé frente a ti.', 'Tápate la cara con el pañuelo y pregunta: «¿dónde está mamá?».', 'Destápate y di: «¡aquí está!» con alegría.', 'Ahora tapa con el pañuelo la cabeza del bebé, apenas.', 'Deja que se lo quite él mismo.'],
  'Taparse solo los ojos con las manos.', 'Esconderse detrás de un mueble dejando ver una parte del cuerpo.',
  'Pañuelo liviano y transparente si es posible. Nunca cubrir la cara del bebé más de un segundo.',
  lambda c: [suelo(), figura(280, 272, 'sentado_suelo', 1, ADULTO, tipo='adulto', brazos=((-60, -100), (-70, -110))), f'<rect x="268" y="110" width="66" height="50" rx="8" fill="{COL["rosa"]}" opacity=".85"/>', figura(440, 272, 'sentado_suelo', -1, c, tipo='bebe'), texto(380, 80, '¿dónde está?', c, 20)])

A('El juguete escondido', '8–14 meses', '5 min', 'Básico',
  'Desarrollar la permanencia del objeto buscando un juguete que el niño vio esconder.',
  ['Juguete pequeño que le guste', 'Pañuelo o vaso opaco'],
  ['Muestra el juguete al bebé y juega un momento con él.', 'Mientras mira, cúbrelo con el pañuelo.', 'Pregunta: «¿dónde está?» y espera.', 'Si lo encuentra, celebra; si no, levanta un poco el pañuelo.', 'Repite escondiéndolo bajo diferentes objetos.'],
  'Dejar una parte del juguete a la vista.', 'Esconderlo bajo uno de dos vasos y que elija el correcto.',
  'Juguete grande para que no pueda tragarlo.',
  lambda c: [mesa(), f'<path d="M300 190 Q340 140 380 190 Z" fill="{COL["rosa"]}"/>', vaso_arriba(470, 150, 30, COL['azul']), brazo_mesa(250, 330, 200, c)])

A('Gatear hacia el juguete', '7–12 meses', '5–10 min', 'Básico',
  'Motivar el gateo para fortalecer brazos, hombros, tronco y la coordinación de ambos lados del cuerpo.',
  ['Pelota que rueda despacio o juguete con sonido', 'Piso limpio y despejado'],
  ['Coloca al bebé en cuatro puntos sobre una superficie firme.', 'Pon el juguete delante, a un metro.', 'Llámalo desde el otro lado, al nivel del piso.', 'Cuando llegue, deja que juegue un momento.', 'Vuelve a alejar el juguete un poco más.'],
  'Ponerlo boca abajo y dejar el juguete cerca para que se arrastre.', 'Gatear subiendo y bajando cojines.',
  'Despeja el piso de objetos pequeños y protege enchufes y esquinas.',
  lambda c: [suelo(), figura(260, 272, 'gateo', 1, c, tipo='bebe'), pelota(470, 255, 17, COL['rojo']), flecha(330, 190, 430, 190, -25)])

A('Meter en la caja', '9–18 meses', '5–10 min', 'Básico',
  'Practicar soltar objetos de forma voluntaria y coordinada dentro de un recipiente.',
  ['Caja o balde', 'Pelotas o bloques grandes'],
  ['Pon la caja delante del niño.', 'Muestra cómo dejas caer una pelota adentro.', 'Dale una pelota y anímalo: «¡adentro!».', 'Celebra cada vez que suelte una dentro.', 'Al final, vuelquen la caja y empiecen otra vez.'],
  'Usar una caja grande y pelotas grandes.', 'Usar un recipiente con abertura pequeña.',
  'Objetos que no quepan en la boca (más grandes que un tubo de papel higiénico).',
  lambda c: [suelo(), figura(270, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-20, 10), (-15, 20))), caja_carton(350, 200, 90, 72, True), pelota(395, 175, 14, COL['azul']), pelota(470, 258, 13, COL['rojo'])])

A('Sacar pañuelos de la caja', '8–14 meses', '5 min', 'Básico',
  'Fortalecer la pinza y el tirar de objetos, con una actividad que a los bebés les encanta.',
  ['Caja vacía de pañuelos', 'Pañuelos de tela o trozos de tela de colores'],
  ['Mete los pañuelos de tela dentro de la caja, dejando una punta afuera.', 'Muestra cómo tiras de una punta.', 'Deja que el bebé saque los pañuelos uno a uno.', 'Nombra el color de cada pañuelo.', 'Vuelvan a guardarlos para repetir.'],
  'Dejar las puntas bien afuera.', 'Meter las puntas para que tenga que buscarlas con dos dedos.',
  'Telas grandes y bien cosidas, sin hilos sueltos.',
  lambda c: [mesa(), f'<rect x="270" y="130" width="160" height="100" rx="8" fill="{COL["azul"]}"/><ellipse cx="350" cy="165" rx="45" ry="14" fill="#2C5F96"/>', f'<path d="M340 160 Q330 110 370 90" stroke="{COL["rojo"]}" stroke-width="22" fill="none" stroke-linecap="round"/>', f'<path d="M455 200 q20 -20 40 0 q-20 20 -40 0" fill="{COL["amarillo"]}"/>', brazo_mesa(420, 375, 95, c)])

A('Recoger aritos de cereal', '9–15 meses', '5–10 min', 'Básico',
  'Desarrollar la pinza fina entre pulgar e índice recogiendo trocitos de alimento blando.',
  ['Cereal de aritos que se deshace en la boca', 'Plato o bandeja de la silla de comer'],
  ['Sienta al bebé en su silla de comer.', 'Pon 5 o 6 aritos separados en la bandeja.', 'Deja que intente tomarlos con los dedos.', 'Si usa toda la mano, muestra cómo tomarlos con dos dedos.', 'Puede comerlos: es parte del juego.'],
  'Usar trozos un poco más grandes de alimento blando.', 'Poner los aritos dentro de un recipiente para que los saque.',
  'Solo alimentos que se deshacen fácilmente y que el bebé ya come. Siempre sentado y con un adulto mirando.',
  lambda c: [mesa(), plato(330, 150, 70), ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="#D9AE2A" stroke-width="6"/>' for x, y in [(300, 130), (345, 120), (330, 170), (370, 160), (300, 175), (440, 110)]), brazo_mesa(420, 395, 165, c)])

A('Pararse con apoyo', '9–12 meses', '5–10 min', 'Básico',
  'Fortalecer las piernas y el equilibrio motivando al bebé a ponerse de pie agarrado de un mueble.',
  ['Sofá o mesa baja firme', 'Juguetes'],
  ['Coloca un juguete atractivo sobre el sofá.', 'Sienta o arrodilla al bebé frente al sofá.', 'Anímalo a apoyarse y ponerse de pie para alcanzarlo.', 'Ayuda empujando suavemente desde la cadera si lo necesita.', 'Deja que juegue de pie apoyado unos minutos.'],
  'Empezar de rodillas con apoyo en el sofá.', 'Poner el juguete en un extremo para que dé pasos laterales.',
  'Muebles estables, sin esquinas filosas. Piso antideslizante.',
  lambda c: [suelo(), f'<rect x="330" y="180" width="230" height="92" rx="14" fill="#E8C9A0"/><rect x="330" y="150" width="230" height="40" rx="14" fill="#D9C08F"/>', bloque(470, 118, 32, COL['rojo']), figura(300, 272, 'parado', 1, c, tipo='bebe', brazos=((-10, -5), (-5, 0)))])

A('Primeros pasos con la caja', '10–16 meses', '10 min', 'Básico',
  'Practicar los primeros pasos empujando una caja firme que da apoyo y seguridad.',
  ['Caja de cartón firme con peso dentro (libros)', 'Pasillo despejado'],
  ['Mete libros en la caja para que no se deslice demasiado rápido.', 'Ayuda al niño a ponerse de pie detrás de la caja con las manos encima.', 'Anímalo a empujar y caminar detrás.', 'Ponte al otro lado del pasillo y llámalo.', 'Celebra cada recorrido.'],
  'Sostenerlo tú de la cintura mientras empuja.', 'Empujar la caja con algo encima sin que se caiga.',
  'Pasillo sin escaleras ni alfombras sueltas. Que la caja no vuelque.',
  lambda c: [suelo(), figura(240, 272, 'empujar', 1, c, tipo='bebe'), caja_carton(320, 210, 110, 62), flecha(450, 160, 560, 160, -25)])

A('Pasos de un adulto a otro', '11–16 meses', '5–10 min', 'Básico',
  'Ganar confianza en la marcha independiente dando pasos cortos entre dos adultos.',
  ['Dos adultos', 'Piso despejado'],
  ['Un adulto sostiene al niño de pie.', 'El otro adulto se agacha a pocos pasos, con los brazos abiertos.', 'Suelten al niño y llámenlo con entusiasmo.', 'Recíbanlo con un abrazo.', 'Aumenten la distancia poco a poco.'],
  'Empezar con 2 o 3 pasos de distancia.', 'Caminar llevando un juguete en las manos.',
  'Piso libre de obstáculos. Estar cerca para sostenerlo.',
  lambda c: [suelo(), figura(180, 272, 'arrodillado', 1, ADULTO, tipo='adulto', brazos=((-10, -20), (0, -10))), figura(350, 272, 'caminar', 1, c, tipo='bebe', brazos=((-40, -40), (-30, -30))), figura(530, 272, 'arrodillado', -1, ADULTO, tipo='adulto', brazos=((-10, -20), (0, -10)))])

A('Torre de dos vasos', '12–18 meses', '5 min', 'Básico',
  'Iniciar la construcción, la precisión al soltar y la coordinación entre ojos y manos.',
  ['Vasos de plástico o bloques grandes'],
  ['Siéntate con el niño en la mesa o el piso.', 'Pon un vaso boca abajo y otro encima: «¡una torre!».', 'Derríbala juntos y celebren.', 'Dale dos vasos para que lo intente.', 'Si lo logra, prueben con tres.'],
  'Bloques blandos o grandes, fáciles de apilar.', 'Torres de 4 a 6 vasos.',
  'Vasos irrompibles.',
  lambda c: [mesa(), vaso_lado(310, 200, 70, 70, COL['rojo']), vaso_lado(310, 130, 70, 70, COL['azul']), vaso_lado(440, 210, 60, 60, COL['verde']), brazo_mesa(420, 380, 120, c)])

A('Botella de sonidos', '6–18 meses', '5 min', 'Básico',
  'Explorar sonidos agitando botellas y relacionar el movimiento del brazo con el sonido.',
  ['2 o 3 botellas plásticas pequeñas', 'Arroz, garbanzos, cascabeles', 'Cinta adhesiva fuerte'],
  ['Llena cada botella con un material distinto.', 'Cierra la tapa y sella con cinta adhesiva.', 'Agita una botella para que el bebé escuche.', 'Dale la botella y anímalo a agitarla.', 'Compara: «este suena fuerte, este suena suave».'],
  'Una sola botella con cascabeles.', 'Bailar al ritmo de una canción agitando la botella.',
  'Tapa bien sellada con cinta. Revisar antes de cada uso que no se abra.',
  lambda c: [suelo(), figura(260, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-50, -60), (-40, -50))), botella(330, 205, 55, COL['celeste'], COL['rojo'], '#E8C9A0'), botella(440, 272, 70, COL['celeste'], COL['verde'], '#F2C94C'), texto(360, 120, 'chis chis', c, 18)])

A('Abrir y cerrar cajitas', '12–24 meses', '5–10 min', 'Básico',
  'Practicar movimientos de manos y muñecas abriendo recipientes para encontrar sorpresas.',
  ['Cajitas o recipientes con tapa fácil', 'Juguetes pequeños pero seguros para esconder'],
  ['Esconde un juguete dentro de cada recipiente.', 'Muestra cómo abres la tapa.', 'Deja que el niño intente abrirla.', 'Celebra el hallazgo y vuelvan a cerrar.', 'Usen distintos tipos de tapa: a presión, de bisagra.'],
  'Tapas que solo se apoyan encima.', 'Tapas de rosca grandes.',
  'Juguetes que no quepan en la boca.',
  lambda c: [mesa(), f'<rect x="230" y="150" width="90" height="70" rx="8" fill="{COL["amarillo"]}"/><rect x="225" y="140" width="100" height="18" rx="6" fill="{COL["mostaza"]}"/>', f'<rect x="360" y="170" width="90" height="70" rx="8" fill="{COL["verde"]}"/><rect x="380" y="105" width="100" height="18" rx="6" fill="#3E7F31" transform="rotate(-25 430 114)"/>', pelota(405, 190, 16, COL['rojo']), brazo_mesa(470, 440, 110, c)])

A('Tubo y pelotas', '12–24 meses', '5–10 min', 'Básico',
  'Observar la causa y el efecto, seguir con la mirada y practicar soltar con precisión.',
  ['Tubo de cartón largo o de papel de cocina', 'Pelotas pequeñas que pasen por el tubo (pero no quepan en la boca)', 'Cinta adhesiva'],
  ['Pega el tubo inclinado contra la pared o una silla.', 'Muestra cómo metes una pelota arriba.', 'Miren juntos cómo sale por abajo: «¡ahí está!».', 'Deja que el niño meta las pelotas.', 'Pon un recipiente abajo para recogerlas.'],
  'Tubo muy inclinado y pelotas grandes.', 'Dos tubos y elegir por cuál meter la pelota.',
  'Pelotas de más de 4,5 cm de diámetro para evitar asfixia.',
  lambda c: [suelo(), f'<rect x="300" y="40" width="40" height="200" rx="10" fill="{CAJA}" stroke="{CAJA_B}" stroke-width="3" transform="rotate(-30 320 140)"/>', pelota(250, 70, 16, COL['rojo']), cesta(390, 228, 80, 44), pelota(430, 222, 14, COL['azul']), figura(190, 272, 'parado', 1, c, tipo='bebe', brazos=((-60, -70), (-50, -60)))])

A('Pintar con yogur', '8–18 meses', '10 min', 'Básico',
  'Explorar texturas con las manos de forma segura y dejar huellas en una superficie.',
  ['Yogur natural', 'Colorante alimentario (opcional)', 'Bandeja o la mesa de la silla de comer'],
  ['Sienta al bebé en su silla de comer.', 'Pon cucharadas de yogur en la bandeja.', 'Toca tú primero y haz rayas con el dedo.', 'Deja que explore con las manos: aplastar, untar, hacer caminos.', 'Al final, limpien juntos con un paño.'],
  'Explorar con una cuchara si no quiere tocar con la mano.', 'Hacer rayas y círculos imitando al adulto.',
  'Solo alimentos que el bebé ya come. Si rechaza la textura, no insistas.',
  lambda c: [mesa(), f'<path d="M260 140 q40 -40 90 0 q40 40 90 -10" fill="none" stroke="#F5E6C8" stroke-width="30" stroke-linecap="round"/>', f'<path d="M270 210 q60 30 140 0" fill="none" stroke="#F2B8C6" stroke-width="22" stroke-linecap="round"/>', brazo_mesa(420, 410, 205, c)])

A('Cesto de los tesoros', '6–12 meses', '10–15 min', 'Básico',
  'Explorar libremente objetos cotidianos de distintas texturas, pesos, formas y sonidos.',
  ['Canasta baja', '8–10 objetos seguros: cuchara de madera, esponja, cepillo suave, tela, colador, pelota de lana'],
  ['Arma la canasta con objetos variados y limpios.', 'Sienta al bebé junto a la canasta.', 'Deja que elija, toque, golpee y se lleve objetos a la boca.', 'Obsérvalo sin intervenir demasiado; nombra lo que toma.', 'Cambia algunos objetos cada semana.'],
  'Empezar con 3 o 4 objetos.', 'Incluir objetos que se abren o encajan.',
  'Revisa que ningún objeto sea pequeño, filoso o tenga piezas que se suelten. Supervisión constante.',
  lambda c: [suelo(), cesta(350, 212, 130, 60), f'<rect x="375" y="190" width="14" height="40" rx="6" fill="{MADERA}" transform="rotate(-20 382 210)"/>', pelota(430, 200, 18, COL['rosa']), f'<rect x="395" y="196" width="30" height="20" rx="5" fill="{COL["amarillo"]}"/>', figura(270, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-10, 10), (-5, 15)))])

A('Juegos frente al espejo', '4–12 meses', '5 min', 'Básico',
  'Despertar el interés por su propia imagen, el contacto visual y la imitación de gestos.',
  ['Espejo irrompible', 'Manta'],
  ['Coloca el espejo frente al bebé, sentado o boca abajo.', 'Señala su imagen: «¿quién es? ¡eres tú!».', 'Haz gestos en el espejo: sonreír, aplaudir, abrir la boca.', 'Nombra partes de la cara tocándolas.', 'Termina con un beso al bebé del espejo.'],
  'Solo mirarse juntos.', 'Esconder la cara y volver a aparecer en el espejo.',
  'Usar espejos irrompibles o de juguete, bien fijos.',
  lambda c: [suelo(), espejo(400, 90, 110, 182), figura(300, 272, 'sentado_suelo', 1, c, tipo='bebe'), figura(470, 230, 'sentado_suelo', -1, c, tipo='bebe', escala=.55)])

A('Canciones con gestos', '8–24 meses', '5 min', 'Básico',
  'Imitar movimientos de manos al ritmo de canciones, uniendo lenguaje, ritmo y motricidad.',
  ['Canciones infantiles con gestos (por ejemplo, «Los cinco lobitos» o «Palmas, palmitas»)'],
  ['Siéntate frente al niño.', 'Canta despacio haciendo los gestos con las manos.', 'Toma sus manos para hacer el gesto juntos.', 'Repite la canción varias veces: la repetición le encanta.', 'Haz una pausa antes del gesto final para que lo anticipe.'],
  'Una sola canción con un gesto (aplaudir).', 'Canciones con varios gestos seguidos.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(250, 272, 'sentado_suelo', 1, ADULTO, tipo='adulto', brazos=((-40, -80), (-30, -70))), figura(430, 272, 'sentado_suelo', -1, c, tipo='bebe', brazos=((-40, -80), (-30, -70))), nota(340, 110, c), nota(380, 80, c, .8)])

A('¿Dónde está tu nariz?', '12–24 meses', '5 min', 'Básico',
  'Reconocer partes del cuerpo, comprender palabras y señalar con el dedo índice.',
  ['Muñeco o peluche (opcional)', 'Espejo (opcional)'],
  ['Siéntate frente al niño.', 'Toca tu nariz y di: «nariz».', 'Pregunta: «¿dónde está tu nariz?» y ayúdalo a tocarla.', 'Sigue con ojos, boca, orejas, manos y pies.', 'Busquen las mismas partes en el muñeco.'],
  'Solo 2 o 3 partes del cuerpo, siempre las mismas.', 'Que señale las partes en un dibujo o en el muñeco.',
  'Cuidado al tocar los ojos: solo señalar.',
  lambda c: [suelo(), figura(300, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-80, -120), (-70, -110))), f'<circle cx="440" cy="225" r="28" fill="#D9A066"/><circle cx="420" cy="200" r="11" fill="#D9A066"/><circle cx="460" cy="200" r="11" fill="#D9A066"/><circle cx="430" cy="222" r="3" fill="#2F2F3A"/><circle cx="450" cy="222" r="3" fill="#2F2F3A"/><ellipse cx="440" cy="234" rx="7" ry="5" fill="#2F2F3A"/><circle cx="440" cy="268" r="24" fill="#D9A066"/>', texto(380, 120, '¿nariz?', c, 20)])

A('Libro para tocar', '6–18 meses', '5 min', 'Básico',
  'Combinar lenguaje, atención y exploración táctil mirando un libro con texturas.',
  ['Libro de cartón o de tela con texturas', 'O cartulinas con trozos de tela, lija fina y algodón pegados'],
  ['Sienta al bebé en tu regazo.', 'Abre el libro y nombra lo que ven.', 'Guía su mano para tocar cada textura: «suave», «rasposo».', 'Deja que pase las páginas, aunque sea varias a la vez.', 'Lean el mismo libro muchas veces.'],
  'Mirar una sola página y tocarla.', 'Que señale el dibujo que nombras.',
  'Libros de cartón o tela sin partes que se despeguen.',
  lambda c: [mesa(), f'<rect x="230" y="110" width="240" height="140" rx="8" fill="#fff" stroke="#DDDDDD" stroke-width="3"/><line x1="350" y1="110" x2="350" y2="250" stroke="#DDDDDD" stroke-width="3"/>', f'<rect x="250" y="135" width="80" height="80" rx="8" fill="#F2B8C6"/><rect x="370" y="135" width="80" height="80" rx="8" fill="#C9CDD4"/>', ''.join(f'<circle cx="{380 + (i % 4) * 20}" cy="{148 + (i // 4) * 20}" r="3" fill="#9AA3AE"/>' for i in range(16)), brazo_mesa(260, 290, 190, c)])

A('Subir y bajar un escalón', '12–24 meses', '5–10 min', 'Básico',
  'Fortalecer piernas y equilibrio practicando subir y bajar un escalón bajo de la mano.',
  ['Escalón bajo, cojín firme o libro grueso y estable'],
  ['Coloca el escalón en un lugar despejado.', 'Toma al niño de una mano.', 'Anímalo a subir un pie y luego el otro.', 'Para bajar, que se dé la vuelta o baje de frente agarrado de tu mano.', 'Repitan varias veces y celebren.'],
  'Usar un escalón muy bajo y sostenerlo de las dos manos.', 'Subir y bajar agarrado solo de un dedo tuyo.',
  'Escalón firme que no se deslice. Siempre con la mano del adulto.',
  lambda c: [suelo(), f'<rect x="330" y="232" width="140" height="40" rx="6" fill="{CAJA}" stroke="{CAJA_B}" stroke-width="3"/>', figura(370, 232, 'caminar', 1, c, tipo='bebe'), figura(260, 272, 'parado', 1, ADULTO, tipo='adulto', brazos=((60, 20), (30, 10)))])

A('Rodar la pelota entre dos', '12–24 meses', '5–10 min', 'Básico',
  'Iniciar el juego por turnos, el seguimiento visual y la coordinación de brazos con una pelota.',
  ['Pelota mediana y blanda'],
  ['Siéntense en el piso frente a frente, con las piernas abiertas.', 'Rueda la pelota despacio hacia el niño.', 'Anímalo a empujarla de vuelta hacia ti.', 'Di «¡tuya!», «¡mía!» en cada turno.', 'Separen un poco más las distancias.'],
  'Sentarse muy cerca.', 'Rodar la pelota para derribar una torre de vasos.',
  'Pelota blanda y liviana.',
  lambda c: [suelo(), figura(200, 272, 'sentado_suelo', 1, ADULTO, tipo='adulto', brazos=((30, 30), (20, 25))), figura(510, 272, 'sentado_suelo', -1, c, tipo='bebe', brazos=((30, 30), (20, 25))), pelota(360, 254, 18, COL['rojo']), flecha(300, 220, 420, 220, -15)])

A('Llenar y vaciar en el baño', '9–24 meses', '10 min', 'Básico',
  'Explorar el agua, practicar llenar y vaciar recipientes y coordinar ambas manos.',
  ['Vasos, jarritas y coladores de plástico', 'Bañera con poca agua o una tina en el piso'],
  ['Prepara agua tibia, poca profundidad.', 'Ofrece vasos y jarritas.', 'Muestra cómo llenas un vaso y lo vacías en otro.', 'Deja que experimente libremente.', 'Nombra: «lleno», «vacío», «cae el agua».'],
  'Solo salpicar y vaciar un vaso.', 'Verter de una jarra a un vaso sin derramar mucho.',
  'Nunca dejar al niño solo en el agua, ni un segundo. Revisar la temperatura.',
  lambda c: [suelo(), f'<path d="M200 190 L520 190 L500 270 L220 270 Z" fill="#DFF1FB" stroke="#8EC5EA" stroke-width="6"/>', figura(330, 262, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-30, -50), (-20, -40))), vaso_lado(380, 140, 40, 45, COL['amarillo']), f'<path d="M395 186 q4 20 0 40" stroke="#8EC5EA" stroke-width="7" fill="none" stroke-linecap="round"/>'])

A('Comer con los dedos', '8–14 meses', '15 min', 'Básico',
  'Favorecer la autonomía al comer y la pinza fina tomando trozos blandos de comida.',
  ['Silla de comer', 'Trozos blandos y adecuados para su edad (banana, pan, verduras cocidas)'],
  ['Sienta al bebé bien erguido en su silla, con los pies apoyados si es posible.', 'Pon pocos trozos en la bandeja.', 'Deja que los tome y los lleve a la boca.', 'Come tú también al mismo tiempo, como modelo.', 'Acepta que se ensucie: es parte del aprendizaje.'],
  'Trozos más grandes y alargados, fáciles de sostener con la mano.', 'Trozos más pequeños para tomar con pinza.',
  'Alimentos blandos y adaptados a su edad. Nunca frutos secos enteros, uvas enteras ni trozos duros. Siempre sentado y con un adulto.',
  lambda c: [mesa(), plato(320, 160, 75), fruta('platano', 300, 140, .9), fruta('brocoli', 345, 175, .8), f'<rect x="300" y="185" width="30" height="16" rx="5" fill="#E8C9A0"/>', brazo_mesa(430, 400, 170, c)])

A('Saca el brazo', '12–24 meses', '5 min', 'Básico',
  'Participar en el vestido colaborando con movimientos sencillos: sacar brazos y piernas.',
  ['Ropa holgada', 'Espejo (opcional)'],
  ['Al vestir o desvestir, avisa lo que vas a hacer.', 'Pasa la camiseta por la cabeza y di: «¡saca el brazo!».', 'Espera a que empuje el brazo por la manga.', 'Haz lo mismo con el pantalón: «¡mete el pie!».', 'Celebra cada vez que colabore.'],
  'Que solo empuje cuando tú ya tienes la manga lista.', 'Que se quite solo los calcetines y el gorro.',
  'Ropa holgada para evitar frustración.',
  lambda c: [suelo(), figura(300, 272, 'sentado_suelo', 1, c, tipo='bebe', brazos=((-20, -30), (-10, -20))), figura(440, 272, 'arrodillado', -1, ADULTO, tipo='adulto', brazos=((170, 175), (175, 180))), texto(370, 110, '¡saca el brazo!', c, 19)])

A('Pequeño ayudante', '15–24 meses', '5–10 min', 'Básico',
  'Imitar tareas del hogar, desarrollando el juego simbólico, la motricidad y el sentido de participación.',
  ['Escoba o trapo pequeño', 'Canasta de ropa', 'Juguetes para guardar'],
  ['Invita al niño a ayudarte en una tarea sencilla.', 'Dale su propio trapo o escoba pequeña.', 'Haz la tarea a su lado para que te imite.', 'Pide cosas simples: «pon la media en la canasta».', 'Agradécele su ayuda.'],
  'Solo llevar un objeto de un lugar a otro.', 'Guardar juguetes por tipo: pelotas en una caja, bloques en otra.',
  'Nunca productos de limpieza al alcance.',
  lambda c: [suelo(), figura(300, 272, 'caminar', 1, c, tipo='bebe', brazos=((40, 60), (35, 55))), cap(330, 210, 380, 268, 6, MADERA), f'<path d="M365 262 L400 262 L395 272 L360 272 Z" fill="{COL["amarillo"]}"/>', cesta(440, 225, 90, 47)])

A('Arrastrar el juguete', '12–24 meses', '5–10 min', 'Básico',
  'Caminar tirando de una cuerda, coordinando la marcha con el uso de las manos y mirando hacia atrás.',
  ['Caja pequeña o carrito con cuerda corta (menos de 30 cm)', 'Peluche'],
  ['Ata una cuerda corta a una caja y pon un peluche dentro.', 'Muestra cómo tiras para pasear al peluche.', 'Dale la cuerda al niño.', 'Caminen juntos por la casa.', 'Que mire hacia atrás de vez en cuando para ver al peluche.'],
  'Caminar en línea recta por un pasillo.', 'Esquivar cojines mientras tira del carrito.',
  'Cuerda corta y supervisión: nunca dejar cuerdas largas al alcance de niños pequeños.',
  lambda c: [suelo(), figura(380, 272, 'caminar', 1, c, tipo='bebe', brazos=((120, 110), (130, 120))), cuerda([(362, 236), (300, 258), (250, 258)], '#C99A1E', 4), caja_carton(170, 230, 80, 42), f'<circle cx="210" cy="216" r="16" fill="#D9A066"/>'])

A('Caballito en las rodillas', '6–18 meses', '5 min', 'Básico',
  'Ofrecer movimiento rítmico y suave que estimula el equilibrio y el control del tronco.',
  ['Silla firme', 'Canción con ritmo («Arre caballito»)'],
  ['Siéntate en una silla y pon al bebé sentado sobre tus rodillas, frente a ti.', 'Sostenlo firme por el tronco.', 'Mueve las rodillas arriba y abajo al ritmo de la canción.', 'Al final de la canción, inclínalo un poquito hacia atrás de forma segura: «¡se cayó!».', 'Repite si sonríe y lo disfruta.'],
  'Movimientos muy suaves y lentos.', 'Cambiar de velocidad: al paso, al trote y al galope.',
  'Sostén siempre el tronco y la cabeza si aún no los controla bien. Detente si llora o se asusta.',
  lambda c: [suelo(), silla(250, 272, 1), figura(250, 272, 'sentado_silla', 1, ADULTO, tipo='adulto', brazos=((-20, -60), (-10, -50))), figura(330, 175, 'sentado_suelo', -1, c, tipo='bebe'), flecha(420, 110, 420, 50, 30), texto(500, 90, 'arre', c, 20)])

A('Apilar los aros', '12–24 meses', '5–10 min', 'Básico',
  'Coordinar ojos y manos ensartando aros en un palo, primero sin orden y luego por tamaño.',
  ['Juguete de aros apilables', 'O tubo de cartón fijo y aros de cartón'],
  ['Saca los aros y déjalos al alcance del niño.', 'Muestra cómo pasas un aro por el palo.', 'Deja que meta los aros sin importar el orden.', 'Cuando lo domine, muestra el orden de grande a pequeño.', 'Al final, saquen todos los aros para empezar otra vez.'],
  'Usar solo los 2 o 3 aros más grandes.', 'Ordenar todos los aros por tamaño.',
  'Juguete sin piezas pequeñas.',
  lambda c: [mesa(), f'<rect x="335" y="80" width="18" height="150" rx="8" fill="{MADERA}"/><rect x="290" y="220" width="110" height="20" rx="8" fill="{MADERA}"/>', f'<rect x="300" y="198" width="90" height="22" rx="11" fill="{COL["rojo"]}"/><rect x="308" y="176" width="74" height="22" rx="11" fill="{COL["naranja"]}"/><rect x="316" y="154" width="58" height="22" rx="11" fill="{COL["amarillo"]}"/>', f'<rect x="420" y="140" width="50" height="20" rx="10" fill="{COL["verde"]}"/>', brazo_mesa(470, 440, 160, c)])

A('Bailar y parar', '12–24 meses', '5 min', 'Básico',
  'Moverse con la música y detenerse cuando se apaga, practicando equilibrio, ritmo y atención.',
  ['Música alegre', 'Espacio despejado'],
  ['Pon una canción y bailen juntos.', 'Muestra movimientos simples: aplaudir, girar, balancearse.', 'Detén la música y quédense quietos: «¡alto!».', 'Vuelve a encender la música y sigan bailando.', 'Celebren al final con un aplauso.'],
  'Bailar en brazos del adulto.', 'Cambiar de movimiento cada vez que vuelve la música.',
  'Espacio libre de muebles con esquinas.',
  lambda c: [suelo(), figura(250, 272, 'brazos_arriba', 1, ADULTO, tipo='adulto', escala=.82), figura(400, 272, 'brazos_lados', -1, c, tipo='bebe'), nota(480, 130, c), nota(530, 100, c, .8)])
