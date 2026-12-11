"""Motor de ilustraciones planas en el estilo del libro original (SVG 700x300)."""
import math

PIEL, PELO, PANT, ZAP, OJO = '#F4C9A3', '#4B3B32', '#3F5B8C', '#2F2F3A', '#2F2F3A'
MESA, MESA_B, SUELO, COLCH = '#EAD7BC', '#D8C0A0', '#C9CDD4', '#CFE3F7'
GRIS, AMAR, MADERA, CAJA, CAJA_B = '#9AA3AE', '#F2C94C', '#B98D63', '#F3E3C3', '#D9C08F'
COL = dict(rojo='#E05A47', azul='#3A7CC3', verde='#4E9F3D', amarillo='#F2C94C', mostaza='#C99A1E', morado='#7B5EA7',
           rosa='#D9577A', naranja='#E07A3F', turquesa='#2A9D8F', celeste='#8EC5EA', gris='#9AA3AE', blanco='#FFFFFF')
PAL = ['#E05A47', '#3A7CC3', '#4E9F3D', '#F2C94C', '#7B5EA7', '#E07A3F', '#D9577A', '#2A9D8F']

def svg(*partes):
    return '<svg viewBox="0 0 700 300" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" style="display:block">' + ''.join(partes) + '</svg>'

def suelo(x1=40, x2=660, y=272):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{SUELO}" stroke-width="5" stroke-linecap="round"/>'

def colchoneta(x1, x2, y=272, color=COLCH, h=22):
    return f'<rect x="{x1}" y="{y - h}" width="{x2 - x1}" height="{h}" rx="{h / 2}" fill="{color}"/>'

def cap(x1, y1, x2, y2, w, c):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'

def pt(x, y, ang, l):
    a = math.radians(ang)
    return x + l * math.cos(a), y + l * math.sin(a)

def cabeza(x, y, r, f=1, cara=True, pelo=PELO, expr='feliz'):
    s = f'<circle cx="{x - 3 * f:.1f}" cy="{y - 3:.1f}" r="{r + 1:.1f}" fill="{pelo}"/>'
    s += f'<circle cx="{x + 1.5 * f:.1f}" cy="{y + 1.5:.1f}" r="{r - 1:.1f}" fill="{PIEL}"/>'
    if cara:
        ex, ey = x + r * .42 * f, y - r * .12
        s += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{r * .11:.1f}" fill="{OJO}"/>'
        mx, my = x + r * .5 * f, y + r * .42
        if expr == 'feliz':
            s += f'<path d="M{mx - r * .2 * f:.1f} {my:.1f} Q{mx:.1f} {my + r * .18:.1f} {mx + r * .2 * f:.1f} {my - r * .1:.1f}" fill="none" stroke="{OJO}" stroke-width="{r * .1:.1f}" stroke-linecap="round"/>'
        elif expr == 'o':
            s += f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r * .12:.1f}" fill="{OJO}"/>'
        elif expr == 'soplo':
            s += f'<circle cx="{x + r * .95 * f:.1f}" cy="{my - r * .05:.1f}" r="{r * .14:.1f}" fill="none" stroke="{OJO}" stroke-width="{r * .08:.1f}"/>'
        elif expr == 'lengua':
            s += f'<path d="M{mx - r * .2 * f:.1f} {my:.1f} L{mx + r * .25 * f:.1f} {my:.1f}" stroke="{OJO}" stroke-width="{r * .1:.1f}" stroke-linecap="round"/><ellipse cx="{mx + r * .12 * f:.1f}" cy="{my + r * .14:.1f}" rx="{r * .14:.1f}" ry="{r * .16:.1f}" fill="#E8848C"/>'
    return s

