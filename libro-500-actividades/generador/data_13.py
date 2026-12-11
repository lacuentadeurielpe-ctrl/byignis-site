from ilus import *
ADULTO = '#9AA3AE'
AREA = dict(clave='bimanual', nombre='Coordinación bimanual y fuerza de manos', color='#A8693C', edades='3–12 años',
            desc='Actividades para que las dos manos trabajen en equipo (una sostiene y la otra hace) y para ganar fuerza en manos, muñecas, brazos y hombros: la base para escribir, recortar, vestirse y usar herramientas.')
ACT = []
def A(t, edad, dur, nivel, obj, mat, pasos, facil, dificil, prec, il):
    ACT.append(dict(t=t, edad=edad, dur=dur, nivel=nivel, obj=obj, mat=mat, pasos=pasos, facil=facil, dificil=dificil, prec=prec, il=il))

def mano2(x, y, c, desde_x):
    return brazo_mesa(desde_x, x, y, c)

A('Enrollar el hilo', '4–10 años', '10 min', 'Básico',
  'Coordinar ambas manos: una sostiene y gira el palito mientras la otra guía la lana.',
  ['Palito de helado o rollo de cartón', 'Lana de 1–2 metros', 'Cinta adhesiva'],
  ['Pega la punta de la lana al palito con cinta.', 'El niño sostiene el palito con una mano.', 'Con la otra mano guía la lana mientras gira el palito.', 'Sigue hasta enrollar toda la lana.', 'Desenrollen y empiecen otra vez con la otra mano.'],
  'Lana gruesa y corta, y un rollo de cartón grueso.', 'Enrollar formando dibujos o carreras de enrollado entre dos.',
  'No enrollar la lana alrededor de dedos, cuello o muñecas.',
  lambda c: [mesa(), f'<rect x="300" y="110" width="110" height="34" rx="10" fill="{MADERA}"/>', ''.join(f'<line x1="{318 + i * 9}" y1="108" x2="{318 + i * 9}" y2="146" stroke="{COL["rosa"]}" stroke-width="6"/>' for i in range(8)), cuerda([(395, 140), (440, 200), (470, 220), (520, 210)], COL['rosa'], 5), mano2(290, 130, c, 240), mano2(455, 190, c, 480)])

A('Clavar en la plastilina', '4–8 años', '10 min', 'Básico',
  'Fortalecer la mano y coordinar ambas manos sosteniendo un objeto mientras se golpea con otra.',
  ['Bloque grueso de plastilina o caja de huevos de cartón', 'Tees de golf o palitos gruesos', 'Martillo de juguete'],
  ['Pon el bloque de plastilina firme sobre la mesa.', 'El niño clava un tee con los dedos un poco, para que se sostenga.', 'Con el martillo de juguete, lo golpea hasta hundirlo.', 'Clava varios en fila o formando una figura.', 'Al final, sácalos tirando con pinza de dedos.'],
  'Hundir los tees solo empujando con el pulgar.', 'Clavar sobre una caja de cartón o en un patrón dibujado.',
  'Martillo de juguete o de goma. Supervisa los dedos.',
  lambda c: [mesa(), f'<rect x="250" y="150" width="200" height="90" rx="12" fill="{COL["verde"]}"/>', ''.join(f'<rect x="{280 + i * 40}" y="{120 - (i == 1) * 20}" width="10" height="{40 + (i == 1) * 20}" rx="4" fill="{COL["amarillo"]}"/><circle cx="{285 + i * 40}" cy="{120 - (i == 1) * 20}" r="10" fill="{COL["amarillo"]}"/>' for i in range(4)), f'<g transform="translate(0 30) rotate(-30 360 70)"><rect x="350" y="40" width="80" height="34" rx="10" fill="{COL["rojo"]}"/><rect x="420" y="50" width="70" height="14" rx="6" fill="{MADERA}"/></g>', mano2(490, 90, c, 520)])

A('Cortar cartulina gruesa', '6–10 años', '10 min', 'Intermedio',
  'Aumentar la fuerza de la mano al recortar un material resistente, coordinando con la mano que sostiene.',
  ['Cartulina gruesa o cajas de cereal', 'Tijeras de buena calidad', 'Marcador'],
  ['Dibuja líneas rectas gruesas sobre la cartulina.', 'El niño sostiene la cartulina con la mano no dominante, con el pulgar arriba.', 'Corta siguiendo la línea, abriendo y cerrando la tijera completa.', 'La mano que sostiene va girando el papel cuando hace falta.', 'Usen los trozos para hacer un collage.'],
  'Cartulina fina y tiras angostas de un solo corte.', 'Recortar curvas y formas en cartón de cajas.',
  'Tijeras de punta redonda y supervisión.',
  lambda c: [mesa(), f'<rect x="220" y="80" width="230" height="150" rx="4" fill="{COL["amarillo"]}" transform="rotate(-6 335 155)"/>', f'<line x1="240" y1="160" x2="440" y2="140" stroke="#2F2F3A" stroke-width="4" stroke-dasharray="10 7"/>', tijera(380, 148, -6), mano2(250, 190, c, 220), mano2(330, 175, c, 420)])

