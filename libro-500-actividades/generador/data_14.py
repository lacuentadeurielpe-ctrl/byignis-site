from ilus import *
ADULTO = '#9AA3AE'
AREA = dict(clave='alimentacion', nombre='Alimentación y motricidad oral', color='#7E9A3A', edades='8 meses–10 años',
            desc='Juegos para fortalecer labios, lengua y mejillas, y para que comer sea una experiencia tranquila: explorar alimentos nuevos sin presión, masticar mejor, sentarse bien y disfrutar la mesa en familia.')
ACT = []
def A(t, edad, dur, nivel, obj, mat, pasos, facil, dificil, prec, il):
    ACT.append(dict(t=t, edad=edad, dur=dur, nivel=nivel, obj=obj, mat=mat, pasos=pasos, facil=facil, dificil=dificil, prec=prec, il=il))

def cara_grande(c, expr='feliz', extra=''):
    return [f'<circle cx="350" cy="150" r="98" fill="{PELO}"/><circle cx="356" cy="158" r="92" fill="{PIEL}"/>',
            '<circle cx="320" cy="135" r="9" fill="#2F2F3A"/><circle cx="392" cy="135" r="9" fill="#2F2F3A"/>', extra]

A('Caras locas con la lengua', '3–8 años', '5 min', 'Básico',
  'Mejorar la movilidad y el control de la lengua con juegos de imitación frente al espejo.',
  ['Espejo'],
  ['Siéntense frente al espejo.', 'Saca la lengua lo más que puedas y que el niño te imite.', 'Muevan la lengua hacia arriba (tocar la nariz) y hacia abajo (tocar el mentón).', 'Ahora a los lados: de una comisura a la otra, como un limpiaparabrisas.', 'Terminen haciendo círculos alrededor de los labios.'],
  'Solo sacar y meter la lengua.', 'Secuencias rápidas: arriba, abajo, derecha, izquierda.',
  'Ninguna en especial.',
  lambda c: cara_grande(c, extra=f'<path d="M325 195 Q356 210 387 195" fill="#8C3B3B"/><ellipse cx="356" cy="215" rx="18" ry="24" fill="#E8848C"/>' + flecha(410, 230, 450, 180, -20) + flecha(300, 230, 260, 180, 20)))

A('Lamer el yogur de los labios', '3–8 años', '5 min', 'Básico',
  'Fortalecer la punta de la lengua y su control limpiando un poco de alimento alrededor de los labios.',
  ['Yogur, puré de frutas o miel (miel solo mayores de 1 año)', 'Espejo'],
  ['Pon un poquito de yogur en el labio de arriba del niño.', 'Que lo limpie con la punta de la lengua, sin ayudarse con las manos.', 'Sigue con las comisuras y el labio de abajo.', 'Miren en el espejo si quedó limpio.', 'Hagan un recorrido completo alrededor de la boca.'],
  'Solo el labio de abajo, que es más fácil.', 'Poner puntos pequeños en varios lugares y seguir un orden.',
  'Usa solo alimentos que el niño ya come. Nada de miel en menores de 1 año.',
  lambda c: cara_grande(c, extra='<path d="M325 195 Q356 215 387 195" fill="none" stroke="#8C3B3B" stroke-width="7" stroke-linecap="round"/><circle cx="340" cy="185" r="7" fill="#fff"/><circle cx="380" cy="190" r="6" fill="#fff"/>' + f'<path d="M395 195 q12 6 8 18" fill="#E8848C"/>'))

A('Pez globo', '3–8 años', '5 min', 'Básico',
  'Fortalecer mejillas y labios inflando las mejillas y sosteniendo el aire con la boca cerrada.',
  ['Espejo (opcional)'],
  ['Muestra cómo inflar las mejillas como un pez globo.', 'El niño infla las dos mejillas y aguanta contando hasta 5.', 'Pasa el aire de una mejilla a la otra.', 'Con el dedo, aprieta suave una mejilla: ¡que no se escape el aire!', 'Desinflen haciendo «pfff».'],
  'Inflar las mejillas solo 2 segundos.', 'Pasar el aire arriba del labio y abajo, o aguantar mientras se presiona la mejilla.',
  'Ninguna en especial.',
  lambda c: cara_grande(c, extra=f'<circle cx="300" cy="185" r="38" fill="#F0B58F"/><circle cx="412" cy="185" r="38" fill="#F0B58F"/><path d="M345 195 Q356 202 367 195" fill="none" stroke="#8C3B3B" stroke-width="7" stroke-linecap="round"/>' + texto(520, 90, '1, 2, 3…', c, 22)))

