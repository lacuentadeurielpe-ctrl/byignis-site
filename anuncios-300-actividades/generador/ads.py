"""10 anuncios de imagen (1080x1350) para '300 Actividades de Terapia Ocupacional Infantil'."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'regalos-terapia', 'generador'))
from iconos import icono
from iconos2 import ic

C = dict(crema='#FAF6F0', tinta='#1F2433', gris='#5A6070', linea='#E7E0D6', morado='#7B5EA7', azul='#3F7CC4',
         naranja='#E07B3C', verde='#4A9A3D', rosa='#D9517A', turquesa='#2A9D8F', mostaza='#C9971B', rojo='#E05A47')
ARCO = [C['morado'], C['rosa'], C['azul'], C['turquesa'], C['naranja'], C['mostaza'], C['verde'], C['rojo']]
FN = f'file://{HERE}/node_modules/@fontsource'
IMG = f'file://{HERE}/img'

def fuentes():
    out = []
    for w in (400, 600, 700, 800, 900):
        out.append(f"@font-face{{font-family:NS;font-weight:{w};src:url('{FN}/nunito-sans/files/nunito-sans-latin-{w}-normal.woff2')}}")
    for w in (600, 700, 800):
        out.append(f"@font-face{{font-family:BC;font-weight:{w};src:url('{FN}/barlow-condensed/files/barlow-condensed-latin-{w}-normal.woff2')}}")
    out.append(f"@font-face{{font-family:CV;font-weight:700;src:url('{FN}/caveat/files/caveat-latin-700-normal.woff2')}}")
    return '\n'.join(out)

CSS = fuentes() + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:NS;color:{C['tinta']};background:{C['crema']}}}
.ad{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{C['crema']}}}
.arco{{position:absolute;top:0;left:0;right:0;height:16px;display:flex}} .arco i{{flex:1}}
.logo{{font-family:BC;font-weight:700;font-size:44px;letter-spacing:-.5px}}
.bc{{font-family:BC;font-weight:800;letter-spacing:-1px;line-height:.98}}
.morado{{color:{C['morado']}}}
.cta{{position:absolute;left:0;right:0;bottom:0;height:110px;background:{C['tinta']};color:#fff;display:flex;align-items:center;justify-content:center;gap:18px;font-family:BC;font-weight:700;font-size:40px;letter-spacing:.2px}}
.cta b{{background:{C['morado']};padding:10px 26px;border-radius:60px;font-weight:700}}
.chip{{display:inline-block;padding:8px 20px;border-radius:40px;font-weight:800;font-size:24px;color:#fff}}
.card{{background:#fff;border-radius:28px;box-shadow:0 10px 30px rgba(31,36,51,.08)}}
.ico{{width:100%;height:100%}}
"""

def arco():
    return '<div class="arco">' + ''.join(f'<i style="background:{c}"></i>' for c in ARCO) + '</div>'

def pagina(cuerpo, fondo=None):
    st = f' style="background:{fondo}"' if fondo else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="ad"{st}>{cuerpo}</div></body></html>'