A('Nudos con cuerda gruesa', '6–12 años', '10–15 min', 'Intermedio',
  'Aprender nudos básicos para coordinar manos y dedos en secuencias de movimientos.',
  ['Cuerda gruesa o cordón de 1 metro', 'Palo o pata de silla'],
  ['Muestra un nudo simple despacio, paso a paso.', 'El niño hace el mismo nudo con su cuerda.', 'Practiquen atar la cuerda alrededor de un palo.', 'Aprendan el nudo de lazo con dos «orejas».', 'Hagan una cuerda con varios nudos y cuenten cuántos.'],
  'Cuerda de dos colores para distinguir cada extremo.', 'Nudos marineros sencillos o atar sin mirar.',
  'No hacer nudos alrededor del cuello ni del cuerpo.',
  lambda c: [mesa(), cuerda([(220, 200), (290, 160), (330, 120), (370, 140), (340, 175), (310, 150), (360, 110), (420, 170), (480, 200)], COL['rojo'], 9), mano2(230, 210, c, 220), mano2(465, 205, c, 490)])

A('Telar de cartón', '7–12 años', '20–30 min', 'Avanzado',
  'Tejer pasando lana por encima y por debajo, con coordinación bimanual, ritmo y planificación.',
  ['Cartón rectangular con cortes en los bordes', 'Lana de colores', 'Aguja de lana de plástico o palito de helado'],
  ['Pasa lana vertical de corte a corte en el cartón: es la urdimbre.', 'Ata la lana de color a la aguja.', 'El niño pasa la aguja por encima de un hilo y por debajo del siguiente.', 'En la fila siguiente, alterna: por debajo y por encima.', 'Aprieta las filas con los dedos y cambia de color cuando quiera.'],
  'Pocos hilos de urdimbre y una tira de papel en vez de lana.', 'Hacer rayas de colores o un posavasos completo.',
  'Aguja de plástico de punta roma.',
  lambda c: [mesa(), f'<rect x="250" y="50" width="200" height="220" rx="6" fill="{CAJA}" stroke="{CAJA_B}" stroke-width="4"/>', ''.join(f'<line x1="{270 + i * 20}" y1="55" x2="{270 + i * 20}" y2="265" stroke="#9AA3AE" stroke-width="3"/>' for i in range(9)), ''.join(f'<rect x="262" y="{180 + j * 14}" width="176" height="10" rx="5" fill="{(COL["rojo"], COL["amarillo"], COL["azul"], COL["rojo"])[j]}"/>' for j in range(4)), mano2(450, 170, c, 480)])

A('Coser un botón grande', '8–12 años', '15–20 min', 'Avanzado',
  'Coordinar ambas manos con precisión para coser un botón en una tela firme.',
  ['Fieltro o tela firme', 'Botón grande de 2 o 4 agujeros', 'Aguja de lana de punta roma y lana'],
  ['Enhebra la aguja y haz un nudo al final de la lana.', 'Pon el botón sobre la tela.', 'Desde abajo, pasa la aguja por un agujero del botón.', 'Vuelve a bajar por el otro agujero; repite 4 o 5 veces.', 'Termina con un nudo por detrás, con ayuda.'],
  'Cartón con agujeros grandes en lugar de tela.', 'Coser varios botones formando una cara o una flor.',
  'Aguja de punta roma y supervisión.',
  lambda c: [mesa(), f'<rect x="230" y="70" width="240" height="190" rx="10" fill="{COL["celeste"]}"/>', f'<circle cx="350" cy="160" r="40" fill="{COL["rojo"]}"/><circle cx="337" cy="148" r="6" fill="#fff"/><circle cx="363" cy="148" r="6" fill="#fff"/><circle cx="337" cy="172" r="6" fill="#fff"/><circle cx="363" cy="172" r="6" fill="#fff"/>', f'<path d="M363 148 Q420 90 440 60" stroke="{COL["amarillo"]}" stroke-width="4" fill="none"/>', mano2(445, 70, c, 500), mano2(250, 230, c, 230)])

A('Batir espuma', '4–10 años', '10 min', 'Básico',
  'Fortalecer muñeca y antebrazo usando un batidor, mientras la otra mano sostiene el recipiente.',
  ['Bowl', 'Agua con un chorrito de jabón líquido', 'Batidor de mano'],
  ['Pon agua y un poco de jabón en el bowl.', 'El niño sostiene el bowl con una mano.', 'Con la otra mano, bate rápido en círculos.', 'Miren cómo crece la espuma.', 'Cambien de mano.'],
  'Usar un tenedor en vez del batidor y un recipiente antideslizante.', 'Batir crema o claras para una receta real con un adulto.',
  'Que no lleve el jabón a la boca ni a los ojos.',
  lambda c: [mesa(), bowl_arriba(340, 160, 90, COL['azul']), ''.join(burbuja(x, y, r) for x, y, r in [(310, 140, 20), (350, 130, 26), (380, 165, 18), (330, 180, 16), (370, 195, 14)]), cap(400, 120, 460, 60, 8, '#9AA3AE'), f'<ellipse cx="385" cy="135" rx="22" ry="34" fill="none" stroke="#9AA3AE" stroke-width="4" transform="rotate(40 385 135)"/>', mano2(460, 65, c, 500), mano2(260, 200, c, 230)])

