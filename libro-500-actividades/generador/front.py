"""Portada, páginas iniciales, índice y separadores en el estilo del original."""
from libro import e, pie, tinte, INK, TXT

AREAS_ORIG = [
    ('Integración sensorial', '#7B5EA7', 1, 50), ('Procesamiento táctil', '#D9577A', 51, 35),
    ('Propiocepción y equilibrio', '#3A7CC3', 86, 35), ('Praxis y planificación motora', '#2A9D8F', 121, 35),
    ('Coordinación motora fina', '#E07A3F', 156, 45), ('Grafomotricidad', '#C99A1E', 201, 35),
    ('Actividades de la vida diaria', '#4E9F3D', 236, 35), ('Juego terapéutico', '#E05A47', 271, 30)]

CSS_FRONT = f"""
.portada {{ background: #FBF7F0; padding: 42pt 45.35pt }}
.marca {{ font-weight: 700; font-size: 17pt; color: {INK}; letter-spacing: -.2pt }}
.kick2 {{ font-weight: 700; font-size: 10pt; letter-spacing: 3pt; color: #7B5EA7 }}
.ptit {{ font-size: 37pt; line-height: 41pt; font-weight: 700; color: {INK}; margin-top: 10pt; letter-spacing: -.4pt }}
.psub {{ font-size: 12.2pt; line-height: 17.5pt; color: #555555; margin-top: 12pt; max-width: 400pt }}
.plista {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 26pt; row-gap: 6.6pt; margin-top: 26pt }}
.plista div {{ display: flex; align-items: center; font-size: 9.5pt; color: {TXT} }}
.plista i {{ width: 15pt; height: 15pt; border-radius: 4pt; margin-right: 9pt; flex: none }}
.plista span {{ margin-left: auto; color: #888888; font-size: 8.8pt }}
.plista em {{ font-style: normal; font-size: 6.8pt; font-weight: 700; color: #fff; padding: 1pt 5pt; border-radius: 6pt; margin-left: 6pt; background: #7B5EA7 }}
.badge {{ display: inline-block; background: #7B5EA7; color: #fff; font-weight: 700; font-size: 10pt; padding: 5pt 13pt; border-radius: 14pt; margin-top: 18pt }}
.legal {{ position: absolute; left: 45.35pt; right: 45.35pt; bottom: 44pt; border-top: 1pt solid #E3DCD2; padding-top: 9pt; font-size: 7.6pt; line-height: 11pt; color: #888888 }}
h1.ptx {{ font-size: 24pt; line-height: 30pt; font-weight: 700; color: {INK}; margin-bottom: 12pt }}
h3.sub {{ font-size: 12.2pt; font-weight: 700; color: #7B5EA7; margin: 15pt 0 5pt }}
.txt p {{ font-size: 9.8pt; line-height: 15pt }}
.txt ul {{ margin-left: 15pt; font-size: 9.8pt; line-height: 15pt }}
.aviso {{ background: #FFF4E5; border-left: 3.4pt solid #F0A030; border-radius: 7pt; padding: 11pt 14pt; margin-top: 16pt; font-size: 10.4pt; line-height: 15.5pt }}
.nv {{ display: grid; grid-template-columns: 1fr 1fr; gap: 9pt; margin-top: 10pt }}
.nv div {{ border-radius: 8pt; padding: 9pt 11pt 10pt; font-size: 8.8pt; line-height: 12.6pt }}
.nv b {{ display: block; font-size: 10.4pt; line-height: 13pt; margin-bottom: 3pt }}
.nv small {{ display: block; font-weight: 700; font-size: 7.8pt; letter-spacing: .6pt; margin-bottom: 4pt }}
table.g {{ width: 100%; border-collapse: collapse; font-size: 8.7pt; line-height: 12pt; margin-top: 6pt }}
table.g th {{ background: #7B5EA7; color: #fff; text-align: left; padding: 5pt 7pt; font-weight: 700 }}
table.g td {{ border-bottom: .8pt solid #E3DCD2; padding: 5.2pt 7pt; vertical-align: top }}
table.g td:first-child {{ font-weight: 700; width: 34% }}
.n3 {{ color: #888888; font-weight: 600 }}
/* índice */
.idx {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 23pt; margin-top: 4pt }}
.col {{ display: flex; flex-direction: column }}
.ah {{ color: #fff; font-weight: 700; font-size: 9.4pt; border-radius: 6pt; padding: 3.2pt 8.5pt; margin: 8pt 0 3pt; display: flex; justify-content: space-between; align-items: center }}
.ah:first-child {{ margin-top: 0 }}
.ah em {{ font-style: normal; font-size: 6.8pt; background: rgba(255,255,255,.25); padding: 0 5pt; border-radius: 5pt }}
.it {{ display: flex; font-size: 8.3pt; line-height: 10.9pt; color: {TXT} }}
.it span {{ width: 28pt; color: #888888; flex: none }}
/* separadores */
.sep {{ padding: 0 45.35pt; color: #fff }}
.sep .k {{ position: absolute; top: 320pt; left: 45.35pt; font-weight: 700; font-size: 12.4pt; letter-spacing: 4pt; color: rgba(255,255,255,.82) }}
.sep h1 {{ position: absolute; top: 340pt; left: 45.35pt; right: 45.35pt; font-size: 39pt; line-height: 50pt; font-weight: 700; letter-spacing: -.4pt }}
.sep p {{ position: absolute; top: 404pt; left: 45.35pt; width: 420pt; font-size: 12.8pt; line-height: 20.25pt; color: rgba(255,255,255,.95) }}
.sep .pl {{ position: absolute; left: 45.35pt; background: rgba(255,255,255,.22); border-radius: 14pt; padding: 7pt 14.2pt; font-weight: 700; font-size: 10.4pt }}
.sep .nuevo {{ position: absolute; top: 290pt; left: 45.35pt; background: #fff; border-radius: 10pt; padding: 3pt 10pt; font-weight: 700; font-size: 8.4pt; letter-spacing: 1.5pt }}
.sep .by {{ position: absolute; left: 45.35pt; top: 786pt; font-weight: 700; font-size: 11.6pt }}
"""

