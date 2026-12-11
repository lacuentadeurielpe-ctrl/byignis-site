from ilus import *
ADULTO = '#9AA3AE'
AREA = dict(clave='ejecutivas', nombre='Funciones ejecutivas y atención', color='#546E8A', edades='4–12 años',
            desc='Juegos para entrenar las habilidades que organizan el pensamiento y la conducta: prestar atención, esperar, recordar instrucciones, planificar, cambiar de estrategia y terminar lo que se empieza.')
ACT = []
def A(t, edad, dur, nivel, obj, mat, pasos, facil, dificil, prec, il):
    ACT.append(dict(t=t, edad=edad, dur=dur, nivel=nivel, obj=obj, mat=mat, pasos=pasos, facil=facil, dificil=dificil, prec=prec, il=il))

A('Cabeza, hombros… ¡al revés!', '5–10 años', '5–10 min', 'Intermedio',
  'Entrenar el control inhibitorio: frenar la respuesta automática y hacer lo contrario a lo que se dice.',
  ['Ninguno'],
  ['Jueguen primero normal: cuando dices «cabeza», el niño se toca la cabeza; «pies», se toca los pies.', 'Ahora cambia la regla: si dices «cabeza», debe tocarse los pies, y al revés.', 'Empieza despacio y luego acelera.', 'Agrega «hombros» y «rodillas» como otra pareja invertida.', 'Celebra cuando logra frenarse a tiempo.'],
  'Solo una pareja invertida y a ritmo lento.', 'Dos parejas invertidas y ritmo rápido, o cambiar la regla en medio del juego.',
  'Espacio despejado para agacharse sin golpearse.',
  lambda c: [suelo(), figura(250, 272, 'cuclillas', 1, c, brazos=((80, 90), (90, 100))), texto(410, 90, '«¡cabeza!»', c, 24), flecha(400, 120, 330, 200, -30), figura(520, 272, 'brazos_arriba', -1, ADULTO, tipo='adulto', escala=.82)])

A('El color, no la palabra', '7–12 años', '10 min', 'Avanzado',
  'Practicar la atención selectiva y la inhibición diciendo el color de la tinta y no la palabra escrita.',
  ['Tarjetas con nombres de colores escritos en otro color (la palabra ROJO escrita en azul)'],
  ['Prepara 10–15 tarjetas con palabras de colores escritas en un color diferente.', 'Muestra primero tarjetas donde coinciden la palabra y el color.', 'Luego muestra las que no coinciden.', 'El niño debe decir el color de la tinta, no lo que dice la palabra.', 'Midan el tiempo y los errores, e intenten mejorar.'],
  'Usar dibujos de colores en vez de palabras, o pocas tarjetas.', 'Alternar la regla cada 5 tarjetas: palabra o color.',
  'Ninguna en especial.',
  lambda c: [mesa(), ''.join(carta(205 + i * 100, 90 + (i % 2) * 30, 90, 60, '#fff', rot=(-5, 4, -3)[i], contenido=texto(250 + i * 100, 130 + (i % 2) * 30, w, col, 22, 800)) for i, (w, col) in enumerate([('ROJO', COL['azul']), ('VERDE', COL['rojo']), ('AZUL', COL['amarillo'])])), texto(350, 250, '¿de qué color está escrito?', c, 18)])

A('Lista de compras de memoria', '6–12 años', '10 min', 'Intermedio',
  'Fortalecer la memoria de trabajo recordando y ejecutando una lista de objetos para buscar.',
  ['Objetos de la casa', 'Canasta'],
  ['Di una lista de 3 objetos que hay en la casa: «una cuchara, un calcetín y un libro».', 'El niño repite la lista en voz alta.', 'Va a buscarlos sin que repitas la lista.', 'Al volver, revisan juntos qué trajo.', 'Aumenta a 4, 5 o 6 objetos.'],
  'Dos objetos y permitir que te pregunte una vez.', 'Listas largas, o que traiga los objetos en el orden exacto.',
  'Objetos seguros. Que no suba a muebles para alcanzar cosas.',
  lambda c: [suelo(), figura(260, 272, 'caminar', 1, c, brazos=((100, 80), (70, 40))), cesta(300, 205, 70, 45), carta(420, 50, 130, 150, '#fff', contenido=''.join(f'<rect x="440" y="{78 + i * 34}" width="{90 - i * 15}" height="10" rx="5" fill="#C9CDD4"/><circle cx="433" cy="{83 + i * 34}" r="5" fill="{c}"/>' for i in range(4)))])