A('Pintura soplada', '4–10 años', '10 min', 'Básico',
  'Dirigir el soplo con una pajita y regular su fuerza para mover gotas de pintura sobre el papel.',
  ['Témpera aguada', 'Pajitas', 'Papel grueso', 'Cuchara'],
  ['Pon una gota de pintura aguada sobre el papel.', 'El niño apunta la pajita cerca de la gota.', 'Sopla para que la pintura «camine» por el papel.', 'Prueben soplar fuerte y suave para ver la diferencia.', 'Agreguen otros colores y formen un árbol o un monstruo.'],
  'Gotas grandes y pintura muy aguada.', 'Llevar la pintura hasta un punto marcado.',
  'Que sople, no aspire: practica antes con la pajita en el agua. Pintura no tóxica.',
  lambda c: [mesa(), hoja(210, 50, 280, 220, f'<path d="M300 230 L320 160 L300 110 M320 160 L360 120 M320 160 L370 190" stroke="{COL["azul"]}" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="420" cy="150" r="14" fill="{COL["rojo"]}"/><path d="M420 150 L460 120" stroke="{COL["rojo"]}" stroke-width="6" stroke-linecap="round"/>'), pajita(470, 200, 430, 160, COL['verde'])])

A('Bigote de pajita', '4–10 años', '5 min', 'Básico',
  'Fortalecer los labios sosteniendo una pajita entre el labio superior y la nariz, o entre los labios.',
  ['Pajitas o lápiz liviano'],
  ['Muestra cómo hacer un «bigote» con la pajita entre el labio de arriba y la nariz.', 'El niño intenta sostenerlo sin manos.', 'Cuenten cuántos segundos aguanta.', 'Ahora sostengan la pajita solo con los labios, sin dientes.', 'Hagan una competencia amistosa.'],
  'Sostener la pajita con los labios y los dientes.', 'Caminar o hacer muecas mientras se sostiene el bigote.',
  'Pajita limpia y sin bordes filosos.',
  lambda c: cara_grande(c, extra=f'<rect x="290" y="172" width="135" height="10" rx="5" fill="{COL["rojo"]}" transform="rotate(-6 356 177)"/><path d="M330 185 Q356 175 385 185" fill="#E8848C"/>' + texto(520, 90, '¡5 segundos!', c, 20)))

A('Burbujas en el vaso', '3–8 años', '5 min', 'Básico',
  'Practicar un soplo suave y continuo por la pajita, que prepara el control de la respiración y los labios.',
  ['Vaso con un poco de agua y una gota de jabón', 'Pajita'],
  ['Pon un dedo de agua con jabón en el vaso.', 'El niño cierra los labios alrededor de la pajita.', 'Sopla suave para hacer burbujas que suban despacio.', 'Que intente que las burbujas lleguen al borde sin derramar.', 'Alternen soplo suave y soplo fuerte.'],
  'Soplar sin pajita sobre una pluma.', 'Soplo largo contando hasta 10 sin parar.',
  'Enseña primero a soplar y no aspirar. Que no beba el agua con jabón.',
  lambda c: [mesa(), vaso_lado(300, 120, 100, 120, COL['celeste'], True), ''.join(burbuja(x, y, r) for x, y, r in [(330, 110, 18), (360, 95, 22), (385, 115, 15), (345, 80, 12)]), pajita(355, 220, 420, 70, COL['rosa'])])