# ---------- ilustraciones SVG ----------
def gancho(color, x, y, rot, s=1.0):
    """Gancho de ropa de madera pintado, visto de frente; (x,y) = punta que muerde."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="-15" y="-120" width="13" height="120" rx="5" fill="{color}" stroke="{C["tinta"]}" stroke-width="4"/>'
            f'<rect x="2" y="-120" width="13" height="120" rx="5" fill="{color}" stroke="{C["tinta"]}" stroke-width="4"/>'
            f'<rect x="-18" y="-72" width="36" height="12" rx="4" fill="#B8BCC6" stroke="{C["tinta"]}" stroke-width="4"/></g>')

def plato_con_ganchos(w=620):
    import math
    out = [f'<svg viewBox="0 0 700 700" width="{w}" height="{w}" xmlns="http://www.w3.org/2000/svg">',
           '<ellipse cx="350" cy="630" rx="230" ry="26" fill="rgba(31,36,51,.08)"/>',
           f'<circle cx="350" cy="350" r="250" fill="#fff" stroke="{C["tinta"]}" stroke-width="6"/>',
           f'<circle cx="350" cy="350" r="190" fill="#F4EFE7" stroke="{C["linea"]}" stroke-width="4"/>']
    # rayos dibujados por el niño
    for k in range(10):
        a = k * 36
        out.append(f'<line x1="{350+70*math.cos(math.radians(a)):.0f}" y1="{350+70*math.sin(math.radians(a)):.0f}" x2="{350+150*math.cos(math.radians(a)):.0f}" y2="{350+150*math.sin(math.radians(a)):.0f}" stroke="{C["mostaza"]}" stroke-width="10" stroke-linecap="round"/>')
    out.append(f'<circle cx="350" cy="350" r="62" fill="{C["mostaza"]}" stroke="{C["tinta"]}" stroke-width="6"/>')
    out.append(f'<circle cx="330" cy="338" r="7" fill="{C["tinta"]}"/><circle cx="370" cy="338" r="7" fill="{C["tinta"]}"/><path d="M325 365 Q350 388 375 365" fill="none" stroke="{C["tinta"]}" stroke-width="6" stroke-linecap="round"/>')
    for k in range(12):
        a = -90 + k * 30
        x = 350 + 248 * math.cos(math.radians(a)); y = 350 + 248 * math.sin(math.radians(a))
        out.append(gancho(ARCO[k % 8], round(x), round(y), a - 90 + 180, 0.95))
    out.append('</svg>')
    return ''.join(out)

def pompon(cx, cy, r, color):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/><circle cx="{cx - r*.3:.0f}" cy="{cy - r*.3:.0f}" r="{r*.35:.0f}" fill="#fff" opacity=".35"/>'

def ilus_pompones(w=300):
    s = [f'<svg viewBox="0 0 300 300" width="{w}" height="{w}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'<path d="M40 150 Q150 270 260 150 Z" fill="{C["azul"]}" stroke="{C["tinta"]}" stroke-width="5"/>')
    for (x, y, c) in [(95, 150, 'rosa'), (135, 140, 'mostaza'), (175, 148, 'verde'), (215, 150, 'naranja'), (120, 170, 'morado'), (165, 178, 'rojo')]:
        s.append(pompon(x, y, 22, C[c]))
    # pinza de cocina sujetando un pompón
    s.append(f'<g transform="rotate(-25 210 80)"><rect x="150" y="20" width="16" height="100" rx="6" fill="#B8BCC6" stroke="{C["tinta"]}" stroke-width="5"/><rect x="178" y="20" width="16" height="100" rx="6" fill="#B8BCC6" stroke="{C["tinta"]}" stroke-width="5"/></g>')
    s.append(pompon(212, 112, 20, C['turquesa']))
    s.append('</svg>')
    return ''.join(s)

def ilus_cuerda(w=300):
    s = [f'<svg viewBox="0 0 300 300" width="{w}" height="{w}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'<path d="M10 80 Q150 120 290 80" fill="none" stroke="{C["tinta"]}" stroke-width="5"/>')
    prendas = [(60, C['rosa'], 'polo'), (150, C['azul'], 'pantalon'), (238, C['verde'], 'polo')]
    for x, c, t in prendas:
        y = 80 + 40 * (1 - ((x - 150) / 140) ** 2) * 1.0 - 2
        if t == 'polo':
            s.append(f'<path d="M{x-40} {y+10} L{x-20} {y} L{x+20} {y} L{x+40} {y+10} L{x+30} {y+35} L{x+22} {y+30} L{x+22} {y+95} L{x-22} {y+95} L{x-22} {y+30} L{x-30} {y+35} Z" fill="{c}" stroke="{C["tinta"]}" stroke-width="5" stroke-linejoin="round"/>')
        else:
            s.append(f'<path d="M{x-30} {y} L{x+30} {y} L{x+34} {y+100} L{x+8} {y+100} L{x} {y+40} L{x-8} {y+100} L{x-34} {y+100} Z" fill="{c}" stroke="{C["tinta"]}" stroke-width="5" stroke-linejoin="round"/>')
        s.append(gancho(C['mostaza'], x - 14, y + 18, 180, .38) + gancho(C['naranja'], x + 14, y + 18, 180, .38))
    s.append('</svg>')
    return ''.join(s)

def icon_box(svg, color, size=120, pad=18):
    return f'<div style="width:{size}px;height:{size}px;border-radius:24px;background:#fff;border:4px solid {color};padding:{pad}px;flex:none">{svg}</div>'

def celular(w=120):
    return f'<svg viewBox="0 0 100 100" width="{w}" height="{w}"><rect x="28" y="8" width="44" height="84" rx="8" fill="#9AA0AC" stroke="{C["tinta"]}" stroke-width="5"/><rect x="34" y="18" width="32" height="56" rx="3" fill="#D6DAE2"/><circle cx="50" cy="83" r="4" fill="{C["tinta"]}"/></svg>'

# ---------- anuncios ----------
ADS = []
def ad(fn):
    ADS.append(fn); return fn

@ad
def a01_nota():
    return pagina(f'''{arco()}
<div style="padding:52px 64px 0">
 <div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid {C['tinta']};padding-bottom:14px">
  <div><span class="bc" style="font-size:54px">byignis</span> <span class="bc morado" style="font-size:54px;font-weight:600">aprende</span></div>
  <div style="font-weight:800;font-size:22px;color:{C['gris']};letter-spacing:2px;text-transform:uppercase">Crianza y desarrollo</div>
 </div>
 <div style="display:flex;gap:14px;margin:30px 0 18px"><span class="chip" style="background:{C['rosa']}">MOTRICIDAD FINA</span><span class="chip" style="background:{C['turquesa']}">3 A 6 AÑOS</span></div>
 <h1 class="bc" style="font-size:86px">Terapeutas usan ganchos de ropa para fortalecer las manos de los niños.</h1>
 <p style="font-size:38px;font-weight:700;color:{C['morado']};margin-top:18px">Así puedes hacerlo en casa con un plato de cartón.</p>
</div>
<div style="position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center">{plato_con_ganchos(560)}</div>
<div class="card" style="position:absolute;right:56px;top:740px;width:270px;padding:22px 24px;font-size:24px;line-height:1.35;transform:rotate(3deg)"><b style="font-size:26px">5 minutos</b><br>Material: un plato y ganchos que ya tienes.</div>
<div class="card" style="position:absolute;left:56px;top:1000px;width:250px;padding:22px 24px;font-size:24px;line-height:1.35;transform:rotate(-3deg)"><b style="font-size:26px">Trabaja</b><br>pinza, fuerza y coordinación.</div>
<div class="cta">Lee la actividad completa <b>Leer más →</b></div>''')

@ad
def a02_comparativa():
    malo = ['Buscar ideas en Pinterest por horas', 'Comprar material caro', 'Improvisar sin saber si es para su edad', 'Pantallas toda la tarde']
    bueno = ['300 actividades listas para usar', 'Material que ya tienes en casa', 'Edad y nivel en cada actividad', 'Versión fácil y versión reto']
    li_m = ''.join(f'<li style="display:flex;gap:16px;align-items:flex-start;margin-bottom:30px"><span style="flex:none;width:46px;height:46px;border-radius:50%;background:#D7D3CC;color:#fff;font-weight:900;font-size:30px;display:grid;place-items:center">✕</span>{t}</li>' for t in malo)
    li_b = ''.join(f'<li style="display:flex;gap:16px;align-items:flex-start;margin-bottom:30px"><span style="flex:none;width:46px;height:46px;border-radius:50%;background:#fff;color:{C["morado"]};font-weight:900;font-size:30px;display:grid;place-items:center">✓</span>{t}</li>' for t in bueno)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:92px;margin-top:18px">Planificar actividades<br>para tu hijo:</h1></div>
<div style="position:absolute;top:400px;left:60px;right:60px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 <div style="background:#EFEBE4;border-radius:32px;padding:40px 34px;min-height:600px">
  <div class="bc" style="font-size:54px;color:#8A8F9A;margin-bottom:34px">ANTES</div>
  <ul style="list-style:none;font-size:37px;font-weight:700;line-height:1.2;color:#6E7380">{li_m}</ul>
 </div>
 <div style="background:{C['morado']};border-radius:32px;padding:40px 34px;min-height:600px;color:#fff">
  <div class="bc" style="font-size:54px;margin-bottom:34px">AHORA</div>
  <ul style="list-style:none;font-size:37px;font-weight:800;line-height:1.2">{li_b}</ul>
 </div>
</div>
<img src="{IMG}/portada.png" style="position:absolute;right:50px;top:1035px;width:200px;border-radius:18px;box-shadow:0 16px 40px rgba(0,0,0,.25);transform:rotate(4deg)">
<div class="cta">300 actividades + 4 regalos <b>Quiero el mío →</b></div>''')

@ad
def a03_especial():
    etiquetas = [('Edad recomendada en cada actividad', 50, 470, C['morado']), ('Duración y nivel de dificultad', 710, 450, C['azul']),
                 ('Versión fácil y versión reto', 40, 800, C['verde']), ('8 áreas de terapia ocupacional', 720, 770, C['rosa']),
                 ('Imprime o usa en celular y tablet', 700, 1050, C['naranja']), ('+4 libros de regalo', 60, 1080, C['mostaza'])]
    et = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:320px;background:#fff;border-left:12px solid {c};border-radius:18px;padding:20px 22px;font-size:29px;font-weight:800;line-height:1.2;box-shadow:0 10px 26px rgba(31,36,51,.12)">{t}</div>' for t, x, y, c in etiquetas)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0;text-align:center"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:100px;margin-top:14px">No es otra lista<br>de <span class="morado">manualidades</span></h1>
<p style="font-size:32px;font-weight:700;color:{C['gris']};margin-top:16px">Es un material de terapia ocupacional explicado paso a paso</p></div>
<img src="{IMG}/portada.png" style="position:absolute;left:265px;top:510px;width:550px;border-radius:22px;box-shadow:0 22px 50px rgba(31,36,51,.25)">
{et}
<div class="cta">PDF de 314 páginas · niños de 0 a 12 años <b>Ver más →</b></div>''')

@ad
def a04_lista():
    items = [(plato_con_ganchos(250), 'Corona de ganchos', 'Pon ganchos alrededor de un plato de cartón. Fuerza de pinza.', C['rosa']),
             (ilus_pompones(250), 'Pesca de pompones', 'Pasa pompones de un bowl a otro con una pinza de cocina.', C['azul']),
             (ilus_cuerda(250), 'Tendedero de muñecas', 'Cuelga ropita en una cuerda usando ganchos.', C['verde'])]
    cards = ''.join(f'''<div class="card" style="display:flex;gap:28px;align-items:center;padding:20px 30px 20px 20px;margin-bottom:22px">
 <div style="width:250px;height:250px;flex:none;background:{C['crema']};border-radius:22px;display:grid;place-items:center">{svg}</div>
 <div><div style="display:flex;align-items:center;gap:14px"><span style="width:56px;height:56px;border-radius:50%;background:{c};color:#fff;font-family:BC;font-weight:800;font-size:36px;display:grid;place-items:center">{i}</span><span class="bc" style="font-size:52px">{t}</span></div>
 <p style="font-size:29px;font-weight:600;color:{C['gris']};margin-top:12px;line-height:1.3">{d}</p></div></div>''' for i, (svg, t, d, c) in enumerate(items, 1))
    return pagina(f'''{arco()}
<div style="padding:54px 56px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:88px;margin:14px 0 6px">3 actividades con<br><span class="morado">ganchos de ropa</span></h1>
<p style="font-size:32px;font-weight:800;color:{C['gris']};margin-bottom:28px">Para niños de 3 a 6 años · guárdalo 📌</p>
{cards}</div>
<div class="cta">Son 3 de nuestras 300 actividades <b>Ver todas →</b></div>''')

@ad
def a05_postit():
    iman = lambda x, y, c: f'<div style="position:absolute;left:{x}px;top:{y}px;width:64px;height:64px;border-radius:50%;background:{c};box-shadow:0 6px 10px rgba(0,0,0,.25),inset -6px -6px 0 rgba(0,0,0,.12)"></div>'
    return pagina(f'''
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#E9ECEF 0%,#F7F8F9 45%,#E3E6EA 100%)"></div>
<div style="position:absolute;right:70px;top:200px;width:30px;height:520px;border-radius:16px;background:linear-gradient(90deg,#BFC4CB,#F2F3F5,#AEB3BA);box-shadow:0 6px 14px rgba(0,0,0,.15)"></div>
<div style="position:absolute;left:120px;top:150px;width:760px;height:800px;background:#FFE46B;transform:rotate(-2.5deg);box-shadow:0 30px 40px -18px rgba(0,0,0,.35);padding:80px 70px;font-family:CV;font-weight:700;color:#2A2F3D">
 <div style="font-size:96px;line-height:1">Plan de hoy ☀️</div>
 <div style="font-size:66px;line-height:1.35;margin-top:40px">
  1. Pescar pompones<br><span style="font-size:48px;color:#5A6070">&nbsp;&nbsp;&nbsp;(10 min, con pinza)</span><br>
  2. Camino del gusanito ✏️<br>
  3. Ponerse los zapatos<br>&nbsp;&nbsp;&nbsp;solito ✓<br>
  4. Cuento antes de dormir 🌙
 </div>
</div>
{iman(470, 120, C['rojo'])}{iman(160, 1010, C['azul'])}
<div style="position:absolute;left:700px;top:930px;width:280px;height:205px;background:#fff;transform:rotate(5deg);padding:16px;box-shadow:0 18px 30px -12px rgba(0,0,0,.3)"><div style="width:100%;height:100%;background:{C['crema']};display:grid;place-items:center">{ilus_pompones(180)}</div></div>
{iman(810, 905, C['verde'])}
<div style="position:absolute;left:60px;right:420px;bottom:140px;font-size:34px;font-weight:800;line-height:1.25">Así se ve una tarde con plan.<br><span class="morado">300 actividades listas, ordenadas por edad.</span></div>
<div class="cta" style="background:{C['morado']}">byignis · 300 actividades + 4 regalos <b style="background:{C['tinta']}">Ver más →</b></div>''')

@ad
def a06_terapeuta():
    dias = [('LUN', [('Integración sensorial', 'morado'), ('Propiocepción', 'azul')]), ('MAR', [('Motricidad fina', 'naranja'), ('Grafomotricidad', 'mostaza')]),
            ('MIÉ', [('Vida diaria', 'verde'), ('Táctil', 'rosa')]), ('JUE', [('Praxis', 'turquesa'), ('Juego terapéutico', 'rojo')]), ('VIE', [('Equilibrio', 'azul'), ('Pinza', 'naranja')])]
    col = ''.join(f'<div><div class="bc" style="font-size:40px;text-align:center;margin-bottom:14px">{d}</div>' + ''.join(f'<div style="background:{C[c]};color:#fff;border-radius:16px;padding:16px 12px;font-weight:800;font-size:25px;line-height:1.15;margin-bottom:16px;min-height:170px">{t}<div style="font-weight:700;font-size:18px;opacity:.85;margin-top:6px">✓ lista</div></div>' for t, c in xs) + '</div>' for d, xs in dias)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div style="display:flex;justify-content:space-between;align-items:center"><div class="logo">byignis</div><span class="chip" style="background:{C['tinta']};font-size:26px">PARA TERAPEUTAS</span></div>
<h1 class="bc" style="font-size:96px;margin-top:22px">Deja de planificar<br>tus sesiones <span class="morado">desde cero</span></h1>
<p style="font-size:34px;font-weight:700;color:{C['gris']};margin-top:18px">+297 actividades organizadas en 8 áreas. Abres, eliges y listo.</p></div>
<div class="card" style="position:absolute;left:60px;right:60px;top:560px;padding:34px 28px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px">{col}</div>
<div style="position:absolute;left:60px;right:60px;top:1140px;display:flex;gap:14px;font-size:28px;font-weight:800">
 <span style="background:#fff;border-radius:40px;padding:12px 22px">⏱ Duración</span><span style="background:#fff;border-radius:40px;padding:12px 22px">🎯 Objetivo</span><span style="background:#fff;border-radius:40px;padding:12px 22px">🔁 Adaptaciones</span></div>
<div class="cta">Material para tus sesiones <b>Ver el material →</b></div>''')

@ad
def a07_docente():
    hojas = [('p-grafo-20.png', -9, 70, 520), ('p-hist-06.png', 6, 600, 500), ('p-auto-08.png', -4, 150, 560), ('p-motri-008.png', 4, 520, 600)]
    h = ''.join(f'<img src="{IMG}/{f}" style="position:absolute;left:{x}px;top:{y}px;width:440px;background:#fff;transform:rotate({r}deg);box-shadow:0 18px 40px rgba(31,36,51,.22)">' for f, r, x, y in hojas)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div style="display:flex;justify-content:space-between;align-items:center"><div class="logo">byignis</div><span class="chip" style="background:{C['verde']};font-size:26px">DOCENTES DE INICIAL</span></div>
<h1 class="bc" style="font-size:96px;margin-top:22px">Fichas de motricidad<br><span class="morado">listas para imprimir</span></h1>
<p style="font-size:34px;font-weight:700;color:{C['gris']};margin-top:16px">Imprime hoy, úsalas mañana en el aula.</p></div>
<div style="position:absolute;inset:0;top:0">{h}</div>
<div style="position:absolute;right:56px;top:1050px;background:{C['mostaza']};color:#fff;border-radius:50%;width:190px;height:190px;display:grid;place-items:center;text-align:center;font-family:BC;font-weight:800;font-size:56px;line-height:.95;transform:rotate(8deg)"><div>+500<br><span style="font-size:24px">páginas</span></div></div>
<div class="cta">300 actividades + 4 libros de regalo <b>Descargar →</b></div>''')

@ad
def a08_oferta():
    filas = [('portada.png', '300 Actividades de Terapia Ocupacional Infantil', 'Libro principal · 314 páginas', C['morado'], False),
             ('c-motri-001.png', '100 actividades de motricidad fina', 'Regalo 1 · fichas imprimibles', C['rosa'], True),
             ('c-grafo-01.png', 'Biblioteca Grafomotora', 'Regalo 2 · trazos y agarre del lápiz', C['mostaza'], True),
             ('c-auto-01.png', 'Manual de Autonomía', 'Regalo 3 · rutinas con pictogramas', C['verde'], True),
             ('c-hist-01.png', '50 Historias sociales', 'Regalo 4 · cuentos ilustrados', C['azul'], True)]
    f = ''.join(f'''<div style="display:flex;gap:26px;align-items:center;background:#fff;border-radius:22px;padding:12px 24px 12px 12px;margin-bottom:13px;box-shadow:0 8px 22px rgba(31,36,51,.07)">
<img src="{IMG}/{img}" style="width:{140 if not g else 104}px;height:{140 if not g else 132}px;object-fit:cover;object-position:top;border-radius:10px;border:2px solid {C['linea']}">
<div style="flex:1"><div style="font-weight:900;font-size:{36 if not g else 32}px;line-height:1.1">{t}</div><div style="font-size:25px;font-weight:700;color:{c};margin-top:6px">{s}</div></div>
<div style="font-size:44px;color:{c}">{'🎁' if g else '📘'}</div></div>''' for img, t, s, c, g in filas)
    return pagina(f'''{arco()}
<div style="padding:54px 56px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:92px;margin:10px 0 22px">Todo lo que <span class="morado">recibes hoy</span></h1>
{f}
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:20px;font-size:30px;font-weight:800"><span>✓ Pago único&nbsp;&nbsp; ✓ Acceso inmediato&nbsp;&nbsp; ✓ PDF</span></div></div>
<div class="cta">5 libros en 1 sola compra <b>Lo quiero →</b></div>''')

@ad
def a09_quiz():
    edades = [('0 a 2', 'años', 'bebe', C['rosa']), ('3 a 5', 'años', 'pelota', C['naranja']), ('6 a 8', 'años', 'escuela', C['azul']), ('9 a 12', 'años', 'libro', C['verde'])]
    b = ''.join(f'''<div style="background:#fff;border:5px solid {c};border-radius:30px;padding:44px 26px;display:flex;align-items:center;gap:22px;box-shadow:0 10px 0 {c}">
<div style="width:120px;height:120px;flex:none">{ic(k)}</div><div><div class="bc" style="font-size:72px;color:{c}">{a}</div><div style="font-weight:800;font-size:30px;color:{C['gris']}">{s}</div></div></div>''' for a, s, k, c in edades)
    return pagina(f'''{arco()}
<div style="padding:60px 60px 0;text-align:center"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:104px;margin-top:22px">¿Qué actividades<br>le tocan <span class="morado">según su edad?</span></h1>
<p style="font-size:36px;font-weight:700;color:{C['gris']};margin-top:20px">Elige su edad y descúbrelo en 30 segundos 👇</p></div>
<div style="position:absolute;left:60px;right:60px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:40px">{b}</div>
<div class="cta">Toca su edad para empezar <b>Empezar →</b></div>''')

@ad
def a10_tarde():
    sin = [('3:00', celular(70), 'Celular'), ('4:00', ic('triste'), 'Aburrido'), ('5:00', ic('enojado'), 'Berrinche')]
    con = [('3:00', icono('pompon'), 'Pesca de pompones'), ('4:00', icono('lapiz'), 'Trazos del gusanito'), ('5:00', ic('libro'), 'Cuento social')]
    def fila(xs, gris):
        return ''.join(f'''<div style="flex:1;background:{'#E9E5DE' if gris else '#fff'};border-radius:24px;padding:22px 16px;text-align:center;{'filter:grayscale(1);opacity:.75' if gris else ''}">
<div class="bc" style="font-size:40px;color:{'#8A8F9A' if gris else C['morado']}">{h}</div><div style="width:120px;height:120px;margin:10px auto">{s}</div><div style="font-weight:800;font-size:27px;line-height:1.15">{t}</div></div>''' for h, s, t in xs)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:96px;margin-top:16px">La misma tarde,<br><span class="morado">otro plan</span></h1></div>
<div style="position:absolute;left:60px;right:60px;top:380px">
 <div class="bc" style="font-size:46px;color:#8A8F9A;margin-bottom:16px">TARDE SIN PLAN</div>
 <div style="display:flex;gap:18px">{fila(sin, True)}</div>
 <div style="text-align:center;font-size:56px;margin:6px 0;color:{C['morado']}">↓</div>
 <div class="bc" style="font-size:46px;color:{C['morado']};margin-bottom:16px">TARDE CON PLAN</div>
 <div style="display:flex;gap:18px">{fila(con, False)}</div>
 <p style="font-size:30px;font-weight:700;color:{C['gris']};margin-top:22px">Actividades cortas, con material de casa, ordenadas por edad.</p>
</div>
<div class="cta">300 actividades listas para elegir <b>Ver más →</b></div>''')

@ad
def a11_habilidades():
    hab = [('lapiz', 'Agarrar bien el lápiz', 'mostaza'), ('tijeras', 'Usar tijeras', 'rojo'), ('boton', 'Abotonarse', 'verde'), ('camiseta', 'Vestirse solo', 'naranja'),
           ('cuchara', 'Comer solo', 'azul'), ('cepillo', 'Lavarse los dientes', 'turquesa'), ('cordones', 'Atarse los cordones', 'morado'), ('pompon', 'Fuerza en las manos', 'rosa')]
    g = ''.join(f'''<div style="background:#fff;border-radius:26px;padding:34px 16px 30px;text-align:center;border-bottom:8px solid {C[c]}">
<div style="width:120px;height:120px;margin:0 auto 12px">{icono(k)}</div><div style="font-weight:900;font-size:28px;line-height:1.12">{t}</div></div>''' for k, t, c in hab)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:88px;margin-top:16px">Juegos hoy,<br><span class="morado">habilidades para toda la vida</span></h1>
<p style="font-size:33px;font-weight:700;color:{C['gris']};margin-top:16px">Lo que tu hijo practica con las actividades:</p></div>
<div style="position:absolute;left:60px;right:60px;top:430px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px">{g}</div>
<div style="position:absolute;left:60px;right:60px;top:1110px;font-size:29px;font-weight:800;color:{C['gris']}">300 actividades que trabajan motricidad, autonomía y atención, paso a paso.</div>
<div class="cta">300 actividades + 4 regalos <b>Ver más →</b></div>''')

@ad
def a12_camino():
    pasos = [(plato_con_ganchos(140), 'Pone ganchos de ropa', 'Juego'), (ilus_pompones(140), 'Usa la pinza', 'Práctica'),
             (icono('lapiz'), 'Agarra bien el lápiz', 'Habilidad'), (None, 'Escribe su nombre', 'Logro')]
    nombre = f'<div style="font-family:CV;font-weight:700;font-size:64px;color:{C["azul"]};line-height:1;transform:rotate(-4deg)">Mateo</div>'
    cols = [C['rosa'], C['azul'], C['mostaza'], C['verde']]
    filas = ''
    for i, (svg, t, et) in enumerate(pasos):
        dentro = svg if svg else nombre
        filas += f'''<div style="display:flex;align-items:center;gap:30px">
<div style="width:160px;height:160px;flex:none;background:#fff;border-radius:50%;border:6px solid {cols[i]};display:grid;place-items:center;overflow:hidden;padding:{14 if svg and i == 2 else 0}px">{dentro}</div>
<div><div style="font-weight:900;font-size:24px;color:{cols[i]};letter-spacing:2px;text-transform:uppercase">Paso {i + 1} · {et}</div><div class="bc" style="font-size:62px">{t}</div></div></div>'''
        if i < 3:
            filas += f'<div style="width:6px;height:40px;background:{C["linea"]};margin:2px 0 2px 77px;border-radius:4px"></div>'
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:92px;margin-top:14px">Cada juego<br><span class="morado">tiene un porqué</span></h1>
<p style="font-size:32px;font-weight:700;color:{C['gris']};margin-top:12px">Así una actividad simple lleva a una habilidad real:</p>
<div style="margin-top:26px">{filas}</div></div>
<div class="cta">Actividades ordenadas de lo simple a lo difícil <b>Ver más →</b></div>''')

@ad
def a13_anatomia():
    flechas = [('Fuerza de pinza', 70, 470, C['rosa']), ('Coordinación ojo-mano', 700, 450, C['azul']), ('Atención sostenida', 60, 880, C['verde']),
               ('Control de la fuerza', 720, 870, C['naranja']), ('Paciencia y tolerancia', 380, 1060, C['morado'])]
    et = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;background:{c};color:#fff;border-radius:20px;padding:20px 26px;font-weight:900;font-size:31px;box-shadow:0 10px 24px rgba(31,36,51,.15)">✓ {t}</div>' for t, x, y, c in flechas)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0;text-align:center"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:102px;margin-top:14px">Parece un juego.<br><span class="morado">Es un ejercicio de terapia.</span></h1>
<p style="font-size:32px;font-weight:700;color:{C['gris']};margin-top:14px">Actividad: Pesca de pompones</p></div>
<div style="position:absolute;left:290px;top:520px;width:500px;height:500px;background:#fff;border-radius:50%;display:grid;place-items:center;box-shadow:0 20px 50px rgba(31,36,51,.12)">{ilus_pompones(400)}</div>
{et}
<div class="cta">Cada actividad explica qué trabaja <b>Ver más →</b></div>''')

@ad
def a14_vestirse():
    logros = ['Quitarse y ponerse la camiseta', 'Abrochar botones', 'Ponerse el pantalón', 'Lavarse las manos', 'Comer con cuchara']
    li = ''.join(f'<li style="display:flex;gap:14px;align-items:center;margin-bottom:16px"><span style="flex:none;width:40px;height:40px;border-radius:12px;background:{C["verde"]};color:#fff;display:grid;place-items:center;font-weight:900;font-size:26px">✓</span>{t}</li>' for t in logros)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:96px;margin-top:14px">Que aprenda a hacerlo<br><span class="morado">solito, paso a paso</span></h1></div>
<img src="{IMG}/p-auto-08.png" style="position:absolute;left:50px;top:400px;width:520px;background:#fff;transform:rotate(-4deg);box-shadow:0 18px 44px rgba(31,36,51,.22)">
<img src="{IMG}/p-boton-12.png" style="position:absolute;left:330px;top:560px;width:520px;background:#fff;transform:rotate(3deg);box-shadow:0 18px 44px rgba(31,36,51,.22)">
<div class="card" style="position:absolute;right:50px;top:420px;width:400px;padding:30px 28px"><div style="font-weight:900;font-size:24px;color:{C['verde']};letter-spacing:2px;margin-bottom:18px">RUTINAS CON PICTOGRAMAS</div>
<ul style="list-style:none;font-size:28px;font-weight:800;line-height:1.2">{li}</ul></div>
<div class="cta">Manual de Autonomía incluido de regalo <b>Ver más →</b></div>''')

@ad
def a15_historias():
    sit = [('diente', 'El dentista'), ('escuela', 'El primer día de clases'), ('tijeras_pelo', 'El corte de pelo'), ('avion', 'Un viaje'), ('doctor', 'La visita al médico'), ('pastel', 'Un cumpleaños')]
    g = ''.join(f'<div style="display:flex;align-items:center;gap:16px;background:#fff;border-radius:20px;padding:14px 18px"><div style="width:70px;height:70px;flex:none">{ic(k)}</div><div style="font-weight:800;font-size:27px;line-height:1.15">{t}</div></div>' for k, t in sit)
    return pagina(f'''{arco()}
<div style="padding:56px 60px 0"><div class="logo">byignis</div>
<h1 class="bc" style="font-size:98px;margin-top:14px">Que sepa <span class="morado">qué esperar</span><br>antes de que pase</h1>
<p style="font-size:32px;font-weight:700;color:{C['gris']};margin-top:14px">Cuentos ilustrados que le anticipan situaciones nuevas.</p></div>
<img src="{IMG}/p-hist-06.png" style="position:absolute;left:60px;top:470px;width:470px;background:#fff;transform:rotate(-3deg);box-shadow:0 18px 44px rgba(31,36,51,.2)">
<div style="position:absolute;right:60px;top:480px;width:450px;display:grid;gap:14px">{g}</div>
<div class="cta">50 Historias sociales incluidas de regalo <b>Ver más →</b></div>''')

if __name__ == '__main__':
    out = os.path.join(HERE, 'out'); os.makedirs(out, exist_ok=True)
    for fn in ADS:
        open(os.path.join(out, fn.__name__ + '.html'), 'w').write(fn())
    print('\n'.join(fn.__name__ for fn in ADS))