A('Agenda visual del día', '4–9 años', '15 min', 'Básico',
  'Anticipar y organizar las actividades del día con imágenes, favoreciendo la planificación y la calma.',
  ['Tiras de cartulina', 'Dibujos o fotos de las rutinas (desayunar, colegio, jugar, bañarse, dormir)', 'Cinta o velcro'],
  ['Dibujen juntos una tarjeta por cada actividad del día.', 'Ordénenlas en la tira, de la mañana a la noche.', 'Pega la tira en un lugar visible.', 'Al terminar cada actividad, el niño quita o marca su tarjeta.', 'Revisen juntos qué viene después.'],
  'Solo 3 tarjetas: ahora, después y al final.', 'Que el niño planifique la agenda del sábado y estime cuánto dura cada cosa.',
  'Ninguna en especial.',
  lambda c: [suelo(), f'<rect x="120" y="60" width="460" height="110" rx="10" fill="#fff" stroke="#C9CDD4" stroke-width="3"/>', ''.join(carta(135 + i * 88, 75, 76, 80, '#fff', borde=col, contenido=forma(f, 173 + i * 88, 115, 36, col)) for i, (f, col) in enumerate([('circulo', COL['amarillo']), ('cuadrado', COL['azul']), ('estrella', COL['verde']), ('corazon', COL['rosa']), ('circulo', COL['morado'])])), f'<path d="M148 140 l14 14 l26 -30" fill="none" stroke="{COL["verde"]}" stroke-width="7" stroke-linecap="round"/>', figura(620, 272, 'parado', -1, c, brazos=((60, 30), (-40, -60)))])

A('Trabajo y pausa con reloj de arena', '5–12 años', '15–20 min', 'Básico',
  'Sostener la atención en una tarea por un tiempo definido, con pausas programadas que ayudan a continuar.',
  ['Reloj de arena o temporizador visual', 'Tarea escolar o de mesa'],
  ['Elige una tarea y divídela en partes pequeñas.', 'Gira el reloj de arena: es tiempo de trabajar.', 'Cuando cae toda la arena, hagan una pausa corta de movimiento.', 'Vuelvan a girar el reloj para la siguiente parte.', 'Al final, revisen cuánto lograron.'],
  'Bloques de 2–3 minutos de trabajo.', 'Bloques de 10–15 minutos y que él mismo administre los tiempos.',
  'Pausas activas en un espacio seguro.',
  lambda c: [mesa(), hoja(220, 70, 170, 200, ''.join(f'<rect x="240" y="{100 + i * 30}" width="{120 - (i % 2) * 30}" height="8" rx="4" fill="#C9CDD4"/>' for i in range(5))), reloj_arena(460, 130, 1.2), brazo_mesa(330, 330, 200, c)])

A('Ordena la mochila de la escuela', '6–12 años', '10–15 min', 'Intermedio',
  'Planificar y organizar materiales con una lista de control, desarrollando autonomía y orden.',
  ['Mochila', 'Útiles escolares', 'Lista de control con dibujos o palabras'],
  ['Escriban juntos una lista de lo que necesita para el día siguiente.', 'Pon todos los útiles sobre la mesa.', 'El niño guarda uno por uno y marca cada uno en la lista.', 'Revisa que no falte nada mirando el horario.', 'Que lo haga cada noche como rutina.'],
  'Lista con dibujos y solo 3 o 4 objetos.', 'Organizar según el horario de cada día, sin ayuda.',
  'Mochila con peso adecuado: no más del 10 % del peso del niño.',
  lambda c: [mesa(), f'<rect x="210" y="70" width="140" height="170" rx="30" fill="{c}"/><rect x="230" y="150" width="100" height="70" rx="14" fill="#3E5269"/>', libro(380, 70, 90, 60, COL['rojo']), lapiz(390, 170, 0, 90), carta(380, 200, 100, 70, '#fff', contenido=''.join(f'<path d="M392 {218 + i * 16} l6 6 l10 -10" stroke="{COL["verde"]}" stroke-width="4" fill="none"/><rect x="415" y="{216 + i * 16}" width="50" height="6" rx="3" fill="#C9CDD4"/>' for i in range(3)))])

A('La torre de los tres palos', '7–12 años', '15 min', 'Avanzado',
  'Planificar varios movimientos por adelantado resolviendo el problema clásico de la torre.',
  ['3 vasos o platos de tamaños distintos (o 3 discos de cartón)', '3 lugares marcados en la mesa'],
  ['Apila los 3 discos en el primer lugar, el más grande abajo.', 'Explica las reglas: mover un disco por vez y nunca poner uno grande sobre uno pequeño.', 'El objetivo es llevar la torre completa al tercer lugar.', 'Que piense en voz alta antes de cada movimiento.', 'Cuenten los movimientos: el mínimo con 3 discos es 7.'],
  'Empezar con 2 discos.', 'Con 4 discos (mínimo 15 movimientos).',
  'Ninguna en especial.',
  lambda c: [mesa(140, 22, 420), ''.join(f'<rect x="{x - 4}" y="80" width="8" height="160" rx="4" fill="{MADERA}"/>' for x in (230, 350, 470)), f'<rect x="180" y="236" width="340" height="12" rx="5" fill="{MADERA}"/>', f'<rect x="185" y="210" width="90" height="26" rx="10" fill="{COL["rojo"]}"/><rect x="200" y="184" width="60" height="26" rx="10" fill="{COL["amarillo"]}"/><rect x="440" y="210" width="60" height="26" rx="10" fill="{COL["azul"]}"/>', flecha(250, 150, 440, 150, -50)])