A('Pintar con rodillo', '3–8 años', '15 min', 'Básico',
  'Usar ambos brazos con movimientos amplios y fuerza, y controlar la presión sobre la superficie.',
  ['Rodillo pequeño de pintura o de cocina', 'Témpera en una bandeja', 'Papel grande en el piso o en la pared'],
  ['Pega el papel grande en la pared o en el piso.', 'El niño toma el rodillo con las dos manos.', 'Lo pasa por la bandeja de pintura.', 'Pinta franjas largas de arriba abajo y de lado a lado.', 'Cambien de color y hagan cuadros.'],
  'Pintar con una esponja grande con la mano entera.', 'Pintar siguiendo líneas marcadas con cinta.',
  'Témpera lavable y ropa que se pueda manchar.',
  lambda c: [suelo(), f'<rect x="350" y="30" width="250" height="230" rx="4" fill="#fff" stroke="#DDDDDD" stroke-width="3"/><rect x="380" y="50" width="60" height="190" fill="{COL["azul"]}" opacity=".7"/><rect x="460" y="50" width="60" height="120" fill="{COL["amarillo"]}" opacity=".8"/>', f'<rect x="450" y="160" width="80" height="26" rx="12" fill="{COL["amarillo"]}"/>', cap(490, 186, 440, 230, 7, '#9AA3AE'), figura(320, 272, 'parado', 1, c, brazos=((-20, -30), (-10, -25)))])

A('Remolcar el barco', '4–10 años', '10 min', 'Intermedio',
  'Fortalecer brazos, hombros y agarre tirando de una cuerda mano sobre mano.',
  ['Cuerda gruesa de 3 metros', 'Manta o caja con un peluche dentro'],
  ['Ata la cuerda a la caja o a la manta con el peluche.', 'Aléjala unos metros.', 'El niño, sentado, tira de la cuerda alternando las manos: una delante de la otra.', 'Sigue hasta traer el barco hasta él.', 'Aumenten la carga o la distancia.'],
  'Caja liviana y distancia corta.', 'Que el niño esté sentado en la manta y el adulto sostenga la cuerda: él se remolca a sí mismo.',
  'Piso liso sin obstáculos. Cuerda sin nudos corredizos.',
  lambda c: [suelo(), figura(220, 272, 'sentado_suelo', 1, c, brazos=((-5, 0), (5, 5))), cuerda([(265, 220), (420, 240), (470, 245)], COL['mostaza'], 6), caja_carton(470, 225, 110, 47), f'<circle cx="525" cy="210" r="18" fill="#D9A066"/>', flecha(420, 190, 320, 190, -20)])

A('Pintar boca abajo', '3–8 años', '10–15 min', 'Básico',
  'Fortalecer hombros, cuello y espalda apoyándose en los antebrazos mientras dibuja.',
  ['Papel grande en el piso', 'Crayones o marcadores', 'Cojín para el pecho (opcional)'],
  ['Pega el papel en el piso.', 'El niño se acuesta boca abajo, apoyado en los antebrazos.', 'Dibuja libremente en esa posición.', 'Pide trazos grandes: caminos, círculos, soles.', 'Que descanse cuando lo necesite y vuelva a la postura.'],
  'Un cojín bajo el pecho y sesiones cortas de 3–5 minutos.', 'Apoyarse en un solo antebrazo y dibujar con la otra mano levantada.',
  'Si se queja de dolor de cuello o espalda, cambia de postura.',
  lambda c: [suelo(), f'<rect x="380" y="252" width="200" height="14" rx="3" fill="#fff" stroke="#DDDDDD" stroke-width="2"/>', figura(260, 272, 'boca_abajo', -1, c, brazos=((-30, 10), (-25, 15))), onda(400, 240, 560, 8, 40, COL['rojo'], 5)])

A('Emparejar tapas a rosca', '3–6 años', '10 min', 'Básico',
  'Practicar el giro de muñeca y la coordinación de ambas manos enroscando tapas.',
  ['Botellas y frascos de plástico limpios con sus tapas'],
  ['Quita las tapas y mézclalas.', 'El niño busca la tapa que corresponde a cada botella.', 'Sostiene la botella con una mano.', 'Enrosca la tapa con la otra, girando.', 'Luego desenroscan todas para repetir.'],
  'Pocas botellas con tapas de distinto tamaño y color.', 'Tapas de rosca fina o enroscar con los ojos cerrados.',
  'Tapas grandes, que no quepan en la boca.',
  lambda c: [mesa(), botella(260, 240, 120, COL['celeste'], COL['rojo']), botella(350, 240, 100, COL['celeste'], COL['verde']), f'<rect x="430" y="150" width="34" height="22" rx="4" fill="{COL["amarillo"]}"/><rect x="470" y="185" width="30" height="20" rx="4" fill="{COL["azul"]}"/>', botella(440, 270, 80, COL['celeste'], '#C9CDD4')])

A('Cadena de clips', '5–10 años', '10 min', 'Básico',
  'Unir clips con las dos manos, trabajando la pinza fina y la fuerza de los dedos.',
  ['Clips de colores grandes'],
  ['Muestra cómo abrir un clip un poco y enganchar otro.', 'El niño une clips formando una cadena.', 'Haz un patrón de colores: rojo, azul, rojo, azul.', 'Midan la cadena: ¿cuántos clips mide la mesa?', 'Desarmen la cadena separando los clips.'],
  'Clips grandes de plástico.', 'Seguir patrones de 3 colores o competir quién hace la cadena más larga en 1 minuto.',
  'No apto para niños que se llevan objetos a la boca.',
  lambda c: [mesa(), ''.join(f'<rect x="{200 + i * 38}" y="{150 + (i % 2) * 10}" width="46" height="20" rx="10" fill="none" stroke="{(COL["rojo"], COL["azul"])[i % 2]}" stroke-width="6"/>' for i in range(7)), mano2(205, 175, c, 200), mano2(470, 170, c, 500)])