POSES = {
    #        torso, brazo_atras(sup,inf), brazo_frente(sup,inf), pierna_atras(muslo,canilla), pierna_frente
    'parado':       (-90, (100, 95), (80, 85), (93, 90), (87, 90)),
    'brazos_arriba':(-90, (-115, -105), (-65, -75), (95, 90), (85, 90)),
    'brazos_frente':(-90, (20, 5), (0, -5), (93, 90), (87, 90)),
    'brazos_lados': (-90, (180, 185), (0, -5), (100, 92), (80, 88)),
    'caminar':      (-88, (115, 100), (55, 30), (110, 95), (65, 90)),
    'correr':       (-75, (135, 70), (30, -40), (130, 80), (40, 95)),
    'saltar':       (-90, (-125, -110), (-55, -70), (110, 60), (70, 120)),
    'lanzar':       (-85, (150, 170), (-40, -80), (105, 90), (70, 90)),
    'empujar':      (-55, (5, 0), (-5, -10), (120, 95), (75, 90)),
    'un_pie':       (-90, (180, 170), (0, 10), (95, 90), (20, 120)),
    'cuclillas':    (-70, (60, 30), (40, 10), (-20, 100), (-10, 105)),
    'arrodillado':  (-90, (100, 95), (60, 20), (90, 180), (90, 180)),
    'sentado_suelo':(-95, (70, 40), (45, 20), (0, 0), (-5, 5)),
    'sentado_silla':(-92, (60, 10), (30, -10), (0, 90), (5, 92)),
    'gateo':        (180, (88, 92), (92, 88), (92, 180), (88, 180)),
    'boca_abajo':   (180, (178, 178), (172, 172), (0, 0), (-2, -2)),
    'superman':     (180, (195, 200), (190, 195), (-8, -12), (-4, -8)),
    'boca_arriba':  (180, (8, 2), (12, 4), (0, 0), (0, 0)),
    'bicho_bolita': (180, (-70, -95), (-60, -85), (-65, -110), (-55, -100)),
    'puente':       (162, (10, 5), (15, 8), (-25, 90), (-30, 88)),
    'yoga_arbol':   (-90, (-110, -70), (-70, -110), (95, 90), (40, 130)),
    'sentado_piernas_cruzadas': (-92, (75, 25), (55, 15), (8, 172), (-4, 176)),
}