A('Clasifica y cambia la regla', '4–10 años', '10 min', 'Intermedio',
  'Desarrollar la flexibilidad cognitiva clasificando tarjetas con una regla que cambia.',
  ['Tarjetas con figuras de 2 colores y 2 formas (por ejemplo, conejos y barcos rojos y azules)', '2 cajas o platos'],
  ['Explica la primera regla: «vamos a separar por color».', 'El niño clasifica 6–8 tarjetas.', 'Cambia la regla: «ahora separamos por forma».', 'Observa si logra cambiar o si sigue con la regla anterior.', 'Alterna las reglas varias veces.'],
  'Pocas tarjetas y repetir la nueva regla antes de cada tarjeta.', 'Agregar una tercera regla (tamaño) o cambiar sin avisar y que descubra la nueva.',
  'Ninguna en especial.',
  lambda c: [mesa(), plato(260, 200, 55), plato(440, 200, 55), carta(240, 180, 46, 46, '#fff', contenido=forma('estrella', 263, 203, 30, COL['rojo'])), carta(420, 180, 46, 46, '#fff', contenido=forma('circulo', 443, 203, 30, COL['azul'])), carta(320, 60, 60, 60, '#fff', borde=c, contenido=forma('estrella', 350, 90, 36, COL['azul'])), texto(350, 150, '¿color o forma?', c, 18)])

