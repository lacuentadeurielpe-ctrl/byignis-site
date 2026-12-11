"""Plantillas HTML que replican el diseño del libro original."""
import html, os
HERE = os.path.dirname(os.path.abspath(__file__))
FN = f'file://{HERE}/node_modules/@fontsource/noto-sans/files'
INK, TXT = '#2B2D33', '#2F2F3A'

def e(s):
    return html.escape(str(s), quote=False)

def fuentes():
    return '\n'.join(f"@font-face{{font-family:NS;font-weight:{w};src:url('{FN}/noto-sans-latin-{w}-normal.woff2')}}"
                     f"@font-face{{font-family:NS;font-weight:{w};src:url('{FN}/noto-sans-latin-ext-{w}-normal.woff2');unicode-range:U+0100-024F,U+1E00-1EFF}}"
                     for w in (400, 500, 600, 700, 800, 900))

def tinte(hexc, a):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % (round(255 - (255 - r) * a), round(255 - (255 - g) * a), round(255 - (255 - b) * a))

CSS = fuentes() + f"""
@page {{ size: 595.28pt 841.89pt; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact }}
body {{ font-family: NS, sans-serif; color: {TXT}; font-size: 9.6pt; line-height: 14.25pt }}
.pag {{ width: 595.28pt; height: 841.89pt; position: relative; overflow: hidden; page-break-after: always; background: #fff; padding: 38pt 45.35pt 0 }}
.cab {{ display: flex; justify-content: space-between; align-items: center; height: 22pt }}
.kick {{ font-weight: 700; font-size: 10.2pt; letter-spacing: 2.6pt }}
.pill {{ color: #fff; font-weight: 700; font-size: 8.6pt; padding: 0 10.5pt; height: 21.6pt; line-height: 21.6pt; border-radius: 11pt; margin-top: 0 }}
h1.tit {{ font-size: 23.6pt; line-height: 30pt; font-weight: 700; color: {INK}; margin-top: 7pt; letter-spacing: -.15pt; white-space: nowrap }}
.ilus {{ height: 216pt; border-radius: 14pt; margin-top: 9.5pt; overflow: hidden }}
.chips {{ display: flex; gap: 8.6pt; margin-top: 11pt }}
.chip {{ border: 1.1pt solid; border-radius: 11pt; height: 21.6pt; line-height: 19.4pt; padding: 0 10.6pt; font-size: 9.2pt; color: {TXT} }}
.chip b {{ font-weight: 700 }}
h4 {{ font-size: 9.3pt; font-weight: 700; letter-spacing: 1.5pt; margin-top: 9pt; line-height: 14pt }}
.chips + h4 {{ margin-top: 7.5pt }}
p.obj {{ margin-top: 3.4pt }}
ul.mat {{ list-style: none; margin-top: 3pt }}
ul.mat li {{ position: relative; padding-left: 14.2pt }}
ul.mat li::before {{ content: ''; position: absolute; left: 4.2pt; top: 5.6pt; width: 3.6pt; height: 3.6pt; border-radius: 50%; background: {TXT} }}
ol.pasos {{ list-style: none; margin-top: 3pt }}
ol.pasos li {{ position: relative; padding-left: 25.5pt; margin-bottom: 4.5pt }}
ol.pasos li span {{ position: absolute; left: 0; top: 1pt; width: 15.6pt; height: 15.6pt; border-radius: 50%; color: #fff; font-weight: 700; font-size: 8pt; line-height: 15.6pt; text-align: center }}
.ff {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14pt; margin-top: 8.5pt }}
.ff div {{ border-radius: 8pt; padding: 8.5pt 11.3pt 9pt }}
.ff b {{ display: block; font-weight: 700; font-size: 9.3pt; margin-bottom: 1.5pt }}
.prec {{ background: #FFF4E5; border-left: 3.4pt solid #F0A030; border-radius: 7pt; padding: 8pt 11pt 9pt 11.3pt; margin-top: 11pt }}
.prec b {{ display: block; color: #B36B00; font-weight: 700; font-size: 9.3pt; margin-bottom: 1.5pt }}
.pie {{ position: absolute; left: 45.35pt; right: 45.35pt; top: 806.5pt; display: flex; justify-content: space-between; font-size: 7.4pt; color: #888888; line-height: 12pt }}
.pie b {{ color: {INK}; font-weight: 700 }}
.pie .n {{ color: #888888 }}
/* portada y páginas de texto */
.portada {{ background: #FBF7F0 }}
.seccion {{ color: #fff }}
"""

def pie(n=None, total=500):
    der = f'<span class="n">{n} / {total}</span>' if n else ''
    return f'<div class="pie"><span><b>Byignis</b> · {total} Actividades de Terapia Ocupacional Infantil</span>{der}</div>'

def pagina_actividad(a, area, total=500):
    c = area['color']
    num = f"{a['n']:03d}"
    mat = ''.join(f'<li>{e(m)}</li>' for m in a['mat'])
    pasos = ''.join(f'<li><span style="background:{c}">{i}</span>{e(p)}</li>' for i, p in enumerate(a['pasos'], 1))
    t1 = tinte(c, .0706)
    return f'''<section class="pag">
<div class="cab"><div class="kick" style="color:{c}">ACTIVIDAD {num}</div><div class="pill" style="background:{c}">{e(area['nombre'])}</div></div>
<h1 class="tit">{e(a['t'])}</h1>
<div class="ilus" style="background:{tinte(c, .0784)}">{a['svg']}</div>
<div class="chips"><div class="chip" style="border-color:{c}"><b>Edad:</b> {e(a['edad'])}</div><div class="chip" style="border-color:{c}"><b>Duración:</b> {e(a['dur'])}</div><div class="chip" style="border-color:{c}"><b>Nivel:</b> {e(a['nivel'])}</div></div>
<h4 style="color:{c}">OBJETIVO</h4><p class="obj">{e(a['obj'])}</p>
<h4 style="color:{c}">MATERIALES</h4><ul class="mat">{mat}</ul>
<h4 style="color:{c}">PASO A PASO</h4><ol class="pasos">{pasos}</ol>
<div class="ff"><div style="background:{t1}"><b style="color:{c}">▼ Más fácil</b>{e(a['facil'])}</div><div style="background:{t1}"><b style="color:{c}">▲ Más difícil</b>{e(a['dificil'])}</div></div>
<div class="prec"><b>⚠ Precaución</b>{e(a['prec'])}</div>
{pie(a['n'], total)}</section>'''