def figura(x, y, pose='parado', f=1, color='#7B5EA7', escala=1.0, tipo='nino', expr='feliz', brazos=None, piernas=None, pelo=PELO, pant=PANT, cara=True):
    """(x, y) = punto de apoyo en el suelo bajo la cadera. f=1 mira a la derecha, -1 a la izquierda."""
    tor, ba, bf, pa, pf = POSES[pose]
    if brazos: ba, bf = brazos
    if piernas: pa, pf = piernas
    k = 1.42 * escala * (1.3 if tipo == 'adulto' else .9 if tipo == 'bebe' else 1)
    L = dict(tor=52, brs=24, bri=22, mus=29, can=29, cab=19, wt=30, wb=11, wp=15)
    if tipo == 'bebe':
        L.update(tor=40, brs=17, bri=15, mus=18, can=17, cab=21, wt=30, wb=11, wp=14)
    if tipo == 'adulto':
        L.update(cab=16)
    L = {kk: v * k for kk, v in L.items()}
    A = lambda a: a if f == 1 else 180 - a
    largo_pierna = L['mus'] + L['can']
    tumbado = pose in ('gateo', 'boca_abajo', 'superman', 'boca_arriba', 'bicho_bolita', 'puente')
    if pose in ('sentado_suelo', 'sentado_piernas_cruzadas'):
        hip = (x, y - L['wp'] / 2)
    elif pose == 'sentado_silla':
        hip = (x, y - largo_pierna * .98)
    elif pose == 'arrodillado':
        hip = (x, y - L['mus'] - L['wp'] / 2)
    elif pose == 'cuclillas':
        hip = (x, y - largo_pierna * .45)
    elif pose == 'gateo':
        hip = (x, y - L['mus'] - L['wp'] / 2)
    elif pose in ('boca_abajo', 'superman', 'boca_arriba'):
        hip = (x, y - L['wt'] / 2)
    elif pose == 'bicho_bolita':
        hip = (x, y - L['wt'] / 2 - 4)
    elif pose == 'saltar':
        hip = (x, y - largo_pierna * .9 - 30 * k)
    else:
        hip = (x, y - largo_pierna)
    neck = pt(*hip, A(tor), L['tor'])
    if pose == 'gateo':
        neck = (hip[0] + f * L['tor'], hip[1] - 4 * k)
    head = pt(*neck, A(tor), L['cab'] * .9)
    if tumbado:
        head = pt(*neck, A(tor), L['cab'] * .95)
        head = (head[0], head[1] - (L['cab'] * .1 if pose in ('boca_abajo', 'boca_arriba', 'bicho_bolita') else L['cab'] * .45 if pose in ('gateo', 'superman') else 0))
    if pose == 'puente':
        hip = (x, y - L['mus'] * .95)
        neck = pt(*hip, A(tor), L['tor'])
        head = pt(*neck, A(tor) + (-8 if f == 1 else 8), L['cab'] * .9)
    sh = pt(*neck, A(tor) + 180, L['tor'] * .1)
    out = []
    def brazo(sup, inf, c):
        e = pt(*sh, A(sup), L['brs']); h = pt(*e, A(inf), L['bri'])
        return cap(*sh, *e, L['wb'], c) + cap(*e, *h, L['wb'], c) + f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="{L["wb"] * .62:.1f}" fill="{PIEL}"/>', h
    def pierna(mu, ca, c):
        kn = pt(*hip, A(mu), L['mus']); ft = pt(*kn, A(ca), L['can'])
        return cap(*hip, *kn, L['wp'], c) + cap(*kn, *ft, L['wp'], c) + f'<circle cx="{ft[0]:.1f}" cy="{ft[1]:.1f}" r="{L["wp"] * .55:.1f}" fill="{ZAP}"/>'
    sombra_b = '#5B6E92' if pant == PANT else pant
    b1, h_atr = brazo(*ba, _osc(color))
    out.append(pierna(*pa, sombra_b))
    out.append(b1)
    out.append(cap(*hip, *neck, L['wt'], color))
    out.append(pierna(*pf, pant))
    out.append(cabeza(*head, L['cab'], f, cara, pelo, expr))
    b2, h_fr = brazo(*bf, color)
    out.append(b2)
    return ''.join(out)

def _osc(hexc, k=.82):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % (int(r * k), int(g * k), int(b * k))

def mano_de(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{PIEL}"/><circle cx="{x - 9:.1f}" cy="{y - 9:.1f}" r="6" fill="{PIEL}"/>'

def brazo_mesa(x0, x1, y1, color, w=26):
    """Brazo que entra desde abajo (vista superior) hasta la mano en (x1, y1)."""
    return cap(x0, 330, x1, y1 + 8, w, color) + f'<ellipse cx="{x1:.1f}" cy="{y1:.1f}" rx="13" ry="16" fill="{PIEL}"/><ellipse cx="{x1 - 3:.1f}" cy="{y1 - 15:.1f}" rx="6" ry="9" fill="{PIEL}"/>'

def mesa(x=170, y=22, w=360, h=262):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h + 30}" rx="14" fill="{MESA}" stroke="{MESA_B}" stroke-width="4"/>'