A('El juego del no', '5–10 años', '5–10 min', 'Intermedio',
  'Practicar el autocontrol verbal evitando decir «sí» o «no» al responder preguntas.',
  ['Ninguno'],
  ['Explica la regla: está prohibido decir «sí» o «no».', 'Haz preguntas rápidas: «¿te gusta el helado?».', 'Debe responder con otras palabras: «me encanta», «para nada».', 'Si dice «sí» o «no», cambien de turno.', 'Cuenten cuántas preguntas aguantó.'],
  'Prohibir solo la palabra «no».', 'Preguntas muy rápidas o prohibir también asentir con la cabeza.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(230, 272, 'sentado_piernas_cruzadas', 1, ADULTO, tipo='adulto'), figura(470, 272, 'sentado_piernas_cruzadas', -1, c), carta(290, 50, 120, 70, '#fff', contenido=texto(350, 95, 'SÍ  NO', COL['rojo'], 26, 800) + f'<line x1="305" y1="105" x2="395" y2="65" stroke="{COL["rojo"]}" stroke-width="6"/>')])

A('Sudoku de colores', '6–12 años', '15 min', 'Avanzado',
  'Aplicar reglas, razonar y planificar completando una cuadrícula sin repetir colores.',
  ['Cuadrícula de 4×4', 'Fichas o papelitos de 4 colores'],
  ['Explica la regla: en cada fila y en cada columna no puede repetirse un color.', 'Coloca algunas fichas de inicio.', 'El niño completa las casillas vacías pensando qué falta.', 'Si se equivoca, que revise fila por fila.', 'Cuando lo domine, usa menos fichas de inicio.'],
  'Cuadrícula de 3×3 con 3 colores y muchas pistas.', 'Usar números en vez de colores o agregar los recuadros de 2×2 como regla.',
  'Fichas grandes si hay niños pequeños cerca.',
  lambda c: [mesa(), tablero_cuadricula(250, 50, 4, 50, [(0, 0, COL['rojo']), (1, 0, COL['azul']), (2, 1, COL['rojo']), (3, 2, COL['verde']), (0, 3, COL['amarillo']), (1, 2, COL['amarillo']), (3, 0, COL['verde'])]), bloque(480, 120, 36, COL['azul']), brazo_mesa(500, 480, 170, c)])

A('Lista de tareas con check', '6–12 años', '10 min', 'Básico',
  'Dividir una tarea grande en pasos, seguir el orden y comprobar lo terminado.',
  ['Hoja o pizarra', 'Marcador', 'Una tarea concreta (ordenar el cuarto, preparar la ropa)'],
  ['Elijan una tarea grande.', 'Escriban o dibujen juntos los pasos, uno por renglón.', 'El niño hace el primer paso y lo marca con un check.', 'Sigue paso a paso hasta completar la lista.', 'Al final, revisen juntos y celebren.'],
  'Lista de 3 pasos con dibujos.', 'Que escriba él mismo la lista y estime el tiempo de cada paso.',
  'Ninguna en especial.',
  lambda c: [suelo(), f'<rect x="330" y="40" width="200" height="210" rx="10" fill="#fff" stroke="#C9CDD4" stroke-width="4"/>', ''.join(f'<rect x="350" y="{70 + i * 44}" width="26" height="26" rx="5" fill="none" stroke="{c}" stroke-width="4"/><rect x="390" y="{78 + i * 44}" width="{110 - i * 12}" height="10" rx="5" fill="#C9CDD4"/>' + (f'<path d="M354 {82 + i * 44} l8 8 l16 -18" stroke="{COL["verde"]}" stroke-width="5" fill="none" stroke-linecap="round"/>' if i < 2 else '') for i in range(4)), figura(240, 272, 'parado', 1, c, brazos=((60, 20), (-20, -40)))])

A('Picnic planificado', '7–12 años', '20–30 min', 'Avanzado',
  'Planificar un evento sencillo: decidir qué se necesita, en qué orden prepararlo y revisar el resultado.',
  ['Hoja y lápiz', 'Canasta o mochila', 'Comida y objetos para un picnic en casa o en el parque'],
  ['Pregunta: «¿qué necesitamos para un picnic?» y anoten las ideas.', 'Ordenen la lista: primero comprar o buscar, luego preparar, al final empacar.', 'El niño prepara y empaca con la lista.', 'Hagan el picnic.', 'Al volver, conversen: ¿qué faltó?, ¿qué sobró?, ¿qué cambiaría?'],
  'El adulto da la lista y el niño solo la sigue.', 'Planificar con presupuesto o para varios invitados.',
  'Supervisa el uso de cuchillos y la conservación de los alimentos.',
  lambda c: [suelo(), f'<path d="M180 272 L300 228 L560 228 L520 272 Z" fill="#F2B8C6"/>', cesta(300, 180, 100, 52), fruta('manzana', 440, 220), fruta('pan', 500, 228, .9), figura(230, 272, 'sentado_piernas_cruzadas', 1, c), carta(470, 40, 110, 110, '#fff', contenido=''.join(f'<rect x="485" y="{58 + i * 22}" width="{70 - i * 8}" height="8" rx="4" fill="#C9CDD4"/>' for i in range(4)))])

A('¿Cuánto dura un minuto?', '7–12 años', '10 min', 'Intermedio',
  'Desarrollar la noción del tiempo estimando duraciones y comprobándolas con un reloj.',
  ['Reloj o cronómetro'],
  ['Pide al niño que cierre los ojos y avise cuando crea que pasó un minuto.', 'Mira el reloj y dile cuánto pasó en realidad.', 'Estimen cuánto tardan en tareas reales: lavarse los dientes, vestirse.', 'Comprueben con el cronómetro.', 'Anoten las estimaciones y los tiempos reales.'],
  'Estimar 10 o 20 segundos contando en voz alta.', 'Estimar tareas más largas y planificar la mañana con esos tiempos.',
  'Ninguna en especial.',
  lambda c: [suelo(), f'<circle cx="430" cy="140" r="90" fill="#fff" stroke="{c}" stroke-width="8"/>', ''.join(cap(430 + 72 * math.cos(math.radians(a)), 140 + 72 * math.sin(math.radians(a)), 430 + 82 * math.cos(math.radians(a)), 140 + 82 * math.sin(math.radians(a)), 4, '#9AA3AE') for a in range(0, 360, 30)), cap(430, 140, 430, 72, 6, '#2F2F3A'), cap(430, 140, 480, 165, 6, COL['rojo']), figura(230, 272, 'parado', 1, c, expr='o')])

A('Tres en raya pensado', '5–10 años', '10–15 min', 'Intermedio',
  'Anticipar las jugadas del otro y planificar la propia en un juego de estrategia sencillo.',
  ['Papel y lápiz, o un tablero de 3×3 con tapitas'],
  ['Expliquen las reglas: gana quien pone tres fichas en línea.', 'Antes de cada jugada, el niño mira si el otro está por ganar.', 'Pregunta: «¿dónde tienes que jugar para que no gane?».', 'Jueguen varias partidas, alternando quién empieza.', 'Conversen sobre las jugadas que funcionaron.'],
  'Jugar con el adulto ayudando a ver las líneas.', 'Jugar en un tablero de 4×4 con cuatro en línea.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<g stroke="#2F2F3A" stroke-width="7" stroke-linecap="round"><line x1="305" y1="60" x2="305" y2="240"/><line x1="395" y1="60" x2="395" y2="240"/><line x1="245" y1="120" x2="455" y2="120"/><line x1="245" y1="180" x2="455" y2="180"/></g>', ''.join(f'<circle cx="{x}" cy="{y}" r="20" fill="none" stroke="{COL["azul"]}" stroke-width="7"/>' for x, y in [(275, 90), (350, 150)]), ''.join(f'<path d="M{x - 18} {y - 18} L{x + 18} {y + 18} M{x + 18} {y - 18} L{x - 18} {y + 18}" stroke="{COL["rojo"]}" stroke-width="7" stroke-linecap="round"/>' for x, y in [(425, 90), (275, 210)]), f'<circle cx="425" cy="210" r="22" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="6 5"/>'])

