from ilus import *
AREA = dict(clave='visual', nombre='Percepción visual', color='#1E9BC7', edades='3–12 años',
            desc='Actividades para entrenar cómo el niño mira, reconoce, recuerda y ubica lo que ve: discriminar detalles, encontrar figuras, copiar modelos y orientarse en el espacio. Son la base de la lectura, la escritura y las matemáticas.')
ACT = []
def A(t, edad, dur, nivel, obj, mat, pasos, facil, dificil, prec, il):
    ACT.append(dict(t=t, edad=edad, dur=dur, nivel=nivel, obj=obj, mat=mat, pasos=pasos, facil=facil, dificil=dificil, prec=prec, il=il))

def hoja(x, y, w, h, extra=''):
    return papel(x, y, w, h) + extra

A('Encuentra las diferencias', '4–10 años', '10 min', 'Básico',
  'Mejorar la discriminación visual y la atención a los detalles comparando dos dibujos casi iguales.',
  ['Dos dibujos iguales hechos por ti con 3–7 diferencias', 'Lápiz de color para marcar'],
  ['Dibuja una casa, un sol y un árbol; cópialos y cambia algunos detalles en la segunda copia.', 'Pon los dos dibujos uno al lado del otro.', 'Pide al niño que busque qué cambió, mirando parte por parte.', 'Marca cada diferencia con un círculo.', 'Al final, cuenten cuántas encontró.'],
  'Solo 2 o 3 diferencias grandes, como un color o un objeto que falta.', 'Diferencias pequeñas: una ventana menos, un botón distinto, cronometrar el tiempo.',
  'Ninguna en especial.',
  lambda c: [mesa(150, 22, 400), hoja(175, 60, 165, 170, forma('triangulo', 257, 120, 70, COL['rojo']) + f'<rect x="227" y="150" width="60" height="55" fill="{COL["amarillo"]}"/>' + forma('circulo', 310, 85, 30, COL['naranja'])),
                hoja(360, 60, 165, 170, forma('triangulo', 442, 120, 70, COL['azul']) + f'<rect x="412" y="150" width="60" height="55" fill="{COL["amarillo"]}"/>' + f'<circle cx="442" cy="120" r="44" fill="none" stroke="{c}" stroke-width="4"/>'), brazo_mesa(500, 480, 195, c)])

A('¿Dónde está el gato?', '3–8 años', '10 min', 'Básico',
  'Entrenar la figura-fondo: encontrar un elemento concreto dentro de una imagen con muchos detalles.',
  ['Revistas, libros ilustrados o un dibujo lleno de objetos', 'Lista de 5 cosas para buscar'],
  ['Elige una imagen con muchos elementos.', 'Nombra un objeto para buscar: «¿dónde está el gato?».', 'El niño lo busca y lo señala con el dedo.', 'Sigue con el resto de la lista.', 'Luego el niño elige qué debes buscar tú.'],
  'Imágenes con pocos elementos y colores muy distintos.', 'Buscar cosas pequeñas o contar cuántas veces aparece algo.',
  'Ninguna en especial.',
  lambda c: [mesa(160, 22, 380), hoja(190, 45, 320, 220, ''.join(forma(t, x, y, s, col) for t, x, y, s, col in [('circulo', 240, 90, 40, COL['rojo']), ('cuadrado', 300, 120, 40, COL['verde']), ('triangulo', 380, 90, 44, COL['amarillo']), ('estrella', 450, 130, 46, COL['morado']), ('circulo', 260, 200, 34, COL['azul']), ('rombo', 340, 205, 40, COL['naranja']), ('corazon', 430, 210, 44, COL['rosa'])]) + f'<circle cx="450" cy="130" r="34" fill="none" stroke="{c}" stroke-width="5"/>'), brazo_mesa(520, 470, 150, c)])

A('Memoria de la bandeja', '4–10 años', '10 min', 'Intermedio',
  'Ejercitar la memoria visual observando objetos y descubriendo cuál desapareció.',
  ['Bandeja', '5–10 objetos pequeños de la casa', 'Paño para tapar'],
  ['Coloca 5 objetos en la bandeja y deja que el niño los mire 30 segundos.', 'Tapa la bandeja con el paño.', 'Sin que mire, quita un objeto.', 'Destapa y pregunta: «¿qué falta?».', 'Cambien de rol: ahora él quita algo y tú adivinas.'],
  'Solo 3 objetos muy distintos.', 'Más objetos, menos tiempo de observación o cambiar dos objetos de lugar.',
  'Objetos seguros para la edad.',
  lambda c: [mesa(), f'<rect x="220" y="70" width="260" height="180" rx="12" fill="#C9CDD4"/>', fruta('manzana', 270, 120), lapiz(320, 200, 0, 70), bloque(400, 100, 40, COL['verde']), f'<circle cx="430" cy="200" r="24" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="7 6"/>', texto(430, 206, '?', c, 22)])