def papel(x, y, w, h, rot=0, fill='#FFFFFF'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="#DDDDDD" stroke-width="2" transform="rotate({rot} {x + w / 2} {y + h / 2})"/>'

def texto(x, y, t, c='#2F2F3A', s=16, w=700, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-family="NS" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{anchor}">{t}</text>'

def flecha(x1, y1, x2, y2, curva=-40, c='#555A63', w=5):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + curva
    ang = math.atan2(y2 - my, x2 - mx)
    a1 = (x2 - 16 * math.cos(ang - .45), y2 - 16 * math.sin(ang - .45))
    a2 = (x2 - 16 * math.cos(ang + .45), y2 - 16 * math.sin(ang + .45))
    return (f'<path d="M{x1} {y1} Q{mx} {my} {x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{a1[0]:.1f} {a1[1]:.1f} L{x2} {y2} L{a2[0]:.1f} {a2[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

def pelota(x, y, r, c, brillo=True):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
    if brillo: s += f'<circle cx="{x - r * .35:.1f}" cy="{y - r * .35:.1f}" r="{r * .25:.1f}" fill="#fff" opacity=".35"/>'
    return s

def bloque(x, y, s, c, rot=0):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s * .15:.1f}" fill="{c}" transform="rotate({rot} {x + s / 2} {y + s / 2})"/><rect x="{x + s * .2:.1f}" y="{y + s * .2:.1f}" width="{s * .25:.1f}" height="{s * .1:.1f}" rx="2" fill="#fff" opacity=".45" transform="rotate({rot} {x + s / 2} {y + s / 2})"/>'

def vaso_lado(x, y, w, h, c, agua=False):
    s = f'<path d="M{x} {y} L{x + w} {y} L{x + w * .88} {y + h} L{x + w * .12} {y + h} Z" fill="{c}" opacity=".9"/>'
    if agua: s += f'<path d="M{x + w * .05} {y + h * .35} L{x + w * .95} {y + h * .35} L{x + w * .88} {y + h} L{x + w * .12} {y + h} Z" fill="#8EC5EA"/>'
    return s

def vaso_arriba(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="{r * .7:.1f}" fill="#F2F2F2"/>'

def plato(x, y, r, borde='#DDDDDD'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{borde}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="{r * .72:.1f}" fill="none" stroke="#EEEEEE" stroke-width="3"/>'

def bowl_arriba(x, y, r, c):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y}" r="{r * .78:.1f}" fill="#fff" opacity=".85"/>'

def bandeja(x, y, w, h, relleno='#F3E3C3', puntos='#D9C08F', borde='#8EC5EA'):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{relleno}" stroke="{borde}" stroke-width="9"/>'
    for i in range(int(w // 26)):
        for j in range(int(h // 22)):
            s += f'<circle cx="{x + 16 + i * 26 + (j % 2) * 8}" cy="{y + 14 + j * 22}" r="2.6" fill="{puntos}"/>'
    return s

def pinza_ropa(x, y, c, rot=0, l=42):
    return f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 4}" y="{y - l / 2}" width="8" height="{l}" rx="3" fill="{c}"/><circle cx="{x}" cy="{y}" r="3.4" fill="{GRIS}"/></g>'

def crayon(x, y, c, rot=0, l=70):
    return f'<g transform="rotate({rot} {x} {y})"><rect x="{x}" y="{y - 6}" width="{l}" height="12" rx="3" fill="{c}"/><path d="M{x} {y - 6} L{x - 14} {y} L{x} {y + 6} Z" fill="{c}"/></g>'

def lapiz(x, y, rot=0, l=90, c='#F2C94C'):
    return f'<g transform="rotate({rot} {x} {y})"><rect x="{x}" y="{y - 6}" width="{l}" height="12" rx="2" fill="{c}"/><path d="M{x} {y - 6} L{x - 16} {y} L{x} {y + 6} Z" fill="#EAD7BC"/><path d="M{x - 11} {y - 2} L{x - 16} {y} L{x - 11} {y + 2} Z" fill="#2F2F3A"/><rect x="{x + l - 10}" y="{y - 6}" width="10" height="12" fill="#E8A0A0"/></g>'

def tijera(x, y, rot=0, c='#E05A47'):
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x} {y} L{x + 60} {y - 8}" stroke="#9AA3AE" stroke-width="7" stroke-linecap="round"/><path d="M{x} {y} L{x + 60} {y + 8}" stroke="#B8BEC6" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{x - 14}" cy="{y - 12}" r="11" fill="none" stroke="{c}" stroke-width="7"/><circle cx="{x - 14}" cy="{y + 12}" r="11" fill="none" stroke="{c}" stroke-width="7"/></g>')

def carta(x, y, w, h, c='#fff', borde='#DDDDDD', rot=0, contenido=''):
    return f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" stroke="{borde}" stroke-width="3"/>{contenido}</g>'

def forma(tipo, x, y, s, c):
    if tipo == 'circulo': return f'<circle cx="{x}" cy="{y}" r="{s / 2}" fill="{c}"/>'
    if tipo == 'cuadrado': return f'<rect x="{x - s / 2}" y="{y - s / 2}" width="{s}" height="{s}" rx="3" fill="{c}"/>'
    if tipo == 'triangulo': return f'<path d="M{x} {y - s / 2} L{x + s / 2} {y + s / 2} L{x - s / 2} {y + s / 2} Z" fill="{c}"/>'
    if tipo == 'estrella':
        p = []
        for i in range(10):
            r = s / 2 if i % 2 == 0 else s / 4.6
            a = math.radians(-90 + i * 36); p.append(f'{x + r * math.cos(a):.1f},{y + r * math.sin(a):.1f}')
        return f'<polygon points="{" ".join(p)}" fill="{c}"/>'
    if tipo == 'corazon':
        return f'<path d="M{x} {y + s * .4} C{x - s * .7} {y - s * .1} {x - s * .3} {y - s * .6} {x} {y - s * .2} C{x + s * .3} {y - s * .6} {x + s * .7} {y - s * .1} {x} {y + s * .4} Z" fill="{c}"/>'
    if tipo == 'rombo': return f'<path d="M{x} {y - s / 2} L{x + s / 2} {y} L{x} {y + s / 2} L{x - s / 2} {y} Z" fill="{c}"/>'
    return ''

def carita(x, y, r, emo='feliz', c='#F2C94C'):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
    e = r * .32; ey = y - r * .18; w = max(2.5, r * .09)
    if emo == 'enojado':
        s += f'<path d="M{x - e - r * .2} {ey - r * .25} L{x - e + r * .15} {ey - r * .08} M{x + e + r * .2} {ey - r * .25} L{x + e - r * .15} {ey - r * .08}" stroke="#2F2F3A" stroke-width="{w}" stroke-linecap="round"/>'
    s += f'<circle cx="{x - e}" cy="{ey}" r="{r * .09:.1f}" fill="#2F2F3A"/><circle cx="{x + e}" cy="{ey}" r="{r * .09:.1f}" fill="#2F2F3A"/>'
    my = y + r * .35
    if emo == 'feliz': s += f'<path d="M{x - r * .38} {my - r * .08} Q{x} {my + r * .32} {x + r * .38} {my - r * .08}" fill="none" stroke="#2F2F3A" stroke-width="{w}" stroke-linecap="round"/>'
    elif emo == 'triste': s += f'<path d="M{x - r * .35} {my + r * .12} Q{x} {my - r * .22} {x + r * .35} {my + r * .12}" fill="none" stroke="#2F2F3A" stroke-width="{w}" stroke-linecap="round"/>'
    elif emo == 'enojado': s += f'<path d="M{x - r * .3} {my + r * .05} L{x + r * .3} {my + r * .05}" stroke="#2F2F3A" stroke-width="{w}" stroke-linecap="round"/>'
    elif emo == 'miedo': s += f'<ellipse cx="{x}" cy="{my}" rx="{r * .16:.1f}" ry="{r * .22:.1f}" fill="#2F2F3A"/>'
    elif emo == 'calma': s += f'<path d="M{x - r * .25} {my} Q{x} {my + r * .14} {x + r * .25} {my}" fill="none" stroke="#2F2F3A" stroke-width="{w}" stroke-linecap="round"/>'
    elif emo == 'sorpresa': s += f'<circle cx="{x}" cy="{my}" r="{r * .16:.1f}" fill="#2F2F3A"/>'
    return s

def nota(x, y, c='#555A63', s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L0 -34 L18 -40 L18 -8" fill="none" stroke="{c}" stroke-width="4"/><ellipse cx="-5" cy="0" rx="7" ry="5" fill="{c}"/><ellipse cx="13" cy="-7" rx="7" ry="5" fill="{c}"/></g>'

def globo(x, y, r, c):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.18:.1f}" fill="{c}"/><path d="M{x} {y + r * 1.18:.1f} q-6 18 4 34" fill="none" stroke="#9AA3AE" stroke-width="2"/><ellipse cx="{x - r * .35:.1f}" cy="{y - r * .4:.1f}" rx="{r * .18:.1f}" ry="{r * .28:.1f}" fill="#fff" opacity=".35"/>'

def burbuja(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#DFF1FB" stroke="#8EC5EA" stroke-width="2.5"/><circle cx="{x - r * .35:.1f}" cy="{y - r * .35:.1f}" r="{r * .18:.1f}" fill="#fff"/>'

def caja_carton(x, y, w, h, abierta=False):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{CAJA}" stroke="{CAJA_B}" stroke-width="3"/><line x1="{x}" y1="{y + h * .25}" x2="{x + w}" y2="{y + h * .25}" stroke="{CAJA_B}" stroke-width="3"/>'
    if abierta: s += f'<path d="M{x} {y} L{x - w * .18} {y - h * .3} M{x + w} {y} L{x + w * 1.18} {y - h * .3}" stroke="{CAJA_B}" stroke-width="6" stroke-linecap="round"/>'
    return s

def cojin(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h * .45:.1f}" fill="{c}"/>'

def silla(x, y, f=1, c=MADERA):
    return f'<rect x="{x - 22}" y="{y - 62}" width="44" height="8" rx="3" fill="{c}"/>' + cap(x - 18, y - 58, x - 18, y, 6, c) + cap(x + 18, y - 58, x + 18, y, 6, c) + cap(x - 20 * f, y - 62, x - 20 * f, y - 115, 7, c)

def mesa_lado(x, y, w, h=70, c=MADERA):
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="9" rx="3" fill="{c}"/>' + cap(x + 10, y - h, x + 10, y, 7, c) + cap(x + w - 10, y - h, x + w - 10, y, 7, c)

def reloj_arena(x, y, s=1, c='#C99A1E'):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-44" width="44" height="7" rx="3" fill="{MADERA}"/><rect x="-22" y="37" width="44" height="7" rx="3" fill="{MADERA}"/><path d="M-16 -37 L16 -37 L2 0 L16 37 L-16 37 L-2 0 Z" fill="#EEF6FB" stroke="#9AA3AE" stroke-width="3"/><path d="M-9 -20 L9 -20 L1 -2 Z" fill="{c}"/><path d="M-12 35 L12 35 L0 20 Z" fill="{c}"/></g>'

def semaforo(x, y, s=1, activo=None):
    cols = ['#E05A47', '#F2C94C', '#4E9F3D']
    out = f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-70" width="44" height="140" rx="12" fill="#2F2F3A"/>'
    for i, c in enumerate(cols):
        out += f'<circle cx="0" cy="{-44 + i * 44}" r="16" fill="{c}" opacity="{1 if activo in (None, i) else .25}"/>'
    return out + '</g>'

def termometro(x, y, nivel=.5, s=1):
    cols = ['#4E9F3D', '#F2C94C', '#E07A3F', '#E05A47']
    out = f'<g transform="translate({x} {y}) scale({s})"><rect x="-18" y="-110" width="36" height="200" rx="18" fill="#fff" stroke="#9AA3AE" stroke-width="4"/>'
    for i, c in enumerate(cols):
        out += f'<rect x="-9" y="{60 - i * 42}" width="18" height="40" fill="{c}" opacity="{1 if i / 3 <= nivel + .01 else .2}"/>'
    return out + f'<circle cx="0" cy="98" r="24" fill="#4E9F3D"/></g>'

def libro(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/><rect x="{x + w * .08:.1f}" y="{y + 3}" width="{w * .9:.1f}" height="{h - 6}" rx="3" fill="#fff" opacity=".9"/><rect x="{x + w * .14:.1f}" y="{y + h * .2:.1f}" width="{w * .6:.1f}" height="6" rx="3" fill="{c}" opacity=".6"/><rect x="{x + w * .14:.1f}" y="{y + h * .35:.1f}" width="{w * .45:.1f}" height="6" rx="3" fill="{c}" opacity=".4"/>'

def espejo(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * .45:.1f}" fill="#DFF1FB" stroke="{MADERA}" stroke-width="8"/><path d="M{x + w * .25:.1f} {y + h * .3:.1f} L{x + w * .5:.1f} {y + h * .15:.1f}" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'

def botella(x, y, h, c, tapa='#3A7CC3', liquido=None):
    w = h * .38
    s = f'<rect x="{x - w / 2:.1f}" y="{y - h * .78:.1f}" width="{w:.1f}" height="{h * .78:.1f}" rx="{w * .25:.1f}" fill="{c}" opacity=".55"/>'
    if liquido: s += f'<rect x="{x - w / 2:.1f}" y="{y - h * .45:.1f}" width="{w:.1f}" height="{h * .45:.1f}" rx="{w * .25:.1f}" fill="{liquido}"/>'
    s += f'<rect x="{x - w * .22:.1f}" y="{y - h:.1f}" width="{w * .44:.1f}" height="{h * .2:.1f}" rx="3" fill="{tapa}"/>'
    return s

def fruta(tipo, x, y, s=1):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if tipo == 'manzana': g += '<circle cx="0" cy="0" r="20" fill="#E05A47"/><path d="M0 -18 q4 -10 10 -12" stroke="#6B4F2A" stroke-width="3" fill="none"/><ellipse cx="9" cy="-24" rx="7" ry="4" fill="#4E9F3D"/>'
    elif tipo == 'platano': g += '<path d="M-26 -6 Q0 30 28 -10 Q2 14 -26 -6 Z" fill="#F2C94C" stroke="#D9AE2A" stroke-width="3"/>'
    elif tipo == 'zanahoria': g += '<path d="M-28 -4 L24 -10 L24 4 Z" fill="#E07A3F"/><path d="M24 -8 l12 -8 M24 -3 l14 0 M24 2 l12 8" stroke="#4E9F3D" stroke-width="4" stroke-linecap="round"/>'
    elif tipo == 'brocoli': g += '<rect x="-5" y="0" width="10" height="22" rx="4" fill="#8BC27A"/><circle cx="-10" cy="-4" r="11" fill="#4E9F3D"/><circle cx="8" cy="-6" r="12" fill="#4E9F3D"/><circle cx="0" cy="-14" r="11" fill="#5DAE4B"/>'
    elif tipo == 'fresa': g += '<path d="M-16 -6 Q0 34 16 -6 Q0 -14 -16 -6 Z" fill="#E05A47"/><path d="M-10 -9 L0 -16 L10 -9" stroke="#4E9F3D" stroke-width="5" fill="none" stroke-linejoin="round"/><circle cx="-5" cy="4" r="1.6" fill="#F2C94C"/><circle cx="5" cy="8" r="1.6" fill="#F2C94C"/><circle cx="0" cy="-1" r="1.6" fill="#F2C94C"/>'
    elif tipo == 'pan': g += '<rect x="-24" y="-18" width="48" height="36" rx="14" fill="#E8C9A0" stroke="#C9A06A" stroke-width="4"/>'
    elif tipo == 'uva': g += ''.join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#7B5EA7"/>' for dx, dy in [(-8, -8), (6, -8), (-1, 2), (-12, 4), (10, 4), (-4, 13), (6, 14)])
    elif tipo == 'naranja': g += '<circle cx="0" cy="0" r="19" fill="#E07A3F"/><ellipse cx="4" cy="-20" rx="6" ry="3.5" fill="#4E9F3D"/>'
    elif tipo == 'pepino': g += '<rect x="-26" y="-9" width="52" height="18" rx="9" fill="#4E9F3D"/><circle cx="-10" cy="-2" r="2" fill="#8BC27A"/><circle cx="6" cy="2" r="2" fill="#8BC27A"/>'
    return g + '</g>'

def cuchara(x, y, rot=0, c='#9AA3AE'):
    return f'<g transform="rotate({rot} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="13" ry="9" fill="{c}"/><rect x="{x + 10}" y="{y - 3}" width="52" height="6" rx="3" fill="{c}"/></g>'

def pajita(x1, y1, x2, y2, c='#E05A47'):
    return cap(x1, y1, x2, y2, 7, c) + cap(x1, y1, x2, y2, 2.5, '#fff')

def cuerda(puntos, c='#C99A1E', w=5):
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in puntos)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def onda(x1, y, x2, amp=14, per=50, c='#E05A47', w=6):
    d = f'M{x1} {y}'; x = x1; s = 1
    while x < x2:
        d += f' q{per / 4} {-amp * s} {per / 2} 0'; x += per / 2; s *= -1
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'

def nube_txt(x, y, t, c='#555A63'):
    return texto(x, y, t, c, 17, 700)

def tablero_cuadricula(x, y, n, s, celdas=None, borde='#C9CDD4'):
    out = f'<rect x="{x}" y="{y}" width="{n * s}" height="{n * s}" fill="#fff" stroke="{borde}" stroke-width="3"/>'
    for i in range(1, n):
        out += f'<line x1="{x + i * s}" y1="{y}" x2="{x + i * s}" y2="{y + n * s}" stroke="{borde}" stroke-width="2"/><line x1="{x}" y1="{y + i * s}" x2="{x + n * s}" y2="{y + i * s}" stroke="{borde}" stroke-width="2"/>'
    for (i, j, c) in (celdas or []):
        out += f'<rect x="{x + i * s + 3}" y="{y + j * s + 3}" width="{s - 6}" height="{s - 6}" rx="3" fill="{c}"/>'
    return out

def cesta(x, y, w, h, c='#D9A066'):
    s = f'<path d="M{x} {y} L{x + w} {y} L{x + w * .9} {y + h} L{x + w * .1} {y + h} Z" fill="{c}"/>'
    for i in range(1, 4):
        s += f'<line x1="{x + w * .05 * i / 1.5}" y1="{y + h * i / 4}" x2="{x + w - w * .05 * i / 1.5}" y2="{y + h * i / 4}" stroke="#B87F45" stroke-width="3"/>'
    return s

def campana(x, y, s=1, c='#C99A1E'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 18 Q-26 -26 0 -28 Q26 -26 26 18 L32 26 L-32 26 Z" fill="{c}"/><circle cx="0" cy="32" r="7" fill="{c}"/><rect x="-5" y="-38" width="10" height="12" rx="4" fill="{c}"/></g>'

def linterna_luz(x, y, x2, y2):
    return f'<path d="M{x} {y - 8} L{x2} {y2 - 40} L{x2} {y2 + 40} L{x} {y + 8} Z" fill="#F2C94C" opacity=".35"/><rect x="{x - 40}" y="{y - 10}" width="44" height="20" rx="6" fill="#3A7CC3"/>'

def ojo_grande(x, y, s=1, c='#3A7CC3'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q0 -32 40 0 Q0 32 -40 0 Z" fill="#fff" stroke="#2F2F3A" stroke-width="4"/><circle cx="0" cy="0" r="14" fill="{c}"/><circle cx="0" cy="0" r="6" fill="#2F2F3A"/></g>'

def hoja(x, y, w, h, extra=''):
    return papel(x, y, w, h) + extra