A('Escape room en casa', '7–12 años', '30 min', 'Avanzado',
  'Resolver pistas encadenadas que exigen planificar, recordar información y perseverar.',
  ['Papeles con pistas o acertijos', 'Caja con candado de números o un sobre cerrado', 'Premio pequeño'],
  ['Prepara 4 o 5 pistas: cada una lleva al lugar de la siguiente.', 'La última pista da el código del candado.', 'Explica la misión: encontrar el tesoro en 20 minutos.', 'El niño lee y resuelve cada pista.', 'Al abrir la caja, conversen sobre cómo lo resolvieron.'],
  'Pistas con dibujos y sin límite de tiempo.', 'Pistas con operaciones, códigos o mensajes cifrados.',
  'Pistas en lugares seguros: nada en alturas ni detrás de aparatos eléctricos.',
  lambda c: [suelo(), caja_carton(420, 190, 120, 82), f'<rect x="465" y="215" width="30" height="26" rx="4" fill="{COL["mostaza"]}"/><path d="M470 215 v-10 a10 10 0 0 1 20 0 v10" fill="none" stroke="#9AA3AE" stroke-width="5"/>', carta(220, 60, 90, 60, '#fff', rot=-8, contenido=texto(265, 100, '1 2 ?', c, 18)), carta(320, 40, 90, 60, '#fff', rot=6, contenido=texto(365, 80, '→ caja', c, 18)), figura(300, 272, 'caminar', 1, c)])

A('¿Qué harías si…?', '6–12 años', '10–15 min', 'Intermedio',
  'Pensar soluciones a problemas cotidianos, evaluar opciones y anticipar consecuencias.',
  ['Tarjetas con situaciones: «se te olvidó la tarea», «tu amigo no quiere jugar contigo», «se derramó el jugo»'],
  ['Lee una situación en voz alta.', 'El niño propone al menos dos soluciones.', 'Pregunta: «¿qué pasaría si haces eso?».', 'Elijan juntos la mejor opción.', 'Hagan una pequeña dramatización de la solución.'],
  'Situaciones muy simples con dos opciones para elegir.', 'Situaciones con varios problemas a la vez o que el niño invente situaciones.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(230, 272, 'parado', 1, c, brazos=((70, 30), (-60, -110)), expr='o'), ''.join(f'<circle cx="{300 + i * 26}" cy="{120 - i * 20}" r="{6 + i * 3}" fill="#E7EAEE"/>' for i in range(3)), f'<ellipse cx="450" cy="70" rx="120" ry="50" fill="#E7EAEE"/>', texto(450, 80, '¿opción 1 o 2?', c, 20)])

A('Ordena la historieta', '4–8 años', '10 min', 'Básico',
  'Organizar viñetas en secuencia lógica, comprendiendo el antes, el durante y el después.',
  ['Viñetas de una historieta recortadas, o 3–5 dibujos de una acción (plantar una semilla)'],
  ['Mezcla las viñetas sobre la mesa.', 'Pregunta: «¿qué pasó primero?».', 'El niño ordena las imágenes de izquierda a derecha.', 'Pide que cuente la historia en voz alta.', 'Pregunta qué pasaría después de la última viñeta.'],
  'Tres viñetas muy claras.', 'Cinco o seis viñetas, o historias con causa y consecuencia menos evidentes.',
  'Ninguna en especial.',
  lambda c: [mesa(140, 22, 420), ''.join(carta(165 + i * 128, 90, 115, 115, '#fff', contenido=texto(222 + i * 128, 112, str(i + 1), c, 18) + (f'<rect x="{195 + i * 128}" y="160" width="55" height="30" rx="4" fill="{MADERA}"/>' + (f'<rect x="{220 + i * 128}" y="{150 - i * 20}" width="5" height="{10 + i * 20}" fill="{COL["verde"]}"/>' if i else '') + (f'<circle cx="{222 + i * 128}" cy="120" r="14" fill="{COL["rojo"]}"/>' if i == 2 else ''))) for i in range(3))])

A('Doble tarea: camina y cuenta', '6–12 años', '10 min', 'Intermedio',
  'Coordinar una tarea motora y una mental a la vez, mejorando la atención dividida.',
  ['Línea de cinta en el piso', 'Pelota (opcional)'],
  ['El niño camina sobre la línea.', 'Mientras camina, cuenta de 2 en 2.', 'Luego camina diciendo nombres de animales sin repetir.', 'Agrega botar una pelota mientras cuenta.', 'Observa qué tarea se le dificulta más.'],
  'Caminar libre contando de 1 en 1.', 'Contar hacia atrás de 3 en 3 o saltar mientras dice el abecedario.',
  'Espacio despejado y piso antideslizante.',
  lambda c: [suelo(), cap(120, 266, 600, 266, 8, COL['amarillo']), figura(330, 262, 'caminar', 1, c), texto(440, 90, '2, 4, 6…', c, 24)])

A('Escucha la palabra clave', '4–10 años', '10 min', 'Básico',
  'Mantener la atención auditiva durante un cuento y reaccionar solo ante una palabra concreta.',
  ['Un cuento corto'],
  ['Elige una palabra que se repita en el cuento, por ejemplo «lobo».', 'Explica: cada vez que escuches «lobo», aplaudes.', 'Lee el cuento a velocidad normal.', 'Observa si aplaude en el momento justo.', 'Cambia la palabra o agrega una segunda con otra acción.'],
  'Una palabra muy repetida y lectura lenta.', 'Dos palabras con acciones diferentes o palabras parecidas para confundir.',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(220, 272, 'sentado_silla', 1, ADULTO, tipo='adulto', brazos=((30, -10), (20, -20))), silla(220, 272), libro(270, 140, 60, 44, COL['rojo']), figura(470, 272, 'sentado_piernas_cruzadas', -1, c, brazos=((-60, -90), (-120, -90))), texto(420, 90, '¡lobo!', c, 24)])