A('Completa el dibujo', '4–8 años', '10 min', 'Básico',
  'Desarrollar el cierre visual: reconocer una figura aunque esté incompleta y terminarla.',
  ['Hojas con dibujos incompletos (una casa sin techo, una cara sin ojo)', 'Lápices de colores'],
  ['Dibuja figuras simples a las que les falte una parte.', 'Muestra una al niño y pregunta qué es.', 'Pregunta: «¿qué le falta?».', 'Que dibuje la parte que falta.', 'Coloreen juntos el dibujo terminado.'],
  'Dibujos a los que les falta una parte grande y evidente.', 'Dibujos con varias partes faltantes o figuras punteadas a medias.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(240, 50, 220, 200, f'<circle cx="350" cy="140" r="60" fill="none" stroke="#2F2F3A" stroke-width="5"/><circle cx="328" cy="125" r="6" fill="#2F2F3A"/><path d="M325 165 q25 18 50 0" fill="none" stroke="#2F2F3A" stroke-width="5" stroke-linecap="round"/><circle cx="372" cy="125" r="9" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="5 4"/>'), lapiz(410, 130, -40, 80, COL['azul'])])

A('Rompecabezas de foto', '3–7 años', '10 min', 'Básico',
  'Trabajar el análisis y la síntesis visual armando una foto conocida cortada en piezas.',
  ['Foto impresa o imagen de revista pegada en cartulina', 'Tijeras (uso del adulto)'],
  ['Pega la imagen en cartulina para que quede firme.', 'Córtala en 4 piezas rectas.', 'Muestra la imagen completa antes de mezclar.', 'Mezcla las piezas y pide al niño que la arme.', 'Cuando lo logre, corta la imagen en más piezas.'],
  'Cortar en 2 o 3 piezas y dejar la imagen original a la vista.', 'Cortar en 9 piezas o en formas diagonales.',
  'El adulto se encarga del corte.',
  lambda c: [mesa(), carta(220, 70, 110, 80, COL['celeste'], contenido=forma('circulo', 300, 100, 40, COL['amarillo'])), carta(335, 70, 110, 80, COL['celeste']), carta(220, 155, 110, 80, '#8BC27A'), carta(380, 175, 110, 80, '#8BC27A', rot=14, contenido=forma('triangulo', 435, 200, 40, COL['rojo'])), brazo_mesa(480, 450, 220, c)])

A('Copiar el mosaico', '5–10 años', '10–15 min', 'Intermedio',
  'Reproducir un patrón de colores en una cuadrícula, trabajando relaciones espaciales y atención.',
  ['Cuadrícula dibujada de 3×3 o 4×4', 'Cuadrados de papel de colores o fichas', 'Modelo hecho por el adulto'],
  ['Arma un modelo con fichas en una cuadrícula.', 'Da al niño una cuadrícula vacía igual.', 'Pide que copie el modelo pieza por pieza.', 'Al terminar, comparen fila por fila.', 'Si hay errores, que los busque él mismo.'],
  'Cuadrícula de 2×2 con dos colores.', 'Cuadrícula de 5×5, copiar de memoria o copiar el modelo girado.',
  'Ninguna en especial.',
  lambda c: [mesa(140, 22, 420), tablero_cuadricula(170, 70, 3, 55, [(0, 0, COL['rojo']), (1, 1, COL['rojo']), (2, 2, COL['rojo']), (2, 0, COL['azul']), (0, 2, COL['azul'])]), tablero_cuadricula(370, 70, 3, 55, [(0, 0, COL['rojo']), (1, 1, COL['rojo']), (2, 0, COL['azul'])]), bloque(400, 245, 34, COL['azul'], 10), brazo_mesa(480, 450, 245, c)])

A('Caminos enredados', '5–10 años', '10 min', 'Intermedio',
  'Seguir con la vista líneas que se cruzan, mejorando el seguimiento visual y la concentración.',
  ['Hoja con 3–4 líneas de colores que se cruzan, con un dibujo al inicio y otro al final'],
  ['Dibuja líneas que salgan de 3 animales y se crucen hasta llegar a 3 casas.', 'Pide que siga con el dedo la línea de un animal.', 'Pregunta: «¿a qué casa llega el perro?».', 'Ahora que lo haga solo con la mirada.', 'Verifiquen con el dedo.'],
  'Líneas de colores distintos y pocos cruces.', 'Líneas todas del mismo color y con más cruces.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(200, 40, 300, 220, f'<path d="M230 80 C330 80 330 220 470 220" fill="none" stroke="{COL["rojo"]}" stroke-width="5"/><path d="M230 150 C320 60 380 60 470 80" fill="none" stroke="{COL["azul"]}" stroke-width="5"/><path d="M230 220 C330 220 360 130 470 150" fill="none" stroke="{COL["verde"]}" stroke-width="5"/>' + ''.join(f'<circle cx="225" cy="{y}" r="12" fill="{col}"/><rect x="465" y="{y2 - 12}" width="24" height="24" rx="4" fill="#C9CDD4"/>' for y, col, y2 in [(80, COL['rojo'], 80), (150, COL['azul'], 150), (220, COL['verde'], 220)])), brazo_mesa(260, 235, 150, c)])

A('Sopa de letras gigante', '6–12 años', '15 min', 'Intermedio',
  'Buscar palabras entre letras desordenadas para entrenar el barrido visual organizado.',
  ['Cartulina con una cuadrícula de letras de 6×6', 'Lista de 4–6 palabras escondidas', 'Marcadores'],
  ['Escribe en la cuadrícula las palabras en horizontal y vertical, y rellena con otras letras.', 'Da la lista de palabras al niño.', 'Enséñale a buscar la primera letra de la palabra, fila por fila.', 'Que rodee cada palabra encontrada.', 'Tacha la palabra en la lista.'],
  'Cuadrícula de 4×4 y palabras solo horizontales.', 'Palabras en diagonal y al revés.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(220, 40, 260, 230, ''.join(texto(245 + i * 42, 80 + j * 36, l, '#2F2F3A', 22, 700) for j, fila in enumerate(['SOLMAR', 'ACASAP', 'PEROTL', 'OGATOU', 'LUNAXZ']) for i, l in enumerate(fila)) + f'<rect x="227" y="54" width="128" height="34" rx="17" fill="none" stroke="{c}" stroke-width="4"/><rect x="267" y="162" width="170" height="34" rx="17" fill="none" stroke="{COL["rojo"]}" stroke-width="4"/>')])

A('Une el objeto con su sombra', '3–7 años', '10 min', 'Básico',
  'Reconocer formas por su contorno, desarrollando la constancia de la forma.',
  ['Objetos de la casa (taza, tijera, llave, cuchara)', 'Hoja grande y lápiz'],
  ['Pon cada objeto sobre la hoja y dibuja su contorno.', 'Rellena los contornos de negro o gris: son las «sombras».', 'Mezcla los objetos al lado de la hoja.', 'El niño pone cada objeto sobre su sombra.', 'Agrega más objetos parecidos entre sí.'],
  'Objetos con formas muy diferentes.', 'Usar solo dibujos de las sombras, sin los objetos reales.',
  'Objetos sin filo.',
  lambda c: [mesa(), hoja(210, 40, 280, 220, forma('estrella', 280, 110, 70, '#9AA3AE') + f'<g transform="rotate(30 420 120)"><rect x="360" y="110" width="110" height="18" rx="9" fill="#9AA3AE"/><circle cx="360" cy="119" r="24" fill="#9AA3AE"/></g>' + forma('corazon', 300, 205, 70, '#9AA3AE')), forma('estrella', 420, 215, 66, COL['amarillo']), brazo_mesa(460, 445, 240, c)])

A('Tangram', '6–12 años', '15 min', 'Avanzado',
  'Componer figuras con piezas geométricas, trabajando relaciones espaciales, rotación mental y planificación.',
  ['Tangram de 7 piezas (de cartulina o comprado)', 'Modelos de figuras para copiar'],
  ['Corta las 7 piezas de un tangram en cartulina gruesa.', 'Muestra un modelo con las líneas de cada pieza marcadas.', 'El niño coloca las piezas encima del modelo.', 'Después usa modelos con solo el contorno.', 'Invita a inventar figuras nuevas y dibujarlas.'],
  'Modelos a tamaño real con las piezas marcadas.', 'Modelos más pequeños o figuras de memoria.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<path d="M260 230 L350 140 L440 230 Z" fill="{COL["rojo"]}"/><path d="M350 140 L395 95 L440 140 L395 185 Z" fill="{COL["amarillo"]}"/><path d="M260 230 L260 140 L305 185 Z" fill="{COL["verde"]}"/><path d="M395 95 L440 50 L440 140 Z" fill="{COL["azul"]}"/>', f'<path d="M470 120 L520 70 L520 170 Z" fill="{COL["morado"]}" transform="rotate(25 500 120)"/>', brazo_mesa(500, 500, 190, c)])

A('¿Qué cambió de lugar?', '4–9 años', '10 min', 'Intermedio',
  'Fortalecer la memoria visual y la atención a la posición de los objetos en el espacio.',
  ['4–6 juguetes', 'Una mesa o el piso'],
  ['Ordena los juguetes en fila frente al niño.', 'Deja que los mire 20 segundos.', 'Pide que cierre los ojos y cambia dos juguetes de lugar.', 'Al abrir los ojos, debe decir qué cambió.', 'Que los devuelva a su posición original.'],
  'Cambiar de lugar un solo juguete, en una fila de tres.', 'Más juguetes en dos filas o en disposición libre.',
  'Ninguna en especial.',
  lambda c: [mesa(), bloque(225, 120, 45, COL['rojo']), pelota(320, 143, 24, COL['azul']), bloque(375, 120, 45, COL['verde']), forma('estrella', 470, 143, 52, COL['amarillo']), flecha(250, 220, 395, 220, 30), flecha(395, 105, 250, 105, -30)])

A('Arriba, abajo, delante, detrás', '3–6 años', '10 min', 'Básico',
  'Comprender conceptos espaciales básicos ubicando objetos según una consigna.',
  ['Caja de cartón', 'Peluche pequeño'],
  ['Pon la caja en el piso.', 'Pide: «pon el peluche arriba de la caja».', 'Sigue con abajo, adentro, delante, detrás y al lado.', 'Ahora tú lo ubicas y el niño dice dónde está.', 'Luego que el niño se ubique él mismo: «ponte detrás de la silla».'],
  'Solo arriba, abajo y adentro.', 'Agregar derecha e izquierda o consignas dobles.',
  'Ninguna en especial.',
  lambda c: [suelo(), caja_carton(300, 192, 120, 80), f'<circle cx="360" cy="170" r="22" fill="#D9A066"/><circle cx="345" cy="150" r="9" fill="#D9A066"/><circle cx="375" cy="150" r="9" fill="#D9A066"/><circle cx="353" cy="167" r="3" fill="#2F2F3A"/><circle cx="367" cy="167" r="3" fill="#2F2F3A"/>', texto(360, 110, 'arriba', c, 20), texto(250, 245, 'al lado', '#9AA3AE', 16), figura(500, 272, 'parado', -1, c, brazos=((160, 170), (175, 185)))])

A('Dibujo dictado en cuadrícula', '6–12 años', '15 min', 'Avanzado',
  'Ubicar posiciones en una cuadrícula siguiendo instrucciones, trabajando orientación espacial y lateralidad.',
  ['Hoja cuadriculada con casillas grandes', 'Lápices de colores'],
  ['Marca un punto de partida en la cuadrícula.', 'Dicta movimientos: «2 a la derecha, 1 abajo», pintando cada casilla.', 'Al final, aparece una figura (una escalera, una letra).', 'Comparen con tu modelo.', 'Cambien de rol: el niño dicta y tú pintas.'],
  'Solo arriba, abajo y a los lados, de una casilla por vez.', 'Instrucciones con números grandes o diagonales.',
  'Ninguna en especial.',
  lambda c: [mesa(), tablero_cuadricula(230, 45, 5, 46, [(0, 0, c), (1, 0, c), (1, 1, c), (2, 1, c), (2, 2, c), (3, 2, c), (3, 3, c)]), texto(290, 290, '→ →  ↓', '#2F2F3A', 20)])

A('Misma forma, otro tamaño', '4–8 años', '10 min', 'Básico',
  'Reconocer que una forma es la misma aunque cambie de tamaño, color o posición (constancia de forma).',
  ['Figuras recortadas en cartulina: círculos, cuadrados, triángulos de varios tamaños y colores'],
  ['Mezcla todas las figuras sobre la mesa.', 'Pide que junte todos los triángulos, sin importar el color o tamaño.', 'Luego todos los círculos y los cuadrados.', 'Gira algunas figuras para que estén «de cabeza».', 'Que explique cómo sabe que es la misma forma.'],
  'Solo dos formas muy distintas.', 'Incluir rombos, rectángulos y óvalos parecidos.',
  'Ninguna en especial.',
  lambda c: [mesa(), forma('triangulo', 240, 100, 60, COL['rojo']), forma('triangulo', 330, 110, 34, COL['azul']), f'<path d="M420 80 L460 150 L380 150 Z" fill="{COL["verde"]}" transform="rotate(180 420 115)"/>', forma('circulo', 250, 200, 60, COL['amarillo']), forma('circulo', 340, 210, 30, COL['morado']), forma('cuadrado', 440, 210, 56, COL['naranja'])])

A('Veo veo', '3–8 años', '10 min', 'Básico',
  'Explorar el entorno con la mirada buscando objetos por color, forma o letra inicial.',
  ['Ninguno: los objetos de la habitación o la calle'],
  ['Elige en secreto un objeto de la habitación.', 'Di: «veo, veo, una cosa de color… rojo».', 'El niño mira a su alrededor y dice qué cree que es.', 'Da pistas extra si no lo encuentra: «es redonda».', 'Cambien de turno.'],
  'Usar solo colores muy evidentes.', 'Usar la letra inicial del objeto o su forma.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(250, 272, 'parado', 1, c, brazos=((60, 40), (-20, -25))), ojo_grande(360, 80, .8, c), pelota(470, 252, 20, COL['rojo']), f'<rect x="520" y="160" width="70" height="112" rx="6" fill="{MADERA}"/>', libro(530, 175, 50, 30, COL['azul']), texto(360, 140, 'veo, veo…', c, 18)])

A('Letras escondidas', '5–9 años', '10 min', 'Intermedio',
  'Encontrar letras o números entre otros parecidos, mejorando la discriminación y la figura-fondo.',
  ['Hoja con letras mezcladas (b, d, p, q) o un periódico', 'Marcador'],
  ['Escribe una fila larga de letras mezcladas, con algunas parecidas.', 'Elige una letra objetivo, por ejemplo la «b».', 'El niño rodea todas las «b» que encuentre, de izquierda a derecha.', 'Al terminar, revisen juntos si se saltó alguna.', 'Cambia la letra objetivo.'],
  'Buscar una letra entre letras muy diferentes.', 'Buscar dos letras a la vez o hacerlo con un periódico real.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(200, 50, 300, 210, ''.join(texto(232 + i * 34, 95 + j * 52, l, '#2F2F3A', 30, 700) for j, fila in enumerate(['bdpbqd', 'dbqpbd', 'pbdbqp']) for i, l in enumerate(fila)) + ''.join(f'<circle cx="{232 + i * 34}" cy="{85 + j * 52}" r="17" fill="none" stroke="{c}" stroke-width="4"/>' for j, fila in enumerate(['bdpbqd', 'dbqpbd']) for i, l in enumerate(fila) if l == 'b'))])

A('¿Cuál es diferente?', '3–8 años', '10 min', 'Básico',
  'Comparar elementos y encontrar el que no corresponde, por forma, color, tamaño u orientación.',
  ['Fichas o dibujos en filas de 4 donde uno es distinto'],
  ['Prepara filas de 4 dibujos: tres iguales y uno diferente.', 'Muestra la primera fila.', 'Pide que señale el que es distinto.', 'Pregunta en qué es distinto.', 'Avanza a filas con diferencias más sutiles.'],
  'Diferencias de color muy claras.', 'Diferencias de orientación: una flecha apuntando a otro lado.',
  'Ninguna en especial.',
  lambda c: [mesa(), ''.join(carta(205 + i * 75, 70, 62, 62, '#fff', contenido=forma('triangulo', 236 + i * 75, 101, 34, COL['verde'])) for i in range(4)), carta(430, 70, 62, 62, '#fff', borde=c, contenido=f'<path d="M444 85 L478 85 L461 118 Z" fill="{COL["verde"]}"/>'), ''.join(carta(205 + i * 75, 170, 62, 62, '#fff', contenido=forma('circulo', 236 + i * 75, 201, 34, COL['rojo'] if i != 1 else COL['azul'])) for i in range(4)), carta(430, 170, 62, 62, '#fff', contenido=forma('circulo', 461, 201, 34, COL['rojo']))])

A('Rompecabezas de siluetas', '4–8 años', '10 min', 'Intermedio',
  'Ubicar piezas mirando el contorno, desarrollando el análisis de formas y la rotación mental.',
  ['Cartulina', 'Figuras de cartulina de colores (casa, árbol, auto)', 'Lápiz'],
  ['Arma una figura (por ejemplo, una casa con un cuadrado y un triángulo) sobre la cartulina.', 'Dibuja el contorno de cada pieza y retíralas.', 'Da las piezas mezcladas al niño.', 'Debe colocar cada una en su contorno.', 'Hagan figuras cada vez más complejas.'],
  'Pocas piezas y contornos de distinto color.', 'Solo el contorno exterior de la figura completa, sin las líneas internas.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(210, 45, 280, 220, '<path d="M270 160 L340 95 L410 160 Z" fill="none" stroke="#9AA3AE" stroke-width="4" stroke-dasharray="8 6"/><rect x="285" y="160" width="110" height="80" fill="none" stroke="#9AA3AE" stroke-width="4" stroke-dasharray="8 6"/>' + f'<rect x="285" y="160" width="110" height="80" fill="{COL["amarillo"]}"/>'), f'<path d="M420 240 L490 175 L560 240 Z" fill="{COL["rojo"]}" transform="rotate(-20 490 210)"/>', brazo_mesa(520, 520, 230, c)])

A('Mapa de mi cuarto', '6–12 años', '15–20 min', 'Avanzado',
  'Representar el espacio en un plano visto desde arriba y usarlo para encontrar objetos.',
  ['Hoja grande', 'Lápices', 'Un juguete para esconder'],
  ['Dibujen juntos el cuarto visto desde arriba: cama, puerta, mesa, ventana.', 'El adulto esconde un juguete en el cuarto.', 'Marca con una X en el mapa dónde está.', 'El niño usa el mapa para encontrarlo.', 'Cambien de rol: el niño esconde y marca.'],
  'Usar un mapa ya dibujado por el adulto, con pocos muebles.', 'Hacer el mapa de toda la casa o del patio.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(205, 40, 290, 230, f'<rect x="225" y="60" width="90" height="130" rx="6" fill="{COL["celeste"]}"/><rect x="380" y="60" width="95" height="50" rx="4" fill="{MADERA}"/><rect x="400" y="240" width="60" height="12" fill="#9AA3AE"/>' + texto(420, 180, '✕', COL['rojo'], 40)), brazo_mesa(260, 270, 230, c)])

A('Flechas para moverse', '4–9 años', '10 min', 'Intermedio',
  'Interpretar símbolos de dirección y convertirlos en movimientos del cuerpo.',
  ['Tarjetas con flechas (arriba, abajo, derecha, izquierda)', 'Espacio libre'],
  ['Explica qué significa cada flecha: arriba es saltar, abajo agacharse, a los lados un paso.', 'Muestra una tarjeta y el niño hace el movimiento.', 'Muestra secuencias de 3 tarjetas en fila.', 'Que realice la secuencia completa.', 'Que el niño arme una secuencia para el adulto.'],
  'Solo flechas a los lados, una por vez.', 'Secuencias de 5 flechas o mirar la secuencia y hacerla de memoria.',
  'Espacio despejado.',
  lambda c: [suelo(), ''.join(carta(120 + i * 85, 40, 70, 70, '#fff', contenido=texto(155 + i * 85, 92, a, c, 44)) for i, a in enumerate(['→', '↑', '←'])), figura(450, 272, 'saltar', 1, c)])

A('Ordenar por tamaño', '3–6 años', '10 min', 'Básico',
  'Comparar tamaños y ordenar objetos de menor a mayor, base del pensamiento lógico.',
  ['5 objetos parecidos de distintos tamaños (vasos, cucharas, botellas)'],
  ['Pon los objetos mezclados.', 'Pregunta cuál es el más grande y cuál el más pequeño.', 'Pide que los ordene en fila del más pequeño al más grande.', 'Revisen juntos tocando cada uno.', 'Ahora al revés: del más grande al más pequeño.'],
  'Solo tres objetos con mucha diferencia de tamaño.', 'Siete objetos con diferencias pequeñas, o ordenar dibujos.',
  'Objetos irrompibles.',
  lambda c: [suelo(), ''.join(botella(200 + i * 75, 272, 60 + i * 28, COL['celeste'], PAL[i]) for i in range(5)), flecha(190, 60, 520, 60, -20)])

A('Sombras con linterna', '4–10 años', '10–15 min', 'Básico',
  'Reconocer objetos por su silueta y explorar cómo cambia la forma según la posición.',
  ['Linterna', 'Pared clara', 'Juguetes u objetos con formas reconocibles'],
  ['Oscurece un poco la habitación.', 'Ilumina un objeto contra la pared para proyectar su sombra.', 'El niño adivina qué objeto es.', 'Acerquen y alejen el objeto: ¿qué pasa con la sombra?', 'Hagan figuras de animales con las manos.'],
  'Objetos muy conocidos y fáciles de reconocer.', 'Girar el objeto para que la silueta sea menos obvia.',
  'No mirar directamente la luz de la linterna.',
  lambda c: [suelo(), f'<rect x="470" y="30" width="200" height="242" fill="#EEF0F3"/>', linterna_luz(270, 150, 470, 150), forma('estrella', 380, 150, 40, COL['amarillo']), forma('estrella', 560, 150, 100, '#555A63'), figura(200, 272, 'parado', 1, c, brazos=((60, 30), (-5, -5)))])

A('Palitos: copia la figura', '4–9 años', '10 min', 'Intermedio',
  'Copiar figuras hechas con palitos, trabajando la orientación de líneas y la percepción espacial.',
  ['10–15 palitos de helado o hisopos', 'Modelos dibujados (casa, estrella, letras)'],
  ['Arma una figura sencilla con 3–4 palitos.', 'Da al niño la misma cantidad de palitos.', 'Pide que copie la figura al lado de la tuya.', 'Comparen la posición de cada palito.', 'Aumenta la cantidad de palitos.'],
  'Figuras de 2 palitos: una cruz, una L.', 'Copiar desde un dibujo en vez de un modelo real, o de memoria.',
  'Supervisa el uso de hisopos para que no los lleven a los oídos.',
  lambda c: [mesa(), ''.join(cap(*p, 10, MADERA) for p in [(230, 200, 290, 110), (290, 110, 350, 200), (230, 200, 350, 200), (240, 160, 340, 160)]), ''.join(cap(*p, 10, '#D9A066') for p in [(380, 200, 440, 110), (440, 110, 500, 200)]), cap(400, 250, 470, 250, 10, '#D9A066'), brazo_mesa(480, 470, 255, c)])

A('Cartas rápidas: pares iguales', '5–10 años', '10 min', 'Intermedio',
  'Encontrar parejas iguales lo más rápido posible, mejorando la velocidad de procesamiento visual.',
  ['Pares de cartas con dibujos (memoria o naipes)'],
  ['Pon todas las cartas boca arriba, mezcladas.', 'A la señal, el niño busca dos cartas iguales y las junta.', 'Sigue hasta encontrar todas las parejas.', 'Mide el tiempo con un reloj.', 'Intenta mejorar la marca en la siguiente ronda.'],
  'Pocas parejas y sin reloj.', 'Más parejas, cartas muy parecidas o jugar contra otro jugador.',
  'Ninguna en especial.',
  lambda c: [mesa(), ''.join(carta(200 + (i % 4) * 75, 55 + (i // 4) * 100, 62, 84, '#fff', rot=(-8, 5, -3, 9, 4, -6, 7, -4)[i], contenido=forma(('circulo', 'estrella', 'triangulo', 'corazon')[i % 4] if i < 4 else ('corazon', 'circulo', 'estrella', 'triangulo')[i % 4], 231 + (i % 4) * 75, 97 + (i // 4) * 100, 34, PAL[(i % 4) if i < 4 else (3 - i % 4 + 4) % 8])) for i in range(8)), reloj_arena(540, 90, .7)])

A('Busca en la revista', '5–10 años', '15 min', 'Intermedio',
  'Explorar una página real buscando elementos concretos, entrenando el barrido visual y la atención.',
  ['Revista o folleto de supermercado', 'Tijeras', 'Pegamento y hoja'],
  ['Elige una categoría: cosas rojas, animales, una letra.', 'El niño busca en la revista y rodea lo que encuentra.', 'Recorta 5 elementos (si ya maneja tijeras).', 'Los pega en una hoja formando un collage.', 'Nombren cada elemento encontrado.'],
  'Categorías amplias: «algo que se come».', 'Categorías específicas: «palabras que empiezan con M».',
  'Tijeras de punta redonda y supervisión.',
  lambda c: [mesa(), f'<rect x="210" y="45" width="280" height="220" rx="4" fill="#fff" stroke="#DDDDDD" stroke-width="3"/><line x1="350" y1="45" x2="350" y2="265" stroke="#DDDDDD" stroke-width="3"/>', fruta('manzana', 270, 100), fruta('platano', 300, 200), fruta('fresa', 420, 110), fruta('uva', 430, 205), f'<circle cx="270" cy="100" r="30" fill="none" stroke="{c}" stroke-width="4"/><circle cx="420" cy="110" r="30" fill="none" stroke="{c}" stroke-width="4"/>', tijera(520, 200, -30)])

A('¿Qué es esto de cerca?', '5–10 años', '10 min', 'Intermedio',
  'Reconocer objetos a partir de una parte, desarrollando el cierre visual y el razonamiento.',
  ['Fotos de objetos tomadas muy de cerca con el celular', 'O un papel con un agujero para tapar una imagen'],
  ['Saca fotos muy cercanas de objetos de la casa: un cepillo, una toalla, una llave.', 'Muestra la foto al niño.', 'Pregunta: «¿qué crees que es?».', 'Si no lo sabe, muestra una foto un poco más lejana.', 'Busquen juntos el objeto real en la casa.'],
  'Mostrar una parte grande y característica del objeto.', 'Fotos muy cercanas de texturas, o que él saque las fotos para el adulto.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<rect x="230" y="60" width="240" height="190" rx="10" fill="#2F2F3A"/><circle cx="350" cy="155" r="70" fill="#fff"/>', ''.join(f'<rect x="{305 + i * 14}" y="115" width="8" height="70" rx="3" fill="{COL["azul"]}"/>' for i in range(7)), texto(350, 290, '¿qué es?', c, 18)])

A('Laberinto de cinta en la mesa', '4–9 años', '10 min', 'Básico',
  'Planificar un recorrido mirando antes de mover, combinando percepción visual y control de la mano.',
  ['Cinta adhesiva de papel', 'Auto de juguete o tapita'],
  ['Pega cinta en la mesa formando un camino con curvas y una salida.', 'El niño mira el recorrido y dice por dónde irá.', 'Mueve el auto por el camino sin salirse.', 'Agrega caminos sin salida para que elija.', 'Que diseñe un laberinto para el adulto.'],
  'Camino ancho y sin bifurcaciones.', 'Camino estrecho con varias bifurcaciones.',
  'Ninguna en especial.',
  lambda c: [mesa(), cuerda([(210, 60), (330, 60), (330, 140), (240, 140), (240, 230), (480, 230), (480, 90), (420, 90)], '#F3E3C3', 26), cuerda([(210, 60), (330, 60), (330, 140), (240, 140), (240, 230), (480, 230), (480, 90), (420, 90)], '#fff', 3), f'<rect x="228" y="220" width="34" height="20" rx="6" fill="{COL["rojo"]}"/>', forma('estrella', 420, 90, 34, COL['amarillo'])])

A('Simetría: completa la mitad', '6–12 años', '15 min', 'Avanzado',
  'Reproducir la mitad faltante de una figura simétrica, trabajando orientación espacial y precisión.',
  ['Hoja cuadriculada', 'Lápiz y lápices de colores', 'Espejo pequeño (opcional)'],
  ['Traza una línea vertical en el centro de la hoja.', 'Dibuja la mitad de una figura (mariposa, casa, cara) en un lado.', 'El niño dibuja la otra mitad igual, como en un espejo.', 'Revisen con un espejo apoyado en la línea.', 'Coloreen la figura de forma simétrica también.'],
  'Figuras simples de pocas líneas en hoja cuadriculada grande.', 'Figuras con detalles o en hoja lisa.',
  'Si usan espejo, que sea irrompible.',
  lambda c: [mesa(), hoja(220, 40, 260, 230, f'<line x1="350" y1="50" x2="350" y2="260" stroke="#9AA3AE" stroke-width="3" stroke-dasharray="8 6"/><path d="M350 90 Q260 40 250 130 Q260 200 350 160" fill="{COL["morado"]}"/><path d="M350 160 Q290 220 320 250 Q345 240 350 200" fill="{COL["rosa"]}"/><path d="M350 90 Q440 40 450 130 Q440 200 350 160" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="6 5"/>'), lapiz(420, 200, -50, 80, COL['azul'])])

A('Lotería de detalles', '4–8 años', '10–15 min', 'Intermedio',
  'Encontrar en un tablero la imagen exacta que se nombra o se muestra, atendiendo a detalles.',
  ['Tableros con 6 dibujos parecidos', 'Tarjetas sueltas iguales a los dibujos', 'Fichas o tapitas'],
  ['Dibuja tableros con objetos que se parecen (gatos con distinto collar, casas con distinta puerta).', 'Saca una tarjeta y muéstrala.', 'El niño busca la imagen igual en su tablero.', 'Si la tiene, la tapa con una ficha.', 'Gana quien llena primero el tablero.'],
  'Dibujos muy distintos entre sí.', 'Dibujos que solo difieren en un detalle pequeño.',
  'Fichas grandes si hay niños pequeños cerca.',
  lambda c: [mesa(), tablero_cuadricula(215, 60, 3, 65), ''.join(f'<circle cx="{247 + (i % 3) * 65}" cy="{92 + (i // 3) * 65}" r="20" fill="{PAL[i % 4]}"/>' for i in range(9)), ''.join(f'<circle cx="{247 + (i % 3) * 65}" cy="{92 + (i // 3) * 65}" r="22" fill="{MADERA}"/>' for i in (0, 4)), carta(440, 100, 70, 90, '#fff', borde=c, contenido=forma('circulo', 475, 145, 40, COL['azul']))])

A('Torre de memoria', '5–10 años', '10 min', 'Intermedio',
  'Recordar y reproducir el orden de colores de una torre, entrenando la memoria visual secuencial.',
  ['Bloques o vasos de colores (dos juegos iguales)', 'Paño'],
  ['Arma una torre de 3 colores.', 'El niño la mira 10 segundos.', 'Tápala con el paño.', 'Con sus bloques, el niño arma una torre igual de memoria.', 'Destapen y comparen.'],
  'Torres de 2 colores y más tiempo para mirar.', 'Torres de 5 o 6 bloques, o recordar dos torres.',
  'Ninguna en especial.',
  lambda c: [mesa(), bloque(250, 190, 50, COL['rojo']), bloque(250, 140, 50, COL['azul']), bloque(250, 90, 50, COL['amarillo']), f'<path d="M230 60 Q275 20 320 60 L325 250 L225 250 Z" fill="{COL["rosa"]}" opacity=".35"/>', bloque(400, 190, 50, COL['rojo']), bloque(400, 140, 50, COL['azul']), bloque(480, 200, 40, COL['amarillo'], 15), brazo_mesa(500, 495, 215, c)])

A('Contar figuras escondidas', '6–12 años', '10 min', 'Avanzado',
  'Analizar una imagen con figuras superpuestas y contar cuántas hay de cada tipo.',
  ['Dibujo con figuras superpuestas (círculos, triángulos, cuadrados)', 'Lápices de colores'],
  ['Dibuja varias figuras que se crucen entre sí.', 'Pregunta: «¿cuántos triángulos hay?».', 'El niño repasa cada triángulo con un color para no contarlo dos veces.', 'Sigue con círculos y cuadrados.', 'Comprueben juntos el resultado.'],
  'Pocas figuras que apenas se toquen.', 'Figuras dentro de otras figuras y triángulos formados por líneas cruzadas.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(220, 45, 260, 220, '<circle cx="320" cy="150" r="60" fill="none" stroke="#2F2F3A" stroke-width="4"/><rect x="330" y="100" width="100" height="100" fill="none" stroke="#2F2F3A" stroke-width="4"/><path d="M270 230 L340 90 L410 230 Z" fill="none" stroke="#2F2F3A" stroke-width="4"/>' + f'<path d="M270 230 L340 90 L410 230 Z" fill="none" stroke="{c}" stroke-width="7" opacity=".6"/>'), texto(510, 120, '¿cuántos?', c, 18)])

A('Mira y dibuja de memoria', '6–12 años', '10 min', 'Avanzado',
  'Retener una imagen en la memoria visual y reproducirla en papel con sus detalles.',
  ['Tarjetas con dibujos simples (una casa con 2 ventanas, un sol con 5 rayos)', 'Papel y lápiz'],
  ['Muestra una tarjeta durante 10 segundos.', 'Guárdala.', 'El niño dibuja de memoria lo que vio.', 'Comparen el dibujo con la tarjeta: ¿qué recordó?, ¿qué faltó?', 'Prueben con dibujos de más detalles.'],
  'Dibujos de una sola figura y más tiempo para mirar.', 'Dibujos con varios elementos y su posición exacta.',
  'Ninguna en especial.',
  lambda c: [mesa(), carta(210, 70, 120, 150, '#fff', contenido=f'<circle cx="270" cy="145" r="28" fill="{COL["amarillo"]}"/>' + ''.join(cap(270 + 38 * math.cos(math.radians(a)), 145 + 38 * math.sin(math.radians(a)), 270 + 52 * math.cos(math.radians(a)), 145 + 52 * math.sin(math.radians(a)), 5, COL['amarillo']) for a in range(0, 360, 72))), hoja(370, 70, 130, 170, f'<circle cx="435" cy="150" r="26" fill="none" stroke="#2F2F3A" stroke-width="4"/>'), lapiz(470, 200, -40, 70), texto(350, 60, '10 s', c, 18)])

A('Gira la figura', '6–12 años', '10 min', 'Avanzado',
  'Entrenar la rotación mental: reconocer una figura aunque esté girada y distinguirla de su imagen en espejo.',
  ['Tarjetas con una figura asimétrica (una L, una bandera, una letra F)', 'Copias de la figura giradas y algunas en espejo'],
  ['Muestra la tarjeta modelo.', 'Pon al lado 4 tarjetas: algunas son la misma figura girada y otras están dadas vuelta como en un espejo.', 'El niño elige cuáles son iguales al modelo.', 'Si duda, que gire la tarjeta en la mano para comprobar.', 'Avancen a figuras más complejas y sin tocar las tarjetas.'],
  'Figuras giradas solo un cuarto de vuelta y que pueda girar las tarjetas.', 'Figuras de varias partes y responder solo mirando, contra reloj.',
  'Ninguna en especial.',
  lambda c: [mesa(140, 22, 420), carta(170, 90, 90, 110, '#fff', borde=c, contenido=f'<path d="M195 110 L215 110 L215 160 L240 160 L240 180 L195 180 Z" fill="{c}"/>'), ''.join(carta(285 + i * 80, 100, 70, 90, '#fff', contenido=f'<g transform="rotate({r} {320 + i * 80} 145) {"scale(-1 1) translate(" + str(-2 * (320 + i * 80)) + " 0)" if esp else ""}"><path d="M{305 + i * 80} 120 L{320 + i * 80} 120 L{320 + i * 80} 155 L{338 + i * 80} 155 L{338 + i * 80} 170 L{305 + i * 80} 170 Z" fill="{c}"/></g>') for i, (r, esp) in enumerate([(90, False), (0, True), (180, False), (270, True)])), f'<circle cx="320" cy="145" r="44" fill="none" stroke="{COL["verde"]}" stroke-width="4"/><circle cx="480" cy="145" r="44" fill="none" stroke="{COL["verde"]}" stroke-width="4"/>'])

A('Pegatinas en coordenadas', '7–12 años', '15 min', 'Avanzado',
  'Ubicar puntos en una cuadrícula usando letras y números, base de la lectura de mapas y gráficos.',
  ['Cuadrícula de 5×5 con letras arriba (A–E) y números al costado (1–5)', 'Pegatinas o lápices de colores'],
  ['Explica cómo se encuentra una casilla: primero la letra, luego el número.', 'Dicta una coordenada: «C3».', 'El niño pone una pegatina en esa casilla.', 'Dicta varias coordenadas que formen un dibujo.', 'Que el niño dicte coordenadas al adulto.'],
  'Cuadrícula de 3×3 con colores en lugar de letras.', 'Cuadrícula de 8×8 o batalla naval en papel.',
  'Ninguna en especial.',
  lambda c: [mesa(), tablero_cuadricula(260, 70, 5, 40, [(2, 2, c), (1, 2, c), (3, 2, c), (2, 1, c), (2, 3, c)]), ''.join(texto(280 + i * 40, 60, l, '#2F2F3A', 16) for i, l in enumerate('ABCDE')), ''.join(texto(245, 96 + i * 40, str(i + 1), '#2F2F3A', 16) for i in range(5)), texto(500, 160, 'C3', c, 26)])

A('Clasificar botones', '3–6 años', '10 min', 'Básico',
  'Separar objetos según su color y su tamaño, fortaleciendo la discriminación visual y la atención.',
  ['Botones grandes de varios colores y tamaños', 'Molde de magdalenas, cubetera o vasos'],
  ['Pon los botones mezclados en un recipiente.', 'Muestra cómo pones un botón rojo en el vaso rojo.', 'El niño clasifica todos los botones por color.', 'Vuelvan a mezclar y clasifiquen ahora por tamaño.', 'Cuenten cuántos hay en cada grupo.'],
  'Botones de dos colores muy diferentes.', 'Clasificar por dos criterios a la vez: «rojos y grandes».',
  'Botones grandes y supervisión constante: no apto para niños que se llevan objetos a la boca.',
  lambda c: [mesa(), ''.join(f'<circle cx="{230 + i * 80}" cy="100" r="30" fill="#fff" stroke="{col}" stroke-width="6"/>' for i, col in enumerate([COL['rojo'], COL['azul'], COL['verde'], COL['amarillo']])), ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle cx="{x - 3}" cy="{y}" r="2" fill="#fff"/><circle cx="{x + 3}" cy="{y}" r="2" fill="#fff"/>' for x, y, r, col in [(250, 200, 14, COL['rojo']), (300, 220, 10, COL['azul']), (350, 195, 16, COL['verde']), (400, 225, 12, COL['amarillo']), (230, 100, 12, COL['rojo']), (310, 100, 14, COL['azul'])]), brazo_mesa(470, 440, 210, c)])