def portada(areas):
    filas = []
    izq, der = areas[:7], areas[7:]
    for a, b in zip(izq, der):
        for ar in (a, b):
            nuevo = ''
            filas.append(f'<div><i style="background:{ar["color"]}"></i>{e(ar["nombre"])}{nuevo}<span>{ar["cant"]}</span></div>')
    return f'''<section class="pag portada"><div class="marca">Byignis</div>
<div style="position:absolute;top:212pt;left:45.35pt;right:45.35pt">
<div class="kick2">MATERIAL PRÁCTICO PARA TERAPIA Y CASA</div>
<div class="ptit">500 Actividades de<br>Terapia Ocupacional<br>Infantil</div>
<div class="psub">Ejercicios sensoriales, motores, cognitivos, emocionales y de autonomía explicados paso a paso, con materiales sencillos, para niños de 0 a 12 años.</div>
<div class="badge">Edición ampliada · 200 actividades nuevas en 6 áreas nuevas</div>
<div class="plista">{"".join(filas)}</div></div>
<div class="legal">© Byignis. Material educativo de apoyo. No reemplaza la evaluación ni el tratamiento de un terapeuta ocupacional. Realiza siempre las actividades con supervisión de un adulto y adáptalas a cada niño.</div></section>'''

def como_usar():
    return f'''<section class="pag txt" style="padding-top:42pt"><h1 class="ptx">Cómo usar este material</h1>
<p>Este material reúne 500 actividades organizadas en 14 áreas del desarrollo. Cada tarjeta explica qué se trabaja, qué se necesita y cómo hacerlo, con una versión más fácil y otra más difícil para adaptarla a cada niño.</p>
<h3 class="sub">Cómo está organizado</h3>
<ul><li><b>Parte 1 · Actividades 001 a 300:</b> las 8 áreas clásicas de la terapia ocupacional infantil (integración sensorial, procesamiento táctil, propiocepción y equilibrio, praxis, motricidad fina, grafomotricidad, vida diaria y juego terapéutico).</li>
<li><b>Parte 2 · Actividades 301 a 500:</b> 6 áreas nuevas que completan el material: estimulación temprana (0–2 años), percepción visual, funciones ejecutivas y atención, autorregulación y emociones, coordinación bimanual y fuerza de manos, y alimentación y motricidad oral.</li></ul>
<h3 class="sub">Cada tarjeta incluye</h3>
<ul><li><b>Edad, duración y nivel</b>: orientativos; lo más importante es el nivel real de cada niño.</li><li><b>Objetivo</b>: qué habilidad se trabaja.</li><li><b>Materiales</b>: casi siempre objetos baratos o de la casa.</li><li><b>Paso a paso</b>: instrucciones claras para hacerla.</li><li><b>Más fácil / más difícil</b>: para ajustar la actividad según cómo responda el niño.</li><li><b>Precaución</b>: cuidados de seguridad.</li></ul>
<h3 class="sub">Consejos para obtener mejores resultados</h3>
<ul><li>Elige 2 o 3 actividades por sesión y repítelas varios días: la repetición consolida el aprendizaje.</li><li>Empieza por la versión fácil. El niño debe sentir que puede lograrlo.</li><li>Combina áreas: por ejemplo, una actividad de movimiento antes de una de mesa ayuda a la atención.</li><li>Usa la guía por objetivos de las páginas siguientes para elegir por dónde empezar.</li><li>Observa cómo responde el niño y anota lo que le funciona. Celebra el esfuerzo, no solo el resultado.</li><li>Si el niño muestra malestar, rechazo o miedo, detente y prueba otro día con una versión más suave.</li></ul>
<h3 class="sub">Para profesionales</h3>
<p>Las tarjetas pueden imprimirse y usarse en sesión o entregarse a las familias como tarea para casa. Selecciona y adapta las actividades según la evaluación y los objetivos de cada niño.</p>
<div class="aviso"><b>Importante:</b> este material es de apoyo y no reemplaza la evaluación ni el tratamiento de un terapeuta ocupacional. Todas las actividades deben realizarse con supervisión de un adulto. Si el niño tiene una condición médica (epilepsia, problemas cardíacos, de columna o articulaciones, dificultades para tragar, entre otras), consulta con su equipo de salud antes de realizarlas.</div>
{pie(None)}</section>'''