A('Memoria de secuencias de colores', '5–10 años', '10 min', 'Intermedio',
  'Recordar y reproducir secuencias cada vez más largas, entrenando la memoria de trabajo.',
  ['4 vasos o tapas de colores distintos'],
  ['Coloca los 4 vasos en fila.', 'Toca dos vasos en un orden: «rojo, azul».', 'El niño repite la secuencia tocándolos.', 'Si acierta, agrega un color más a la secuencia.', 'Cambien de rol: el niño crea la secuencia.'],
  'Secuencias de 2 que no aumentan tan rápido.', 'Que repita la secuencia al revés.',
  'Ninguna en especial.',
  lambda c: [mesa(), ''.join(vaso_arriba(240 + i * 75, 150, 28, col) for i, col in enumerate([COL['rojo'], COL['azul'], COL['verde'], COL['amarillo']])), texto(350, 85, 'rojo · azul · verde', c, 18), brazo_mesa(330, 315, 165, c)])

A('Construye con un plano', '6–12 años', '20 min', 'Avanzado',
  'Planificar y ejecutar una construcción siguiendo un plano dibujado, revisando paso a paso.',
  ['Bloques o piezas de construcción', 'Dibujo del plano (vista frontal)'],
  ['Dibuja una construcción sencilla vista de frente.', 'El niño cuenta qué piezas necesita antes de empezar.', 'Construye mirando el plano.', 'Al terminar, compara el plano con su construcción.', 'Que dibuje su propio plano y el adulto lo construya.'],
  'Planos de 4–5 piezas y con los colores marcados.', 'Planos con vista de frente y de costado, o construir de memoria.',
  'Piezas de tamaño seguro para la edad.',
  lambda c: [mesa(140, 22, 420), hoja(170, 60, 150, 190, bloque(205, 180, 40, COL['azul']) + bloque(245, 180, 40, COL['azul']) + bloque(225, 140, 40, COL['rojo']) + forma('triangulo', 245, 115, 40, COL['amarillo'])), bloque(380, 190, 50, COL['azul']), bloque(430, 190, 50, COL['azul']), bloque(405, 140, 50, COL['rojo']), brazo_mesa(520, 500, 110, c)])

A('Meta de la semana', '8–12 años', '10 min por día', 'Intermedio',
  'Fijar una meta concreta, planificar los pasos y evaluar el propio avance a lo largo de la semana.',
  ['Hoja con una tabla de 7 días', 'Pegatinas o marcador'],
  ['Elijan una meta pequeña y concreta: «leer 10 minutos cada día».', 'Escriban la meta arriba de la tabla.', 'Cada día, el niño marca si lo logró.', 'A mitad de semana, revisen: ¿qué ayuda?, ¿qué estorba?', 'Al final de la semana, celebren el esfuerzo y elijan la próxima meta.'],
  'Una meta para 3 días con ayuda del adulto.', 'Dos metas a la vez y que el niño proponga sus propias estrategias.',
  'Ninguna en especial.',
  lambda c: [suelo(), f'<rect x="200" y="40" width="300" height="200" rx="10" fill="#fff" stroke="#C9CDD4" stroke-width="4"/>', texto(350, 78, 'MI META', c, 22, 800), ''.join(f'<rect x="{220 + i * 38}" y="110" width="32" height="32" rx="6" fill="none" stroke="#C9CDD4" stroke-width="3"/>' + (forma('estrella', 236 + i * 38, 126, 24, COL['amarillo']) if i < 4 else '') for i in range(7)), ''.join(texto(236 + i * 38, 165, d, '#9AA3AE', 14) for i, d in enumerate('LMMJVSD'))])