A('Desenvolver paquetes', '3–8 años', '10 min', 'Básico',
  'Coordinar ambas manos y fortalecer los dedos quitando papel, cinta y lazos de un paquete.',
  ['Juguete pequeño', 'Papel de regalo o periódico', 'Cinta adhesiva y lazos'],
  ['Envuelve un juguete con varias capas de papel y algo de cinta.', 'Entrégale el paquete al niño.', 'Que lo desenvuelva sosteniendo con una mano y tirando con la otra.', 'Busquen juntos la punta de la cinta para despegarla.', 'Celebren la sorpresa y envuélvanlo para otra persona.'],
  'Una sola capa de papel fino sin cinta.', 'Muchas capas, cinta en varios lados y un lazo con nudo.',
  'Juguete adecuado a la edad. Retira el papel al terminar.',
  lambda c: [mesa(), f'<rect x="270" y="110" width="160" height="120" rx="8" fill="{COL["rosa"]}"/><rect x="340" y="110" width="20" height="120" fill="{COL["amarillo"]}"/><rect x="270" y="160" width="160" height="20" fill="{COL["amarillo"]}"/>', f'<path d="M430 150 Q480 120 470 200 L430 200 Z" fill="{COL["rosa"]}" opacity=".7"/>', mano2(255, 190, c, 230), mano2(455, 160, c, 490)])

A('Sacar punta al lápiz', '6–10 años', '5 min', 'Intermedio',
  'Coordinar una mano que sostiene el sacapuntas con otra que gira el lápiz, dosificando la fuerza.',
  ['Sacapuntas manual con depósito', 'Lápices de colores'],
  ['El niño sostiene el sacapuntas firme con una mano.', 'Mete el lápiz con la otra mano.', 'Gira el lápiz, no el sacapuntas.', 'Revisa la punta cada pocas vueltas.', 'Saca punta a todos los lápices del estuche.'],
  'Sacapuntas de escritorio grande o lápices gruesos.', 'Sacar punta sin romper la mina, con lápices de colores blandos.',
  'Supervisa para que no meta los dedos en la cuchilla.',
  lambda c: [mesa(), lapiz(300, 160, 0, 120, COL['verde']), f'<rect x="250" y="140" width="50" height="40" rx="8" fill="{COL["azul"]}"/>', flecha(380, 110, 380, 210, 50), mano2(260, 190, c, 230), mano2(410, 170, c, 450)])

A('Origami: vaso de papel', '6–12 años', '15 min', 'Avanzado',
  'Seguir una secuencia de pliegues con precisión, coordinando ambas manos y la planificación.',
  ['Hoja cuadrada de papel (15–20 cm)'],
  ['Dobla el cuadrado en diagonal para formar un triángulo.', 'Lleva una punta lateral al borde opuesto.', 'Repite con la otra punta.', 'Dobla las solapas de arriba hacia afuera, una por cada lado.', 'Abre el vaso y ¡a jugar!'],
  'Hacer solo los dos primeros pliegues con marcas dibujadas.', 'Origami de varios pasos: barco, rana saltarina.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<path d="M230 90 L330 90 L230 190 Z" fill="{COL["azul"]}"/>', flecha(345, 140, 395, 140, -20), f'<path d="M410 80 L510 80 L490 220 L430 220 Z" fill="{COL["azul"]}"/><path d="M410 80 L460 120 L510 80" fill="{COL["celeste"]}"/>', mano2(240, 200, c, 230), mano2(500, 220, c, 520)])

A('Pulsera de nudos', '8–12 años', '20 min', 'Avanzado',
  'Hacer nudos repetidos con dos hilos, con coordinación fina, ritmo y paciencia.',
  ['Dos hilos de colores de 60 cm', 'Cinta adhesiva'],
  ['Ata los hilos juntos y pega el nudo a la mesa con cinta.', 'Toma el hilo de la izquierda y haz un nudo sobre el de la derecha.', 'Repite el nudo dos veces y cambia de hilo.', 'Sigue hasta que la pulsera mida lo que rodea la muñeca.', 'Termina con un nudo fuerte.'],
  'Trenza de tres hilos gruesos sin nudos.', 'Pulseras con 4 hilos y patrón de colores.',
  'No atarla apretada en la muñeca.',
  lambda c: [mesa(), f'<rect x="320" y="50" width="60" height="20" fill="#F2E6C8" opacity=".9"/>', ''.join(f'<ellipse cx="350" cy="{90 + i * 18}" rx="10" ry="9" fill="{(COL["rojo"], COL["azul"])[i % 2]}"/>' for i in range(6)), cuerda([(350, 200), (320, 250), (300, 280)], COL['rojo'], 5), cuerda([(350, 200), (390, 250), (420, 280)], COL['azul'], 5), mano2(300, 260, c, 270), mano2(420, 260, c, 450)])

A('Trenzar lanas', '7–12 años', '15 min', 'Intermedio',
  'Alternar el cruce de tres tiras con ambas manos, siguiendo un patrón y manteniendo la tensión.',
  ['Tres tiras de lana o tela de colores', 'Cinta adhesiva'],
  ['Une las tres tiras con un nudo y pégalas a la mesa.', 'Pasa la tira de la derecha por encima de la del medio.', 'Pasa la tira de la izquierda por encima de la nueva del medio.', 'Repite el patrón: derecha al medio, izquierda al medio.', 'Al final, ata la punta.'],
  'Tiras de tela gruesas y de colores bien distintos.', 'Trenza larga para un llavero o trenzar el pelo de una muñeca.',
  'Ninguna en especial.',
  lambda c: [mesa(), ''.join(f'<path d="M{330 + (i % 2) * 40} {70 + i * 26} q20 13 0 26" stroke="{(COL["rojo"], COL["amarillo"], COL["verde"])[i % 3]}" stroke-width="14" fill="none" stroke-linecap="round"/>' for i in range(6)), cuerda([(340, 225), (300, 270)], COL['rojo'], 12), cuerda([(350, 225), (350, 275)], COL['amarillo'], 12), cuerda([(360, 225), (400, 270)], COL['verde'], 12), mano2(300, 265, c, 270), mano2(400, 265, c, 430)])