def novedades(nuevas):
    por_que = {
        'temprana': 'Los bebés tenían muy pocas actividades. Ahora el libro acompaña de verdad desde los 0 meses: mirar, agarrar, sentarse, gatear y dar los primeros pasos.',
        'visual': 'Mirar bien no es solo ver: discriminar, recordar y ubicar lo que se ve es la base de la lectura, la escritura y las matemáticas.',
        'ejecutivas': 'Atención, memoria de trabajo, planificación y autocontrol. Pensada sobre todo para niños de 6 a 12 años, con más actividades de nivel intermedio y avanzado.',
        'emociones': 'Estrategias concretas para reconocer lo que se siente, calmarse, esperar y tolerar la frustración, en casa y en la escuela.',
        'bimanual': 'Que las dos manos trabajen en equipo y ganen fuerza: la base para recortar, escribir, vestirse y usar herramientas.',
        'alimentacion': 'Labios, lengua y mejillas más fuertes, y una forma tranquila de acercarse a alimentos nuevos, sin presión.'}
    cajas = ''.join(f'''<div style="background:{tinte(a['color'], .09)}"><small style="color:{a['color']}">ÁREA {a['num']} · {a['ini']:03d}–{a['ini'] + a['cant'] - 1:03d} · {a['cant']} ACTIVIDADES · {e(a['edades'].upper())}</small><b style="color:{a['color']}">{e(a['nombre'])}</b>{e(por_que[a['clave']])}</div>''' for a in nuevas)
    return f'''<section class="pag txt" style="padding-top:42pt"><h1 class="ptx">Qué hay de nuevo en esta edición</h1>
<p>Analizamos las 300 actividades originales para encontrar lo que faltaba. Descubrimos que casi no había actividades para bebés de 0 a 2 años, que había muy pocas propuestas de nivel avanzado para niños de 8 a 12 años, y que áreas importantes de la terapia ocupacional no estaban: la percepción visual, las funciones ejecutivas, la regulación emocional, la coordinación de las dos manos y la alimentación.</p>
<p style="margin-top:6pt">Por eso esta edición suma <b>200 actividades nuevas organizadas en 6 áreas</b>, con el mismo formato de siempre: objetivo, materiales caseros, paso a paso, versiones más fácil y más difícil, y precauciones.</p>
<div class="nv">{cajas}</div>
<h3 class="sub" style="margin-top:16pt">Antes y ahora</h3>
<table class="g"><tr><th>En el libro</th><th>Edición anterior</th><th>Esta edición</th></tr>
<tr><td>Actividades</td><td>300</td><td><b>500</b></td></tr>
<tr><td>Áreas del desarrollo</td><td>8</td><td><b>14</b></td></tr>
<tr><td>Actividades que empiezan antes de los 2 años</td><td>21</td><td><b>62</b></td></tr>
<tr><td>Actividades pensadas hasta los 12 años</td><td>31</td><td><b>85</b></td></tr>
<tr><td>Actividades de nivel avanzado</td><td>8</td><td><b>27</b></td></tr></table>
<p style="margin-top:8pt;font-size:9pt;color:#666">Las 300 actividades originales se mantienen igual, con su numeración de siempre (001 a 300). Las nuevas continúan desde la 301.</p>
{pie(None)}</section>'''