A('Detective de instrucciones escritas', '6–12 años', '15 min', 'Intermedio',
  'Leer, recordar y seguir instrucciones escritas de varios pasos de forma ordenada.',
  ['Tarjetas con instrucciones escritas de 2–4 pasos', 'Objetos de la casa'],
  ['Escribe tarjetas como: «toma un libro azul, ponlo bajo la mesa y siéntate encima de un cojín».', 'El niño lee la tarjeta una sola vez.', 'Guarda la tarjeta y realiza todos los pasos en orden.', 'Revisen juntos si siguió el orden correcto.', 'Que escriba una tarjeta para el adulto.'],
  'Instrucciones de 2 pasos y que pueda volver a leer la tarjeta.', 'Instrucciones de 4–5 pasos con condiciones: «si es rojo, ponlo…».',
  'Instrucciones seguras: nada de subirse a muebles.',
  lambda c: [suelo(), carta(360, 40, 200, 120, '#fff', contenido=''.join(f'<rect x="380" y="{62 + i * 26}" width="{150 - i * 20}" height="10" rx="5" fill="#C9CDD4"/><circle cx="372" cy="{67 + i * 26}" r="5" fill="{c}"/>' for i in range(4))), figura(260, 272, 'parado', 1, c, brazos=((60, 30), (-30, -60))), mesa_lado(380, 272, 160), libro(430, 170, 60, 30, COL['azul'])])

A('Categorías al ritmo', '6–12 años', '10 min', 'Intermedio',
  'Buscar palabras de una categoría con rapidez, ejercitando la flexibilidad y la fluidez del pensamiento.',
  ['Ninguno (opcional: un tambor o aplausos para marcar el ritmo)'],
  ['Elijan una categoría: frutas, animales, cosas de la cocina.', 'Marquen un ritmo con palmas: dos palmas en las piernas, dos aplausos.', 'En cada aplauso, uno dice una palabra de la categoría.', 'Si alguien repite o se queda en blanco, cambien de categoría.', 'Al final, cuenten cuántas palabras dijeron entre todos.'],
  'Sin ritmo y con categorías amplias.', 'Categorías difíciles o con letra inicial: «animales con P».',
  'Ninguna en especial.',
  lambda c: [suelo(), figura(230, 272, 'sentado_piernas_cruzadas', 1, c, brazos=((-40, -70), (-60, -110))), figura(470, 272, 'sentado_piernas_cruzadas', -1, ADULTO, tipo='adulto', brazos=((-40, -70), (-60, -110))), texto(350, 90, 'manzana… pera…', c, 20)])

A('Termina lo que empiezas', '5–10 años', '15 min', 'Básico',
  'Desarrollar la persistencia completando una tarea hasta el final con ayudas visuales de avance.',
  ['Una tarea con partes contables (un rompecabezas, ordenar 10 juguetes, una página de ejercicios)', 'Barra de progreso dibujada'],
  ['Elijan una tarea que pueda completarse en 10–15 minutos.', 'Dibuja una barra dividida en partes.', 'Cada vez que termina una parte, pinta un tramo de la barra.', 'Si quiere abandonar, muestra cuánto falta y ofrece una pausa corta.', 'Celebren cuando la barra esté llena.'],
  'Tareas de 5 minutos con 3 partes.', 'Tareas más largas y que él mismo divida en partes.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<rect x="200" y="70" width="300" height="50" rx="25" fill="#fff" stroke="#C9CDD4" stroke-width="4"/><rect x="206" y="76" width="190" height="38" rx="19" fill="{COL["verde"]}"/>', ''.join(f'<line x1="{260 + i * 60}" y1="72" x2="{260 + i * 60}" y2="118" stroke="#C9CDD4" stroke-width="3"/>' for i in range(4)), ''.join(carta(220 + i * 70, 160, 60, 60, '#fff', contenido=forma('cuadrado', 250 + i * 70, 190, 30, PAL[i])) for i in range(4))])

A('Semáforo de las decisiones', '6–12 años', '10 min', 'Intermedio',
  'Aprender a frenar antes de actuar, pensar opciones y luego elegir, usando un semáforo como guía.',
  ['Semáforo dibujado en cartulina'],
  ['Explica el semáforo: rojo es parar, amarillo es pensar, verde es actuar.', 'Plantea una situación: «quieres el juguete que tiene tu hermano».', 'En rojo, el niño respira y se detiene.', 'En amarillo, dice dos opciones posibles.', 'En verde, elige una y la representan juntos.'],
  'Usar solo rojo (parar) y verde (actuar) con ejemplos simples.', 'Aplicarlo en situaciones reales del día y conversarlo por la noche.',
  'Ninguna en especial.',
  lambda c: [suelo(), semaforo(470, 150, 1.2), texto(560, 95, 'paro', COL['rojo'], 18, 700, 'start'), texto(560, 150, 'pienso', COL['mostaza'], 18, 700, 'start'), texto(560, 205, 'actúo', COL['verde'], 18, 700, 'start'), figura(270, 272, 'parado', 1, c, brazos=((60, 30), (-10, -60)), expr='o')])