A('Doblar servilletas', '5–9 años', '10 min', 'Básico',
  'Doblar con precisión haciendo coincidir bordes, coordinando ambas manos y la presión de los dedos.',
  ['Servilletas de tela o papel', 'Mesa'],
  ['Muestra cómo juntar dos esquinas para formar un triángulo.', 'El niño alinea las esquinas con las dos manos.', 'Pasa la mano para marcar bien el pliegue.', 'Prueben otras formas: rectángulo, abanico.', 'Usen las servilletas para poner la mesa.'],
  'Doblar por la mitad formando un rectángulo.', 'Formas de varios pliegues, como un abanico o un bolsillo para los cubiertos.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<rect x="230" y="80" width="130" height="130" rx="4" fill="{COL["amarillo"]}"/>', f'<path d="M390 80 L520 80 L390 210 Z" fill="{COL["rojo"]}"/>', flecha(300, 230, 410, 230, 20), mano2(395, 100, c, 390), mano2(500, 95, c, 520)])

A('Baloncesto de bolas de papel', '3–8 años', '10 min', 'Básico',
  'Fortalecer la mano arrugando papel con una sola mano y luego lanzar con puntería.',
  ['Hojas de periódico o papel usado', 'Cesto o caja'],
  ['Da una hoja al niño.', 'Debe arrugarla hasta formar una bola usando una sola mano, sin ayudarse con la otra ni con el cuerpo.', 'Repite con la otra mano.', 'Lanza las bolas al cesto desde una línea.', 'Aleja el cesto un paso con cada acierto.'],
  'Usar media hoja de papel fino y arrugar con las dos manos.', 'Arrugar con una mano y la otra en la espalda; lanzar con la mano no dominante.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(220, 272, 'lanzar', 1, c), f'<circle cx="290" cy="110" r="18" fill="#E7EAEE" stroke="#C9CDD4" stroke-width="3"/>', flecha(310, 100, 470, 170, -70), cesta(450, 200, 90, 72), ''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="#E7EAEE" stroke="#C9CDD4" stroke-width="3"/>' for x, y in [(480, 196), (505, 200)])])

A('Ligas en la lata', '5–10 años', '10 min', 'Intermedio',
  'Fortalecer los dedos abriendo y estirando ligas elásticas para pasarlas alrededor de un recipiente.',
  ['Lata limpia sin bordes filosos o vaso de plástico', 'Ligas elásticas de colores'],
  ['Sostén la lata con una mano o apóyala en la mesa.', 'El niño estira una liga con los dedos de las dos manos.', 'La pasa por encima de la lata hasta el centro.', 'Coloca todas las ligas que pueda.', 'Luego las quita una por una con pinza de dedos.'],
  'Ligas grandes y flojas o un recipiente fino.', 'Ligas pequeñas o pasar la liga con una sola mano.',
  'Cuidado con que la liga salte hacia la cara. Lata sin bordes cortantes.',
  lambda c: [mesa(), f'<rect x="290" y="80" width="120" height="170" rx="10" fill="#C9CDD4"/>', ''.join(f'<rect x="286" y="{110 + i * 26}" width="128" height="9" rx="4" fill="{PAL[i]}"/>' for i in range(4)), f'<ellipse cx="350" cy="70" rx="66" ry="12" fill="none" stroke="{COL["verde"]}" stroke-width="6"/>', mano2(290, 75, c, 240), mano2(410, 75, c, 460)])