def guia(numero_de):
    def refs(titulos):
        return ', '.join(f'<span class="n3">{numero_de(t):03d}</span> {e(t)}' for t in titulos)
    filas = [
        ('Le cuesta agarrar el lápiz o se cansa al escribir', ['Pinzas y pompones', 'El cocodrilo agarra el lápiz', 'Clavar en la plastilina', 'Cadena de clips']),
        ('Se distrae y no termina las tareas', ['Trabajo y pausa con reloj de arena', 'Termina lo que empiezas', 'Cojín inestable para la tarea', 'Escucha la palabra clave']),
        ('Se enoja o se frustra con facilidad', ['Termómetro de las emociones', 'El semáforo para resolver problemas', 'Saber perder', 'Botella de la calma']),
        ('Busca movimiento todo el tiempo', ['Empujar la pared', 'Mudanza de libros', 'Remolcar el barco', 'Sacudir el cuerpo']),
        ('Necesita ayuda para vestirse o asearse', ['Ponerse los calcetines', 'Abrochar botones grandes', 'Rutina visual de la mañana', 'Saca el brazo']),
        ('Come muy pocos alimentos', ['La escalera del explorador', 'Plato puente', 'Arcoíris en el plato', 'Postura para comer']),
        ('Confunde letras o se pierde al copiar', ['Letras escondidas', 'Copiar el mosaico', 'Caminos enredados', 'Copiar de la pizarra']),
        ('Se tropieza o se cae a menudo', ['Caminar sobre la línea', 'Piedras del río', 'Circuito de cojines', 'Doble tarea: camina y cuenta']),
        ('Le molestan algunas texturas', ['Bolsa misteriosa', 'Tesoros en el arroz', 'Tablero de texturas', 'Masaje de cara antes de comer']),
        ('Bebé de 0 a 12 meses', ['Tiempo boca abajo', 'Agarrar el aro', 'Sentado con apoyo', 'Gatear hacia el juguete']),
        ('Niño de 1 a 2 años', ['Meter en la caja', 'Torre de dos vasos', 'Primeros pasos con la caja', '¿Dónde está tu nariz?']),
        ('Niño de 9 a 12 años', ['Tangram', 'Escape room en casa', 'Plan de calma personal', 'Pulsera de nudos']),
    ]
    tr = ''.join(f'<tr><td>{e(o)}</td><td>{refs(ts)}</td></tr>' for o, ts in filas)
    return f'''<section class="pag txt" style="padding-top:42pt"><h1 class="ptx">Por dónde empezar: guía por objetivos</h1>
<p>¿No sabes qué actividad elegir? Busca la situación que más se parece a la de tu niño y empieza por estas actividades. El número te lleva directo a la tarjeta.</p>
<table class="g"><tr><th>Si el niño…</th><th>Prueba con estas actividades</th></tr>{tr}</table>
<div class="aviso" style="font-size:9.4pt;line-height:14pt">Esta guía es orientativa y no sirve para diagnosticar. Si alguna de estas situaciones te preocupa o se mantiene en el tiempo, consulta con un pediatra o un terapeuta ocupacional.</div>
{pie(None)}</section>'''

