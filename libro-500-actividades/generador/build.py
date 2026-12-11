import sys, json, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from libro import CSS, pagina_actividad, pie, e
from ilus import svg
from front import *
import data_09, data_10, data_11, data_12, data_13, data_14

HERE = os.path.dirname(os.path.abspath(__file__))
orig = json.load(open(os.path.join(HERE, 'orig_index.json')))

areas = []
for i, (nom, col, ini, cant) in enumerate(AREAS_ORIG, 1):
    areas.append(dict(nombre=nom, color=col, ini=ini, cant=cant, num=i, nueva=False))
n = 301
for k, mod in enumerate([data_09, data_10, data_11, data_12, data_13, data_14], 9):
    a = dict(mod.AREA); a.update(ini=n, cant=len(mod.ACT), num=k, nueva=True, mod=mod)
    areas.append(a); n += len(mod.ACT)
assert n == 501, n

entradas = []
for o in orig['acts']:
    ar = next(a for a in areas if a['nombre'] == o['area'])
    entradas.append((o['n'], o['t'], ar))
for a in areas[8:]:
    for i, act in enumerate(a['mod'].ACT):
        entradas.append((a['ini'] + i, act['t'], a))
por_titulo = {t: num for num, t, _ in entradas}
def numero_de(t):
    return por_titulo[t]

def html(secciones, extra_css=''):
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}{CSS_FRONT}{extra_css}</style></head><body>{"".join(secciones)}</body></html>'

def render(nombre, secciones, extra_css=''):
    hp = os.path.join(HERE, 'out', nombre + '.html'); pp = hp.replace('.html', '.pdf')
    open(hp, 'w').write(html(secciones, extra_css))
    subprocess.run(['node', os.path.join(HERE, 'render.mjs'), hp, pp], check=True)
    return pp

os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
# 1) Páginas iniciales
front = [portada(areas), como_usar(), novedades(areas[8:]), guia(numero_de)] + indice(areas, entradas)
# 2) Parte 2
p2 = [separador_parte2()]
for a in areas[8:]:
    p2.append(separador(a))
    for i, act in enumerate(a['mod'].ACT):
        d = dict(act); d['n'] = a['ini'] + i; d['svg'] = svg(*act['il'](a['color']))
        p2.append(pagina_actividad(d, a))
# 3) Parches para las páginas originales 7..314
div_pages = {d['page']: int(d['txt'].split()[1]) for d in orig['divs']}
act_pages = {o['page']: o['n'] for o in orig['acts']}
parches = []
for pg in range(7, 315):
    if pg in div_pages:
        ar = areas[div_pages[pg] - 1]
        y = {7: 320.47, 58: 320.47, 94: 330.97, 130: 309.97, 166: 330.97, 212: 330.97, 248: 309.97, 284: 330.97}[pg]
        parches.append(f'<section class="pag" style="background:transparent"><div style="position:absolute;left:40pt;top:{y - 4:.1f}pt;width:180pt;height:24pt;background:{ar["color"]}"></div><div class="sep"><div class="k" style="top:{y - .5:.1f}pt">ÁREA {ar["num"]} DE 14</div></div></section>')
    else:
        parches.append(f'<section class="pag" style="background:transparent"><div style="position:absolute;left:38pt;right:38pt;top:803pt;height:22pt;background:#fff"></div>{pie(act_pages[pg])}</section>')
css_parche = 'html,body{background:transparent!important}'
paths = dict(front=render('front', front), parte2=render('parte2', p2), parches=render('parches', parches, css_parche))
print(json.dumps(paths), len(front), len(p2), len(parches))