A('Trazar con regla', '7–12 años', '10 min', 'Intermedio',
  'Sostener la regla firme con una mano mientras la otra traza, controlando la presión de ambas.',
  ['Regla de 20–30 cm', 'Lápiz', 'Hoja con puntos para unir'],
  ['Marca pares de puntos en la hoja.', 'El niño apoya la regla uniendo dos puntos.', 'La sostiene firme con los dedos abiertos de una mano.', 'Traza la línea con la otra, sin que la regla se mueva.', 'Unan puntos para formar figuras: casa, estrella.'],
  'Regla con antideslizante y puntos muy separados.', 'Dibujar figuras geométricas con medidas exactas.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(220, 50, 260, 220, f'<line x1="250" y1="220" x2="440" y2="90" stroke="#2F2F3A" stroke-width="3"/><circle cx="250" cy="220" r="6" fill="{c}"/><circle cx="440" cy="90" r="6" fill="{c}"/><circle cx="270" cy="90" r="6" fill="{c}"/>'), f'<rect x="240" y="148" width="230" height="30" rx="4" fill="{COL["amarillo"]}" opacity=".85" transform="rotate(-34 355 163)"/>', mano2(320, 185, c, 270), lapiz(440, 92, 146, 90)])

A('Estructuras con palitos', '5–10 años', '15–20 min', 'Intermedio',
  'Construir figuras en 3D uniendo palitos con bolitas de plastilina, combinando fuerza fina y planificación.',
  ['Palitos de brocheta sin punta o palitos de helado', 'Plastilina o malvaviscos'],
  ['Hagan bolitas de plastilina del tamaño de una canica.', 'Unan tres palitos con bolitas para formar un triángulo.', 'Agreguen palitos hacia arriba para hacer una pirámide.', 'Prueben construir un cubo.', 'Comprueben qué estructura es más firme.'],
  'Figuras planas (triángulo, cuadrado) apoyadas en la mesa.', 'Construir la torre más alta que se sostenga sola.',
  'Cortar las puntas de los palitos de brocheta. Supervisión.',
  lambda c: [mesa(), ''.join(cap(*p, 7, MADERA) for p in [(260, 220, 440, 220), (260, 220, 350, 80), (440, 220, 350, 80), (260, 220, 330, 180), (440, 220, 330, 180), (350, 80, 330, 180)]), ''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="{COL["verde"]}"/>' for x, y in [(260, 220), (440, 220), (350, 80), (330, 180)]), mano2(470, 140, c, 500)])

A('Balero casero', '5–10 años', '10 min', 'Intermedio',
  'Coordinar el movimiento de una mano con la mirada para atrapar una pelota atada en un vaso.',
  ['Vaso de plástico', 'Cuerda de 40 cm', 'Pelota de papel aluminio o pelotita liviana', 'Cinta adhesiva'],
  ['Pega un extremo de la cuerda en el fondo del vaso.', 'Ata el otro extremo a la pelota.', 'El niño sostiene el vaso por abajo.', 'Balancea la pelota hacia arriba e intenta atraparla con el vaso.', 'Cuenten cuántas veces la atrapa seguida; cambien de mano.'],
  'Cuerda corta y vaso grande.', 'Cuerda larga, vaso pequeño o atrapar con la mano no dominante.',
  'Cuerda corta. Pelota liviana para que no golpee fuerte.',
  lambda c: [suelo(), figura(250, 272, 'parado', 1, c, brazos=((60, 30), (-20, -40))), vaso_lado(300, 105, 46, 50, COL['rojo']), cuerda([(323, 155), (360, 140), (390, 90)], '#9AA3AE', 3), pelota(395, 80, 14, '#C9CDD4'), flecha(420, 140, 360, 70, -30)])

A('Tambor con dos baquetas', '3–8 años', '10 min', 'Básico',
  'Alternar y coordinar ambas manos siguiendo ritmos, con fuerza y control.',
  ['Balde boca abajo o caja', 'Dos cucharas de madera'],
  ['El niño toma una cuchara en cada mano.', 'Golpea alternando: derecha, izquierda, derecha, izquierda.', 'Imita ritmos que tú haces: lento, rápido, fuerte, suave.', 'Prueben golpear las dos a la vez.', 'Inventen una canción con el tambor.'],
  'Una sola cuchara o con las manos abiertas.', 'Ritmos de 4 golpes combinando ambas manos y pausas.',
  'Cucharas sin astillas. Cuidado con los dedos.',
  lambda c: [suelo(), figura(250, 272, 'sentado_suelo', 1, c, brazos=((-30, 20), (-40, 40))), f'<path d="M330 200 L420 200 L410 272 L340 272 Z" fill="{COL["azul"]}"/><rect x="325" y="194" width="100" height="12" rx="6" fill="#2C5F96"/>', nota(450, 140, c), nota(500, 110, c, .8)])

A('Pelota alrededor de la cintura', '4–8 años', '5 min', 'Básico',
  'Pasar una pelota de una mano a otra alrededor del cuerpo, coordinando ambas manos sin mirar.',
  ['Pelota mediana'],
  ['De pie, el niño sostiene la pelota frente a la barriga.', 'La pasa a la otra mano por detrás de la espalda.', 'Sigue dando vueltas a la cintura.', 'Cambien de dirección.', 'Pruébenlo alrededor de la cabeza y entre las rodillas.'],
  'Pelota grande y despacio.', 'Pelota pequeña, más rápido o en ocho entre las piernas.',
  'Espacio despejado.',
  lambda c: [suelo(), figura(330, 272, 'parado', 1, c, brazos=((60, 60), (40, 60))), f'<ellipse cx="335" cy="185" rx="80" ry="20" fill="none" stroke="#9AA3AE" stroke-width="4" stroke-dasharray="10 7"/>', pelota(405, 190, 18, COL['rojo']), flecha(250, 175, 270, 200, -10)])

A('Exprimir naranjas', '4–10 años', '10 min', 'Básico',
  'Usar la fuerza de la mano y el brazo, sosteniendo con una mano y girando con la otra.',
  ['Naranjas cortadas por la mitad (corte del adulto)', 'Exprimidor manual', 'Vaso'],
  ['El adulto corta las naranjas por la mitad.', 'El niño sostiene el exprimidor con una mano.', 'Con la otra, presiona la media naranja y la gira.', 'Vierte el jugo en el vaso.', 'Tomen juntos el jugo que prepararon.'],
  'Exprimir con las dos manos directamente sobre un vaso (sin girar).', 'Exprimir varias naranjas para toda la familia y servir sin derramar.',
  'El adulto se encarga del cuchillo.',
  lambda c: [mesa(), f'<circle cx="320" cy="170" r="70" fill="#fff" stroke="#C9CDD4" stroke-width="6"/><circle cx="320" cy="170" r="38" fill="#EEF0F3"/>', f'<circle cx="320" cy="165" r="40" fill="{COL["naranja"]}"/>', fruta('naranja', 450, 100), vaso_arriba(460, 210, 30, COL['naranja']), mano2(320, 150, c, 330), mano2(250, 220, c, 220)])

A('Trasvasar con embudo', '3–7 años', '10 min', 'Básico',
  'Coordinar una mano que sostiene el embudo con otra que vierte, con control y precisión.',
  ['Botella de plástico', 'Embudo', 'Arena, arroz o agua', 'Jarra o vaso'],
  ['Pon el embudo en la boca de la botella.', 'El niño sostiene el embudo con una mano.', 'Con la otra mano vierte despacio desde el vaso.', 'Llena hasta una línea marcada en la botella.', 'Vacíen y repitan cambiando de mano.'],
  'Usar arroz y un embudo grande.', 'Usar agua y llenar hasta líneas de distintas alturas.',
  'Supervisa que no se lleve arroz o arena a la boca.',
  lambda c: [suelo(), mesa_lado(220, 272, 300, 80), botella(370, 192, 100, COL['celeste'], '#ffffff', '#F3E3C3'), f'<path d="M335 70 L405 70 L380 100 L360 100 Z" fill="{COL["rojo"]}"/>', vaso_lado(400, 20, 50, 50, COL['azul']), f'<path d="M405 65 q-10 10 -30 15" stroke="#D9C08F" stroke-width="7" fill="none"/>', mano2(335, 90, c, 270)])

A('Arrastrar la manta con carga', '3–8 años', '10 min', 'Básico',
  'Fortalecer brazos, tronco y piernas tirando de una manta con peso, combinando fuerza y equilibrio.',
  ['Manta o sábana', 'Peluches, cojines o libros como carga'],
  ['Pon la carga sobre la manta.', 'El niño toma la manta con las dos manos.', 'Camina hacia atrás tirando de la manta.', 'Lleva la carga de una punta a otra de la habitación.', 'Agreguen más carga si lo hace con facilidad.'],
  'Carga liviana y tirar caminando hacia adelante.', 'Llevar a un hermano pequeño sentado en la manta con supervisión.',
  'Piso liso, sin escalones ni objetos en el camino.',
  lambda c: [suelo(), figura(250, 272, 'empujar', -1, c, brazos=((20, 10), (10, 0))), f'<path d="M290 262 L560 255 L560 272 L280 272 Z" fill="{COL["celeste"]}"/>', cojin(400, 222, 70, 34, COL['rosa']), f'<circle cx="500" cy="232" r="22" fill="#D9A066"/>', flecha(380, 180, 280, 180, -20)])

A('Plancha con toques de hombro', '7–12 años', '5 min', 'Intermedio',
  'Fortalecer hombros, brazos y tronco sosteniendo el peso del cuerpo y levantando una mano por vez.',
  ['Colchoneta'],
  ['El niño se pone en posición de plancha con brazos estirados (o apoyando las rodillas).', 'Mantiene el cuerpo recto como una tabla.', 'Toca su hombro izquierdo con la mano derecha y vuelve.', 'Alterna los lados sin que la cadera se mueva.', 'Hagan 5 toques por lado y descansen.'],
  'Plancha sobre las rodillas o con las manos apoyadas en un sofá.', 'Más toques o tocar una pelota que está delante.',
  'Detener si hay dolor de muñecas, hombros o espalda.',
  lambda c: [suelo(), colchoneta(160, 560), figura(300, 250, 'gateo', -1, c, piernas=((152, 152), (154, 154)), brazos=((90, 90), (92, 92)))])

A('Tejer con los dedos', '6–12 años', '15–20 min', 'Intermedio',
  'Tejer una cadena usando los dedos como agujas, con coordinación bimanual fina y secuencia.',
  ['Lana gruesa'],
  ['Pasa la lana entre los dedos de la mano no dominante, de ida y vuelta.', 'Repite para que haya dos vueltas en cada dedo.', 'Con la otra mano, pasa la vuelta de abajo por encima de la de arriba, en cada dedo.', 'Agrega otra vuelta y repite.', 'La cadena tejida sale por detrás de la mano.'],
  'Usar solo dos dedos.', 'Tejer una bufanda para un muñeco o una pulsera larga.',
  'No apretar la lana para que no corte la circulación de los dedos.',
  lambda c: [mesa(), f'<g fill="{PIEL}"><ellipse cx="350" cy="200" rx="55" ry="50"/>' + ''.join(f'<rect x="{x - 12}" y="{y}" width="24" height="{h}" rx="12"/>' for x, y, h in [(318, 90, 90), (343, 75, 100), (368, 80, 95), (392, 100, 80)]) + '</g>', ''.join(f'<line x1="300" y1="{130 + i * 18}" x2="410" y2="{126 + i * 18}" stroke="{COL["rosa"]}" stroke-width="7"/>' for i in range(2)), cuerda([(350, 250), (360, 290)], COL['rosa'], 14)])

A('Figuras con papel aluminio', '4–10 años', '10–15 min', 'Básico',
  'Modelar figuras apretando y moldeando papel aluminio, fortaleciendo dedos y palmas.',
  ['Papel aluminio'],
  ['Corta trozos de aluminio de 30 cm.', 'El niño aprieta el aluminio para hacer una pelota dura.', 'Con otro trozo, hagan un «chorizo» para formar un muñeco.', 'Moldeen brazos y piernas apretando con los dedos.', 'Inventen animales o personajes.'],
  'Solo hacer pelotas apretando con las dos manos.', 'Figuras con detalles o que se sostengan de pie.',
  'Cuidado con los bordes del aluminio. Que no lo lleve a la boca.',
  lambda c: [mesa(), f'<g fill="#C9CDD4" stroke="#9AA3AE" stroke-width="3"><circle cx="270" cy="160" r="34"/><circle cx="410" cy="100" r="22"/><rect x="395" y="122" width="30" height="70" rx="12"/><rect x="370" y="135" width="80" height="16" rx="8"/><rect x="398" y="185" width="12" height="50" rx="6"/><rect x="412" y="185" width="12" height="50" rx="6"/></g>', mano2(270, 190, c, 250)])

A('Pelota en la toalla', '5–10 años', '10 min', 'Intermedio',
  'Coordinar los movimientos de ambas manos y con otra persona para lanzar y atrapar una pelota con una toalla.',
  ['Toalla mediana', 'Pelota liviana'],
  ['Dos personas toman la toalla de las puntas, una frente a la otra.', 'Pon la pelota en el centro.', 'A la cuenta de tres, tiren de la toalla hacia arriba para lanzar la pelota.', 'Intenten atraparla de nuevo con la toalla.', 'Cuenten cuántas veces seguidas lo logran.'],
  'Hacer rodar la pelota sobre la toalla sin que caiga.', 'Lanzarla más alto o pasarla a otra pareja con toalla.',
  'Pelota blanda y espacio despejado.',
  lambda c: [suelo(), figura(230, 272, 'parado', 1, ADULTO, tipo='adulto', brazos=((10, -10), (0, -20))), figura(470, 272, 'parado', -1, c, brazos=((10, -10), (0, -20))), f'<path d="M290 150 Q350 185 420 162" stroke="{COL["celeste"]}" stroke-width="16" fill="none" stroke-linecap="round"/>', pelota(350, 100, 18, COL['rojo']), flecha(350, 140, 350, 125, 0)])

A('Perforadora de figuras', '5–10 años', '10 min', 'Intermedio',
  'Fortalecer la mano apretando una perforadora mientras la otra sostiene y guía el papel.',
  ['Perforadora de oficina o perforadora de figuras', 'Tiras de papel de colores'],
  ['El niño mete la tira de papel en la perforadora con una mano.', 'Con la otra, aprieta con fuerza.', 'Hace agujeros en fila a lo largo de la tira.', 'Usen los circulitos para pegarlos en un dibujo.', 'Prueben con papel más grueso.'],
  'Perforadora de una mano y papel fino.', 'Hacer agujeros sobre puntos marcados con precisión.',
  'Mantener los dedos fuera de la zona de corte.',
  lambda c: [mesa(), f'<rect x="250" y="120" width="140" height="70" rx="12" fill="#546E8A"/><rect x="260" y="105" width="120" height="25" rx="10" fill="#7E93AA"/>', f'<rect x="380" y="150" width="140" height="28" fill="{COL["amarillo"]}"/>', ''.join(f'<circle cx="{410 + i * 30}" cy="164" r="7" fill="{MESA}"/>' for i in range(3)), ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{COL["amarillo"]}"/>' for x, y in [(300, 230), (330, 245), (280, 250)]), mano2(320, 110, c, 300), mano2(490, 180, c, 510)])

A('Librito engrapado', '7–12 años', '20 min', 'Intermedio',
  'Usar una grapadora con fuerza y precisión para armar un librito propio, sosteniendo las hojas alineadas.',
  ['3–4 hojas', 'Grapadora', 'Lápices'],
  ['Doblen las hojas por la mitad juntas.', 'El niño alinea los bordes con una mano.', 'Con la otra, coloca la grapadora en el doblez y aprieta.', 'Pongan dos grapas.', 'Escriba o dibuje su propio cuento en el librito.'],
  'Usar clips o cinta en vez de grapas.', 'Libritos de más hojas con portada de cartulina.',
  'Supervisa el uso de la grapadora y mantén los dedos lejos de la punta.',
  lambda c: [mesa(), f'<rect x="240" y="80" width="220" height="150" rx="4" fill="#fff" stroke="#DDDDDD" stroke-width="3"/><line x1="350" y1="80" x2="350" y2="230" stroke="#C9CDD4" stroke-width="3"/>', f'<rect x="320" y="40" width="60" height="120" rx="12" fill="{COL["rojo"]}"/><rect x="326" y="50" width="48" height="100" rx="10" fill="#B84737"/>', mano2(350, 60, c, 380), mano2(260, 210, c, 240)])

A('Peinar a la muñeca', '3–7 años', '10 min', 'Básico',
  'Sostener un objeto con una mano mientras la otra peina, coordinando fuerza y dirección.',
  ['Muñeca con pelo o peluche', 'Cepillo o peine', 'Ligas para el pelo (opcional)'],
  ['El niño sostiene la muñeca firme con una mano.', 'Con la otra mano, cepilla el pelo de arriba abajo.', 'Hagan una colita con una liga, con ayuda.', 'Cambien de mano.', 'Usen la rutina para hablar de su propio peinado.'],
  'Cepillar un peluche grande sin sostenerlo.', 'Hacer colitas, trenzas o peinar con peine fino.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<circle cx="320" cy="140" r="45" fill="{PIEL}"/><path d="M275 140 Q280 80 320 85 Q360 80 365 140 L375 230 L355 230 L350 140 Z" fill="{COL["amarillo"]}"/><path d="M275 140 L265 230 L290 230 L290 140 Z" fill="{COL["amarillo"]}"/><circle cx="308" cy="140" r="4" fill="#2F2F3A"/><circle cx="332" cy="140" r="4" fill="#2F2F3A"/>', f'<rect x="380" y="90" width="80" height="34" rx="10" fill="{COL["rosa"]}" transform="rotate(30 420 107)"/>', mano2(445, 140, c, 480), mano2(290, 230, c, 260)])