A('Busca 3 cosas en 1 minuto', '5–10 años', '10 min', 'Básico',
  'Organizar la búsqueda bajo presión de tiempo, combinando atención, memoria y rapidez de decisión.',
  ['Temporizador', 'Canasta'],
  ['Di una consigna con tres cosas: «algo blando, algo azul y algo que suene».', 'Pon el temporizador en 1 minuto.', 'El niño busca y trae los tres objetos.', 'Revisen si cumplen la consigna.', 'Cambien las consignas cada ronda.'],
  'Dos cosas y 2 minutos.', 'Cuatro consignas o cosas que cumplan dos condiciones: «azul y blando».',
  'Que no corra en espacios con obstáculos ni suba a muebles.',
  lambda c: [suelo(), reloj_arena(150, 150, 1.1), figura(330, 272, 'correr', 1, c), cesta(430, 220, 90, 52), pelota(460, 210, 16, COL['azul']), f'<rect x="480" y="198" width="30" height="24" rx="10" fill="{COL["rosa"]}"/>'])

A('Diario de lo que logré', '8–12 años', '10 min', 'Intermedio',
  'Reflexionar sobre el propio desempeño, reconocer avances y planificar mejoras (metacognición).',
  ['Cuaderno', 'Lápices'],
  ['Al final del día, el niño escribe o dibuja una cosa que hizo bien.', 'Anota una cosa que le costó.', 'Escribe qué podría hacer distinto mañana.', 'Lean juntos el diario una vez por semana.', 'Busquen patrones: ¿qué estrategias le funcionan?'],
  'Solo dibujar lo que hizo bien, con ayuda del adulto.', 'Que lo haga solo y se ponga una puntuación del 1 al 5.',
  'Ninguna en especial.',
  lambda c: [mesa(), f'<rect x="220" y="60" width="260" height="190" rx="8" fill="#fff" stroke="#DDDDDD" stroke-width="3"/><line x1="350" y1="60" x2="350" y2="250" stroke="#DDDDDD" stroke-width="3"/>', forma('estrella', 285, 120, 60, COL['amarillo']), ''.join(f'<rect x="370" y="{90 + i * 28}" width="{90 - (i % 2) * 20}" height="8" rx="4" fill="#C9CDD4"/>' for i in range(5)), lapiz(440, 220, -40, 80, COL['azul'])])

A('El regalo que espera', '4–9 años', '10 min', 'Intermedio',
  'Practicar la espera y el autocontrol usando estrategias para no abrir un regalo antes de tiempo.',
  ['Un regalo pequeño envuelto o una golosina en un recipiente', 'Reloj de arena o temporizador'],
  ['Muestra el regalo y explica: «si esperas hasta que caiga toda la arena, lo abrimos y te doy uno más».', 'Pon el reloj de arena a la vista.', 'Sugiere estrategias para esperar: cantar, mirar para otro lado, contar.', 'Quédate cerca, sin presionar.', 'Al terminar el tiempo, celebren la espera y abran el regalo.'],
  'Esperas de 1 minuto con el adulto cantando juntos.', 'Esperas de 5–10 minutos mientras hace otra tarea.',
  'Que la espera sea alcanzable: el objetivo es que logre esperar, no que fracase.',
  lambda c: [mesa(), f'<rect x="250" y="110" width="110" height="90" rx="8" fill="{COL["rosa"]}"/><rect x="298" y="110" width="14" height="90" fill="{COL["amarillo"]}"/><rect x="250" y="148" width="110" height="14" fill="{COL["amarillo"]}"/><path d="M305 110 q-30 -30 -40 -5 M305 110 q30 -30 40 -5" stroke="{COL["amarillo"]}" stroke-width="8" fill="none"/>', reloj_arena(440, 150, 1.1)])

A('Revisa tu propio trabajo', '7–12 años', '10 min', 'Intermedio',
  'Desarrollar el hábito de autorrevisión: buscar y corregir los propios errores antes de entregar.',
  ['Una tarea terminada (dibujo, cuentas, texto corto)', 'Lápiz de color para corregir', 'Lista de revisión de 3 puntos'],
  ['Al terminar una tarea, no la entregues de inmediato.', 'Lean juntos la lista de revisión: «¿está completo?, ¿se entiende?, ¿revisé los resultados?».', 'El niño revisa su trabajo con el lápiz de color.', 'Marca lo que corrigió.', 'Celebra los errores encontrados: significan que revisó bien.'],
  'Revisar un solo punto con ayuda.', 'Que cree su propia lista de revisión según la materia.',
  'Ninguna en especial.',
  lambda c: [mesa(), hoja(220, 50, 230, 220, ''.join(f'<rect x="245" y="{80 + i * 34}" width="{150 - (i % 3) * 25}" height="9" rx="4" fill="#C9CDD4"/>' for i in range(5)) + f'<circle cx="320" cy="152" r="26" fill="none" stroke="{COL["rojo"]}" stroke-width="4"/><path d="M410 85 l10 10 l20 -22" stroke="{COL["verde"]}" stroke-width="6" fill="none" stroke-linecap="round"/>'), lapiz(440, 200, -40, 80, COL['rojo'])])