def indice(areas, entradas, alto_max=744):
    """entradas: lista de (n, titulo, area). Reparte en 2 columnas por página."""
    bloques = []
    for ar in areas:
        bloques.append(('h', ar))
        for n, t, a in entradas:
            if a is ar: bloques.append(('i', (n, t)))
    paginas, cols, col, alto = [], [], [], 0
    top = 92  # espacio del título
    for k, (tipo, val) in enumerate(bloques):
        h = 25.5 if tipo == 'h' else 10.9
        nxt_h = 10.9 * 2 if tipo == 'h' else 0
        lim = alto_max - (top if not paginas and len(cols) % 2 == 0 or len(cols) % 2 == 1 and not paginas else top)
        if alto + h + nxt_h > alto_max - top:
            cols.append(col); col, alto = [], 0
            if len(cols) == 2:
                paginas.append(cols); cols = []
        if tipo == 'i' and not col:
            ar = next(v for t2, v in reversed(bloques[:k]) if t2 == 'h')
            col.append(f'<div class="ah" style="background:{ar["color"]}">{e(ar["nombre"])} <em>cont.</em></div>'); alto += 25.5
        if tipo == 'h':
            col.append(f'<div class="ah" style="background:{val["color"]}">{e(val["nombre"])}{"<em>NUEVO</em>" if val["nueva"] else ""}</div>')
        else:
            col.append(f'<div class="it"><span>{val[0]:03d}</span>{e(val[1])}</div>')
        alto += h
    cols.append(col)
    if len(cols) == 2 or cols[0]: paginas.append(cols + ([[]] if len(cols) == 1 else []))
    out = []
    for i, cs in enumerate(paginas):
        titulo = 'Índice' if i == 0 else 'Índice (continuación)'
        out.append(f'<section class="pag" style="padding-top:40pt"><h1 class="ptx" style="margin-bottom:8pt">{titulo}</h1><div class="idx">' + ''.join(f'<div class="col">{"".join(c)}</div>' for c in cs) + f'</div>{pie(None)}</section>')
    return out

def separador(a, total_areas=14):
    fin = a['ini'] + a['cant'] - 1
    nuevo = '<div style="align-self:flex-start;background:#fff;color:%s;border-radius:10pt;padding:3pt 10pt;font-weight:700;font-size:8.4pt;letter-spacing:1.5pt;margin-bottom:12pt">NUEVO EN ESTA EDICIÓN</div>' % a['color'] if a['nueva'] else ''
    return f'''<section class="pag sep" style="background:{a['color']}"><div style="position:absolute;left:45.35pt;right:60pt;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
{nuevo}<div style="font-weight:700;font-size:12.4pt;letter-spacing:4pt;color:rgba(255,255,255,.82)">ÁREA {a['num']} DE {total_areas}</div>
<div style="font-size:39pt;line-height:48pt;font-weight:700;letter-spacing:-.4pt;margin-top:4pt">{e(a['nombre'])}</div>
<div style="font-size:12.8pt;line-height:20.25pt;color:rgba(255,255,255,.95);margin-top:8pt;max-width:420pt">{e(a['desc'])}</div>
<div style="align-self:flex-start;background:rgba(255,255,255,.22);border-radius:14pt;padding:7pt 14.2pt;font-weight:700;font-size:10.4pt;margin-top:18pt">Actividades {a['ini']:03d} – {fin:03d} · {a['cant']} actividades · {e(a['edades'])}</div></div>
<div class="by">Byignis</div></section>'''

def separador_parte2():
    return f'''<section class="pag sep" style="background:#2B2D33"><div class="k" style="top:300pt">PARTE 2</div><h1 style="top:320pt">200 actividades nuevas</h1>
<p style="top:384pt">Seis áreas nuevas para completar el material: desde los primeros meses de vida hasta los 12 años, sumando percepción visual, funciones ejecutivas, emociones, coordinación bimanual y alimentación.</p>
<div class="pl" style="top:470pt">Actividades 301 – 500</div><div class="by">Byignis</div></section>'''