A('Sonidos de animales con la boca', '2–6 años', '5–10 min', 'Básico',
  'Mover labios, lengua y mandíbula imitando sonidos de animales, base de la articulación y la alimentación.',
  ['Tarjetas o juguetes de animales'],
  ['Saca un animal de una bolsa.', 'Hagan juntos su sonido exagerando la boca: la vaca «muuu», el pez «po po po».', 'Sigan con el caballo (chasquear la lengua) y la serpiente «sss».', 'El niño elige el próximo animal.', 'Inventen una historia con todos los sonidos.'],
  'Sonidos con labios: «muu», «pío», «bee».', 'Sonidos con lengua: chasquidos y «rrr» de motor.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(230, 272, 'sentado_piernas_cruzadas', 1, c, expr='o'), carta(330, 80, 100, 110, '#fff', contenido=f'<ellipse cx="380" cy="140" rx="34" ry="26" fill="#fff" stroke="#2F2F3A" stroke-width="4"/><circle cx="368" cy="130" r="8" fill="#2F2F3A"/><ellipse cx="392" cy="150" rx="12" ry="8" fill="#E8848C"/>'), texto(500, 110, '¡muuu!', c, 26)])

A('Masaje de cara antes de comer', '2–6 años', '3–5 min', 'Básico',
  'Preparar la boca y la cara para comer con presión firme y suave, especialmente en niños sensibles al tacto.',
  ['Manos limpias', 'Toalla'],
  ['Pide permiso y cuenta lo que harás: «vamos a despertar la cara».', 'Con las yemas, haz círculos firmes en las mejillas.', 'Desliza los dedos desde la nariz hacia las orejas.', 'Da golpecitos suaves alrededor de los labios.', 'Deja que el niño lo haga en su propia cara.'],
  'Que el niño lo haga solo con sus manos, frente al espejo.', 'Agregar un mordedor o cepillo de dientes suave en las encías, si lo acepta.',
  'Detente si muestra rechazo. Nunca forzar el contacto en la cara.',
  lambda c: cara_grande(c, extra='<path d="M330 190 Q356 208 382 190" fill="none" stroke="#8C3B3B" stroke-width="7" stroke-linecap="round"/>' + mano_de(285, 175) + mano_de(428, 175) + f'<circle cx="285" cy="175" r="30" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="6 5"/>'))

A('La escalera del explorador', '2–8 años', '10 min', 'Intermedio',
  'Acercarse a un alimento nuevo paso a paso, sin presión: mirarlo, tocarlo, olerlo, lamerlo y, si quiere, morderlo.',
  ['Un alimento nuevo en trozo pequeño', 'Plato', 'Dibujo de una escalera de 5 escalones'],
  ['Dibujen una escalera: mirar, tocar, oler, lamer, morder.', 'Pon el alimento en el plato del niño, sin pedirle que lo coma.', 'Pregúntale hasta qué escalón quiere llegar hoy.', 'Celebra cada escalón que suba, aunque no lo pruebe.', 'Repitan otro día: muchas veces hacen falta 10 a 15 exposiciones.'],
  'Quedarse en «mirar» y «tocar» con un utensilio.', 'Describir el alimento: color, olor, textura, sonido al morder.',
  'Siempre sentado y con supervisión. Respeta su ritmo: la presión aumenta el rechazo.',
  lambda c: [suelo(), ''.join(f'<rect x="{160 + i * 80}" y="{230 - i * 38}" width="80" height="{42 + i * 38}" fill="{c}" opacity="{.35 + i * .13:.2f}"/>' + texto(200 + i * 80, 262, t, '#fff', 15) for i, t in enumerate(['mirar', 'tocar', 'oler', 'lamer', 'morder'])), figura(250, 192, 'parado', 1, c, escala=.75), fruta('brocoli', 520, 60)])

A('Arcoíris en el plato', '3–8 años', '15 min', 'Básico',
  'Ampliar la variedad de alimentos jugando a armar un plato con todos los colores.',
  ['Frutas y verduras de colores (cortadas según la edad)', 'Plato grande'],
  ['Preparen juntos trozos de alimentos de colores.', 'El niño arma un arcoíris en el plato: rojo, naranja, amarillo, verde, morado.', 'Nombren cada color y cada alimento.', 'Invítalo a probar un color, sin obligar.', 'Saquen una foto del arcoíris terminado.'],
  'Tres colores con alimentos que ya conoce.', 'Buscar dos alimentos por color y probar uno nuevo.',
  'Corta los alimentos según la edad: uvas y tomates cherry en cuartos. Siempre sentado.',
  lambda c: [mesa(), plato(350, 155, 115), ''.join(fruta(t, x, y, .9) for t, x, y in [('fresa', 290, 150), ('zanahoria', 320, 110), ('platano', 370, 100), ('pepino', 410, 140), ('uva', 395, 190), ('naranja', 330, 195)])])

A('Mercado de frutas', '3–8 años', '20 min', 'Básico',
  'Familiarizarse con alimentos nuevos eligiéndolos, lavándolos y nombrándolos antes de comer.',
  ['Frutas y verduras', 'Bol con agua', 'Canasta', 'Paño'],
  ['Vayan juntos al mercado o a la cocina y que el niño elija una fruta nueva.', 'Lávenla en el bol con agua.', 'Sécala con el paño y descríbanla: ¿es pesada?, ¿huele?', 'Que te ayude a pelarla o cortarla con supervisión.', 'Pónganla en la mesa para compartir en la merienda.'],
  'Solo lavar y nombrar frutas conocidas.', 'Hacer una lista y comprar con monedas en una feria.',
  'El adulto maneja los cuchillos. Lavarse las manos antes.',
  lambda c: [suelo(), mesa_lado(250, 272, 260, 80), bowl_arriba(330, 170, 40, COL['azul']), cesta(420, 150, 80, 42), fruta('manzana', 440, 140, .8), fruta('naranja', 475, 145, .8), figura(220, 272, 'parado', 1, c, brazos=((40, 0), (20, -10)))])

A('Brochetas de fruta', '4–10 años', '15 min', 'Básico',
  'Preparar brochetas ensartando fruta, coordinando ambas manos y animándose a probar.',
  ['Frutas blandas en cubos (banana, melón, fresa)', 'Palitos de brocheta con la punta cortada o palitos de helado'],
  ['Prepara los cubos de fruta.', 'El niño sostiene el palito con una mano.', 'Ensarta los trozos con la otra, siguiendo un patrón de colores.', 'Hagan una brocheta para cada persona de la familia.', 'Coman juntos las brochetas.'],
  'Trozos grandes y blandos, palito grueso.', 'Patrones de 3 colores o brochetas con fruta nueva en el medio.',
  'Palitos sin punta y supervisión. Trozos del tamaño adecuado para la edad.',
  lambda c: [mesa(), cap(220, 170, 480, 140, 6, MADERA), ''.join(f'<rect x="{x - 18}" y="{170 - (x - 220) * .115 - 18:.0f}" width="36" height="36" rx="7" fill="{col}"/>' for x, col in [(260, '#F2C94C'), (310, '#E05A47'), (360, '#8BC27A'), (410, '#F2C94C')]), brazo_mesa(230, 225, 190, c), brazo_mesa(470, 470, 160, c)])

A('Pequeño chef: panqueques', '4–10 años', '30 min', 'Intermedio',
  'Participar en la preparación de un alimento, mezclando y midiendo, para acercarse con curiosidad a la comida.',
  ['Ingredientes de panqueques', 'Bol, batidor, cucharas medidoras', 'Sartén (uso del adulto)'],
  ['Lean juntos la receta con dibujos.', 'El niño mide la harina y la leche con las cucharas.', 'Rompe el huevo con ayuda y mezcla con el batidor.', 'El adulto cocina los panqueques en la sartén.', 'El niño los decora con fruta y prueba lo que preparó.'],
  'Solo verter ingredientes ya medidos y mezclar.', 'Que siga la receta leyendo los pasos y mida solo.',
  'El adulto se encarga del fuego. Atención a alergias alimentarias.',
  lambda c: [mesa(), bowl_arriba(310, 150, 75, COL['amarillo']), f'<ellipse cx="310" cy="150" rx="45" ry="45" fill="#F5E6C8"/>', f'<ellipse cx="300" cy="145" rx="22" ry="30" fill="none" stroke="#9AA3AE" stroke-width="4" transform="rotate(35 300 145)"/>', cap(320, 125, 380, 70, 7, '#9AA3AE'), plato(450, 200, 55), f'<ellipse cx="450" cy="200" rx="38" ry="34" fill="#E8C9A0"/>', fruta('fresa', 450, 195, .6), brazo_mesa(400, 382, 70, c)])

A('Plato puente', '2–8 años', 'Durante las comidas', 'Básico',
  'Introducir un alimento nuevo al lado de uno conocido y querido, para que la novedad sea pequeña y segura.',
  ['Plato dividido o plato normal', 'Un alimento favorito y uno nuevo parecido (de papas fritas a papas al horno)'],
  ['Elige un alimento nuevo que se parezca a uno que ya acepta (en color, forma o sabor).', 'Sirve una porción grande del conocido y una muy pequeña del nuevo.', 'No comentes ni insistas: solo debe estar en el plato.', 'Come tú el alimento nuevo con gusto delante de él.', 'Repite muchas veces y ve cambiando poco a poco.'],
  'Poner el alimento nuevo en un plato aparte, cerca.', 'Mezclar un poco del nuevo con el conocido.',
  'Si el niño come muy pocos alimentos, pierde peso o tiene arcadas frecuentes, consulta con el pediatra.',
  lambda c: [mesa(), plato(350, 155, 115), f'<line x1="350" y1="45" x2="350" y2="265" stroke="#EEEEEE" stroke-width="6"/>', ''.join(f'<rect x="{270 + (i % 3) * 22}" y="{110 + (i // 3) * 26}" width="14" height="46" rx="5" fill="#F2C94C" transform="rotate({(i * 17) % 30 - 15} {277 + (i % 3) * 22} {133 + (i // 3) * 26})"/>' for i in range(6)), f'<rect x="390" y="140" width="26" height="26" rx="6" fill="#E8C9A0"/>', texto(290, 260, 'conocido', '#9AA3AE', 15), texto(410, 260, 'nuevo', c, 15)])

A('Postura para comer', '2–8 años', '5 min', 'Básico',
  'Ajustar la silla y apoyos para que el niño se siente estable, con pies apoyados, y pueda concentrarse en comer.',
  ['Silla', 'Caja, escalón o libros para apoyar los pies', 'Cojín (si hace falta)'],
  ['Observa al niño sentado a la mesa: ¿le cuelgan los pies?, ¿la mesa le llega al pecho?', 'Pon una caja o escalón bajo los pies para que queden apoyados.', 'Si la mesa queda alta, usa un cojín firme en la silla.', 'Busca la regla 90-90-90: cadera, rodillas y tobillos en ángulo recto.', 'Revisa la postura cada vez que crezca.'],
  'Usar silla alta con apoyapiés.', 'Que el niño ajuste solo su silla y su apoyo.',
  'El apoyo de los pies debe ser firme y no deslizarse.',
  lambda c: [suelo(), mesa_lado(370, 272, 200, 110), silla(290, 272), f'<rect x="265" y="232" width="110" height="40" rx="4" fill="{CAJA}" stroke="{CAJA_B}" stroke-width="3"/>', figura(290, 232, 'sentado_silla', 1, c, escala=.85), plato(440, 158, 26), texto(150, 120, '90°', c, 24)])

A('Mesa en familia sin pantallas', '2–12 años', 'Durante las comidas', 'Básico',
  'Hacer de la comida un momento compartido y tranquilo, donde el niño aprende viendo comer a los demás.',
  ['Mesa familiar', 'Canasta para dejar los celulares'],
  ['Elijan al menos una comida al día para comer todos juntos.', 'Antes de sentarse, dejen los celulares en la canasta y apaguen la televisión.', 'Sirvan los mismos alimentos para todos, en porciones según la edad.', 'Conversen de temas que no sean la comida.', 'Que el niño ayude a poner y levantar la mesa.'],
  'Empezar con 10 minutos juntos en la merienda.', 'Que el niño proponga un tema de conversación o un juego de palabras.',
  'Ninguna en especial.',
  lambda c: [suelo(), mesa_lado(220, 272, 260, 100), figura(190, 272, 'sentado_silla', 1, ADULTO, tipo='adulto', escala=.85), figura(520, 272, 'sentado_silla', -1, c, escala=.9), plato(300, 168, 26), plato(410, 168, 22), cesta(560, 120, 60, 36), f'<rect x="575" y="104" width="16" height="26" rx="3" fill="#2F2F3A"/>'])

A('De puré a trocitos', '8–24 meses', 'Durante las comidas', 'Básico',
  'Avanzar de forma gradual en las texturas para que el bebé aprenda a masticar y mover la comida en la boca.',
  ['Alimentos cocidos', 'Tenedor para pisar'],
  ['Si ya come purés lisos, empieza a pisar los alimentos con tenedor en lugar de licuarlos.', 'Cuando lo acepte, deja grumos blandos más grandes.', 'Ofrece trozos blandos que se aplasten entre tus dedos (zanahoria cocida, banana).', 'Come delante de él masticando de forma exagerada.', 'Avanza un paso cada pocas semanas, según cómo responda.'],
  'Mezclar una cucharadita de pisado con el puré habitual.', 'Trozos más firmes, siempre blandos al presionar.',
  'Ofrece texturas acordes a su edad y siempre sentado y vigilado. Consulta con el pediatra si hay arcadas o atragantamientos frecuentes.',
  lambda c: [mesa(140, 22, 420), ''.join(bowl_arriba(210 + i * 140, 150, 55, c) + (f'<circle cx="{210 + i * 140}" cy="150" r="40" fill="#F2C994"/>' if i == 0 else ''.join(f'<rect x="{195 + i * 140 + (k % 3) * 14 - 10}" y="{135 + (k // 3) * 14 - 6}" width="{8 + i * 3}" height="{8 + i * 3}" rx="3" fill="#E8A86A"/>' for k in range(6))) for i in range(3)), flecha(260, 240, 300, 240, -15), flecha(400, 240, 440, 240, -15)])

A('Masticar con las muelas', '2–6 años', '10 min', 'Intermedio',
  'Aprender a llevar el alimento a los costados de la boca y masticar con las muelas, no solo con los dientes de adelante.',
  ['Bastones de alimento que se deshace fácilmente (palitos de pan blando, galleta que se derrite)', 'Espejo'],
  ['Muestra cómo pones el bastón al costado de la boca, sobre las muelas.', 'El niño hace lo mismo y muerde con las muelas.', 'Mastiquen juntos contando: «uno, dos, tres».', 'Cambien al otro lado.', 'Miren en el espejo cómo se mueve la mandíbula.'],
  'Alimentos que se deshacen muy rápido.', 'Alimentos un poco más firmes, siempre adecuados a su edad.',
  'Nada de alimentos duros, redondos o que se rompan en trozos duros. Siempre sentado y supervisado.',
  lambda c: cara_grande(c, extra=f'<path d="M325 195 Q356 215 387 195" fill="#8C3B3B"/><rect x="380" y="190" width="90" height="16" rx="8" fill="#E8C9A0" transform="rotate(-10 425 198)"/>' + flecha(470, 250, 420, 215, 20)))

A('Adivina el sabor', '5–10 años', '10 min', 'Intermedio',
  'Explorar sabores con los ojos cerrados, aumentando la curiosidad y el vocabulario sobre la comida.',
  ['3–5 alimentos que el niño conoce, en trocitos', 'Pañuelo para tapar los ojos (opcional)', 'Cucharitas'],
  ['Prepara trocitos en cucharitas.', 'El niño cierra los ojos o se tapa con el pañuelo.', 'Prueba un trocito y adivina qué es.', 'Describe el sabor: dulce, salado, ácido, amargo.', 'Cambien de rol: tú adivinas lo que él te da.'],
  'Oler en lugar de probar, o adivinar mirando.', 'Incluir un alimento nuevo entre los conocidos o mezclar dos sabores.',
  'Solo alimentos que ya come, sin alérgenos. Sentado y con supervisión.',
  lambda c: [suelo(), figura(270, 272, 'sentado_silla', 1, c, brazos=((40, 0), (-20, -60)), expr='o'), silla(270, 272), f'<rect x="275" y="140" width="56" height="12" rx="5" fill="{COL["rosa"]}"/>', mesa_lado(360, 272, 200, 70), ''.join(cuchara(390 + i * 50, 196, 0) for i in range(3)), fruta('fresa', 392, 190, .5), texto(470, 110, '¿dulce o ácido?', c, 20)])

A('Huerto de aromas', '4–10 años', '15 min', 'Básico',
  'Acercarse a nuevos sabores a través del olfato, cultivando y oliendo hierbas aromáticas.',
  ['Macetas con hierbas (albahaca, menta, perejil, orégano)', 'Regadera pequeña'],
  ['Planten o compren juntos 2 o 3 hierbas.', 'El niño las riega y cuida cada día.', 'Froten una hoja entre los dedos y huelan.', 'Comparen los olores: ¿cuál es más fuerte?, ¿a qué se parece?', 'Usen las hojas en una comida y que el niño las agregue.'],
  'Solo oler hierbas ya cortadas.', 'Adivinar la hierba solo por el olor, con los ojos cerrados.',
  'Lavarse las manos después de tocar la tierra.',
  lambda c: [suelo(), ''.join(f'<path d="M{200 + i * 120} 220 L{260 + i * 120} 220 L{252 + i * 120} 272 L{208 + i * 120} 272 Z" fill="{COL["naranja"]}"/>' + ''.join(f'<ellipse cx="{230 + i * 120 + dx}" cy="{200 + dy}" rx="14" ry="9" fill="#4E9F3D" transform="rotate({dx * 2} {230 + i * 120 + dx} {200 + dy})"/>' for dx, dy in [(-12, 0), (12, 0), (0, -16), (-8, -30), (8, -30)]) for i in range(3)), figura(560, 272, 'cuclillas', -1, c)])

A('Tabla de «probé algo nuevo»', '3–8 años', '5 min por día', 'Básico',
  'Motivar la exploración de alimentos nuevos registrando cada intento, sin premiar con comida.',
  ['Hoja con una tabla', 'Pegatinas'],
  ['Hagan una tabla con los días de la semana.', 'Cada vez que el niño se acerque a un alimento nuevo (lo toque, lo huela o lo pruebe), pega una pegatina.', 'Anoten qué alimento fue.', 'Al final de la semana, cuenten las pegatinas.', 'Celebren con una actividad especial, no con golosinas.'],
  'Pegatina por tener el alimento nuevo en el plato.', 'Pegatina solo por probar y describir el sabor.',
  'No usar la comida como premio ni como castigo.',
  lambda c: [suelo(), f'<rect x="190" y="40" width="320" height="210" rx="10" fill="#fff" stroke="#C9CDD4" stroke-width="4"/>', texto(350, 78, 'PROBÉ ALGO NUEVO', c, 20, 800), ''.join(f'<rect x="{210 + i * 42}" y="110" width="36" height="36" rx="6" fill="none" stroke="#C9CDD4" stroke-width="3"/>' + (forma('estrella', 228 + i * 42, 128, 26, COL['amarillo']) if i in (0, 1, 3) else '') for i in range(7)), fruta('brocoli', 260, 200, .8), fruta('pepino', 350, 205, .8), fruta('uva', 430, 200, .8)])

A('Servirse solo', '3–8 años', 'Durante las comidas', 'Básico',
  'Dar al niño control sobre su plato sirviéndose con pinzas y cucharón, lo que reduce el rechazo y aumenta la autonomía.',
  ['Fuente de comida', 'Pinzas de cocina pequeñas', 'Cucharón'],
  ['Pon la comida en fuentes en el centro de la mesa.', 'Enséñale a tomar las pinzas y servir un trozo.', 'Con el cucharón, que sirva una porción pequeña.', 'Respeta la cantidad que elige: puede repetir después.', 'Anímalo a servirse un trocito de algo nuevo.'],
  'Servirse solo un alimento con cuchara grande.', 'Servir también a otra persona de la familia.',
  'Alimentos tibios, nunca calientes.',
  lambda c: [mesa(), bowl_arriba(280, 120, 65, COL['naranja']), ''.join(f'<rect x="{255 + (k % 3) * 18}" y="{100 + (k // 3) * 18}" width="12" height="40" rx="5" fill="#8BC27A" transform="rotate(20 {261 + (k % 3) * 18} {120 + (k // 3) * 18})"/>' for k in range(4)), plato(420, 200, 60), cap(330, 160, 410, 190, 8, '#9AA3AE'), cap(335, 170, 410, 195, 8, '#B8BEC6'), brazo_mesa(470, 425, 210, c)])

A('Atrapa el cereal con los labios', '2–6 años', '5 min', 'Básico',
  'Fortalecer el cierre de los labios retirando alimento de una cuchara sin usar los dientes.',
  ['Cuchara', 'Cereal blando o yogur'],
  ['Pon un poquito de yogur o un cereal en la cuchara.', 'Acerca la cuchara a la boca del niño, recta y por el centro.', 'Pide que cierre los labios sobre la cuchara: «como un pajarito».', 'Retira la cuchara despacio, sin raspar en los dientes.', 'Repitan 5 veces.'],
  'Comida espesa que se quede fácilmente en la boca.', 'Cucharas más pequeñas o sostener la cuchara él mismo frente al espejo.',
  'Solo alimentos que ya come y adecuados a su edad.',
  lambda c: cara_grande(c, extra='<path d="M338 196 Q356 186 374 196" fill="#E8848C"/>' + cuchara(395, 200, 0) + f'<circle cx="395" cy="200" r="6" fill="#F2C94C"/>' + flecha(480, 240, 420, 210, 10)))

A('Caras divertidas en la tostada', '3–8 años', '15 min', 'Básico',
  'Armar caras con alimentos sobre una tostada, jugando con la comida de forma creativa y probando nuevos sabores.',
  ['Pan tostado o galletas de arroz', 'Queso crema o palta para untar', 'Frutas y verduras en rodajas o tiras'],
  ['Unten la tostada con queso crema o palta.', 'Ofrece en platitos ingredientes para hacer ojos, nariz y boca.', 'El niño arma su cara.', 'Pónganle nombre al personaje.', 'Invítalo a comer primero los ojos o la boca.'],
  'Usar dos ingredientes conocidos.', 'Armar escenas completas o caras con emociones distintas.',
  'Cortar los alimentos según la edad. Atención a alergias.',
  lambda c: [mesa(), f'<rect x="250" y="70" width="200" height="180" rx="40" fill="#E8C9A0" stroke="#C9A06A" stroke-width="6"/>', '<circle cx="310" cy="130" r="18" fill="#fff"/><circle cx="310" cy="130" r="8" fill="#7B5EA7"/><circle cx="390" cy="130" r="18" fill="#fff"/><circle cx="390" cy="130" r="8" fill="#7B5EA7"/>', fruta('fresa', 350, 165, .6), f'<path d="M300 200 Q350 235 400 200" stroke="{COL["rojo"]}" stroke-width="12" fill="none" stroke-linecap="round"/>', brazo_mesa(480, 440, 220, c)])

A('Masticar con la boca cerrada', '4–8 años', '5–10 min', 'Intermedio',
  'Tomar conciencia de cerrar los labios al masticar, mejorando el control de la comida y los modales en la mesa.',
  ['Espejo', 'Trozos de fruta blanda'],
  ['Frente al espejo, muestra cómo masticas con la boca abierta y con la boca cerrada.', 'Pregunta cuál se ve y se escucha mejor.', 'El niño mastica un trozo de fruta con los labios cerrados.', 'Que se mire en el espejo y escuche si hace ruido.', 'Usen una señal secreta en la mesa para recordarlo.'],
  'Practicar con un alimento blando y pequeño.', 'Hablar solo después de tragar, en una comida completa.',
  'Sentado y supervisado. Trozos adecuados a su edad.',
  lambda c: [suelo(), espejo(400, 70, 120, 200), figura(300, 272, 'sentado_piernas_cruzadas', 1, c, expr='calma'), figura(470, 220, 'sentado_piernas_cruzadas', -1, c, escala=.45, expr='calma'), texto(200, 90, 'boca cerrada', c, 18)])
