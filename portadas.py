"""Las portadas de las pestañas, en SVG de 1440 x 320.

Cada dibujo nace de algo que está en esa pestaña y se apoya en el borde de la página,
igual que la curva de Inicio. PORTADAS dice qué dibujo lleva cada pestaña.
Colores (en plantilla.html): p = papel, q y r = tonos de la pestaña, f = su fondo;
los demás se llaman por su nombre (oro, verde, rosa, cian, unam, blanco, morado).
A la izquierda y arriba va el título: ahí los dibujos quedan bajos.
"""
from math import cos, exp, pi, sin


def azar(semilla):
    """Números al azar que siempre salen iguales, para que el dibujo no cambie en cada corrida."""
    while True:
        semilla = (semilla * 9301 + 49297) % 233280
        yield semilla / 233280


def caja(clase, x, y, w, h):
    return f'<path class="{clase}" d="M{x:g} {y:g}h{w:g}v{h:g}h{-w:g}Z"/>'


def puerto():
    """Profesional: un tren de contenedores que llega a un puerto con grúa y barco."""
    # detrás del tren, la red de rutas: también es una red neuronal, con un camino encendido
    capas = [[(60 + 150 * c, 205 + (k - (n - 1) / 2) * 30) for k in range(n)] for c, n in enumerate((2, 3, 4, 3, 2, 1))]
    camino = [1, 0, 2, 1, 0, 0]
    h = "".join(f'<path class="ruta" d="M{x:g} {y:g}L{u:g} {v:g}"/>' for a, b in zip(capas, capas[1:]) for x, y in a for u, v in b)
    h += '<path class="ruta encendida" d="M' + "L".join("{:g} {:g}".format(*capas[c][k]) for c, k in enumerate(camino)) + '"/>'
    h += "".join(f'<circle class="{"oro" if k == camino[c] else "r"}" cx="{x:g}" cy="{y:g}" r="5.5"/>' for c, capa in enumerate(capas) for k, (x, y) in enumerate(capa))
    for i in range(5):  # tren
        x = -70 + i * 160
        for k, clase in ((2, ("oro", "p", "verde", "r", "oro")[i]), (77, ("p", "rosa", "oro", "p", "cian")[i])):
            h += caja(clase, x + k, 258, 71, 39) + "".join(caja("f", x + k + j, 264, 2, 27) for j in (12, 24, 36, 48, 60))
        h += caja("p", x, 299, 150, 6)
        h += caja("p", x + 140, 298, 32, 5) + "".join(f'<circle class="p" cx="{x + k}" cy="311" r="9"/>' for k in (24, 48, 102, 126))
    alturas = [1, 2, 4, 5, 6, 5, 4, 2, 1]  # la forma de una distribución normal
    for c, n in enumerate(alturas):  # contenedores
        # los blancos forman una cruz
        cruz = lambda k: c == 4 or c in (3, 5) and k in (2, 3)
        h += "".join(caja("blanco" if cruz(k) else ("oro", "rosa", "r", "verde", "cian")[(c * 3 + k * 2) % 5], 948 + c * 42, 238 - k * 20, 39, 17) for k in range(n))
    h += '<path class="p" d="M912 258H1328V122h-10v-10h66v10h-8V246h54L1402 320H938Z"/>'
    h += "".join(caja("f", 1336, y, 32, 7) for y in (134, 156, 178)) + caja("f", 930, 274, 484, 3)
    # grúa: patas, pluma y tirantes
    h += caja("p", 838, 74, 8, 246) + caja("p", 896, 74, 8, 246) + caja("p", 838, 186, 66, 6) + caja("p", 806, 70, 330, 9)
    h += '<path class="trazo" d="M871 74V22L1120 72M871 22L1000 72M871 22L812 72M842 190L900 78"/>'
    return h + '<path class="trazo" d="M1050 78V112"/>' + caja("p", 1030, 112, 40, 17)


def dipolo():
    """Académicos: líneas de campo de un dipolo magnético, r = L sen²θ. Solo la mitad de arriba."""
    h = ""
    for L in (560, 440, 335, 248, 182, 132, 94, 65, 43):
        for lado in (-1, 1):
            puntos = [(1080 + lado * L * sin(t) ** 3, 320 - L * sin(t) ** 2 * cos(t)) for t in (pi / 2 * i / 60 for i in range(61))]
            h += '<path class="campo" d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in puntos) + '"/>'
    return h + '<path class="rosa" d="M1056 320a24 24 0 0 1 24-24v24Z"/><path class="oro" d="M1080 296a24 24 0 0 1 24 24h-24Z"/>'


def salon():
    """Docencia: un salón lleno, visto desde atrás. Algunos levantan la mano."""
    a, h, n = azar(11), "", 0
    for clase, r, paso, y in (("q", 17, 62, 196), ("r", 22, 82, 232), ("p", 29, 112, 268)):
        x = -20 - paso * next(a)
        while x < 1480:
            cx, cy = x + (next(a) - .5) * paso * .2, y + (next(a) - .5) * r * .7
            if next(a) < .17 and x > 560:
                s = 1 if next(a) < .5 else -1
                h += f'<path class="{clase} brazo" d="M{cx + s * r * 1.35:.0f} {cy + r * 2:.0f}L{cx + s * r * 1.75:.0f} {cy + r * .5:.0f} {cx + s * r * 1.5:.0f} {cy - r * 1.35:.0f}" stroke-width="{r * .62:.0f}"/>'
            h += f'<circle class="{clase}" cx="{cx:.0f}" cy="{cy:.0f}" r="{r}"/><path class="{clase}" d="M{cx - r * 1.8:.0f} 320V{cy + r * 2.1:.0f}q0 {-r * .95:.0f} {r * 1.1:.0f} {-r * .95:.0f}h{r * 1.4:.0f}q{r * 1.1:.0f} 0 {r * 1.1:.0f} {r * .95:.0f}V320Z"/>'
            if clase == "p":  # varios de la primera fila llevan estetoscopio al cuello
                n += 1
                if n % 3 == 2:
                    h += f'<path class="unam brazo" d="M{cx - 25:.0f} {cy + 35:.0f}Q{cx:.0f} {cy + 60:.0f} {cx + 25:.0f} {cy + 35:.0f}" stroke-width="5"/>'
            x += paso
    return h


def vellosidades():
    """Personales: vellosidades del intestino, con su fila de núcleos, como en una lámina de Histología."""
    a, h = azar(5), ""
    alto = lambda x: 74 + 150 * max(0, min(1, (x - 560) / 520))
    for x in range(-30, 1480, 118):  # al fondo
        t = 320 - alto(x) * (1.06 + .16 * next(a))
        h += f'<path class="q" d="M{x} 320V{t + 40:.0f}a40 40 0 0 1 80 0V320Z"/>'
    for x in range(-96, 1480, 118):
        t, r = 320 - alto(x) * (.78 + .3 * next(a)), 48
        cx = x + r
        h += f'<path class="celula" d="M{x} 320V{t + r:.0f}a{r} {r} 0 0 1 {2 * r} 0V320Z"/>'
        h += f'<path class="centro" d="M{cx - 15} 320V{t + r:.0f}a15 15 0 0 1 30 0V320Z"/>'
        nucleos = [(cx + r2 * lado, y, 90) for lado in (-1, 1) for r2 in (28,) for y in range(int(t + r) + 9, 322, 12)]
        nucleos += [(cx - 28 * cos(g), t + r - 28 * sin(g), 180 + g * 180 / pi) for g in (pi * k / 7 for k in range(0, 8))]
        for nx, ny, g in nucleos:
            giro = 0 if g == 90 else g
            h += f'<ellipse class="morado" cx="{nx:.1f}" cy="{ny:.1f}" rx="6.2" ry="3.3" transform="rotate({giro:.0f} {nx:.1f} {ny:.1f})"/>'
    return h


def libros():
    """Formación: un estante de libros con un microscopio."""
    a, h, x = azar(23), "", -10
    while x < 1440:
        w, sube = 20 + 30 * next(a), max(0, min(1, (x - 520) / 420))
        alto = 78 + 40 * next(a) + sube * (70 + 45 * next(a))
        clase, y, tipo = ("p", "p", "oro", "unam", "verde", "p", "rosa", "oro", "cian", "unam")[int(next(a) * 10)], 320 - alto, next(a)
        inclinado = 960 < x < 1000
        if 1080 < x < 1270:  # el hueco del microscopio
            x = 1270
            continue
        g = f'<g transform="rotate(-11 {x:.0f} 320)">' if inclinado else "<g>"
        g += caja(clase, round(x), round(y), round(w), round(alto) + 12)
        if tipo < .45:
            g += caja("f", round(x), round(y + 16), round(w), 4) + caja("f", round(x), round(y + 26), round(w), 4)
        elif tipo < .75 and w > 30:
            g += caja("f", round(x + w / 2 - 4), round(y + 20), 8, round(alto * .42))
        h += g + "</g>"
        x += w + (4 if not inclinado else 5)
    m = '<path class="blanco" d="M1100 320v-12q0 -8 8 -8h136q8 0 8 8v12Z"/><path class="brazo blanco-l" d="M1150 300h50q42 -20 42 -72t-46 -78" stroke-width="17"/>'
    m += caja("blanco", 1112, 254, 92, 9) + caja("rosa", 1132, 249, 44, 5) + caja("oro", 1146, 276, 26, 24)
    m += '<g transform="rotate(-24 1160 170)">' + caja("blanco", 1143, 108, 34, 92) + caja("oro", 1143, 128, 34, 7) + caja("blanco", 1149, 76, 22, 32) + caja("blanco", 1143, 68, 34, 11) + caja("blanco", 1149, 204, 22, 26) + "</g>"
    return h + m + '<circle class="oro" cx="1229" cy="228" r="11"/>'


def latido():
    """Habilidades: la señal de un osciloscopio, con la forma de un latido."""
    # posición, ancho y alto de las ondas P, Q, R, S y T
    partes = ((-52, 13, .16), (-11, 4, -.12), (0, 5.5, 1), (12, 5, -.2), (62, 20, .27))
    h = ""
    for clase, ancho, alto, base in (("r", 5, .62, 74), ("oro", 2.3, .8, 58), ("p", 1, 1, 54)):  # atrás, el mismo latido suavizado
        puntos = []
        for x in range(0, 1441, 3):
            sube = max(0, min(1, (x - 420) / 640))
            t = (x - 100) % 208 - 104
            v = sum(m * exp(-((t - c - k) / s / ancho) ** 2 / 2) for c, s, m in partes for k in (-208, 0, 208))
            puntos.append((x, 320 - base - alto * (44 + 165 * sube) * v))
        h += f'<path class="{clase}" d="M0 320L' + "L".join(f"{x} {y:.0f}" for x, y in puntos) + 'L1440 320Z"/>'
    return h


def vacunas():
    """Actividades: frascos de vacuna y una jeringa, por la campaña de vacunación de 2021."""
    a, h, x = azar(8), "", 24
    while x < 1440:
        sube = max(0, min(1, (x - 540) / 460))
        w = 58 + 20 * sube
        alto = 74 + 20 * next(a) + sube * (62 + 44 * next(a))
        y, cuello, tapa = 320 - alto, w * .52, ("rosa", "oro", "cian", "verde", "blanco")[int(next(a) * 5)]
        cx, nivel = x + w / 2, y + alto * (.2 + .25 * next(a))
        if not 1000 < cx < 1175:  # aquí va la jeringa
            h += f'<path class="vidrio" d="M{x:.0f} 330V{y + 14:.0f}q0 -14 14 -14h{w - 28:.0f}q14 0 14 14V330Z"/>'
            h += f'<path class="liquido" d="M{x + 5:.0f} 330V{nivel:.0f}h{w - 10:.0f}V330Z"/>'
            h += caja("vidrio", round(cx - cuello / 2), round(y - 9), round(cuello), 10)
            h += caja("blanco", round(cx - cuello * .68), round(y - 20), round(cuello * 1.36), 13) + caja(tapa, round(cx - cuello * .8), round(y - 31), round(cuello * 1.6), 12)
            h += caja("blanco", round(x), round(y + alto * .42), round(w), round(alto * .34)) + caja(tapa if tapa != "blanco" else "r", round(x), round(y + alto * .42), round(w), 6)
            h += "".join(caja("f", round(x + 9), round(y + alto * .42 + 14 + 8 * k), round(w * (.6 - .2 * k)), 2.5) for k in range(2))
        x += w + 20
    # jeringa: aguja hacia arriba, con una gota
    g = '<g transform="translate(1068 34) rotate(9 0 320)">'
    g += caja("blanco", -1.5, 34, 3, 60) + '<path class="blanco" d="M-6 108L-4 92H4L6 108Z"/>' + '<path class="vidrio" d="M-21 118q0 -10 10 -10h22q10 0 10 10V268H-21Z"/>'
    g += caja("oro", -16, 128, 32, 82) + caja("unam", -17, 210, 34, 12) + caja("blanco", -5, 222, 10, 110) + caja("blanco", -38, 266, 76, 9)
    g += "".join(caja("blanco", 6 if k % 2 else 0, 134 + 15 * k, 15 if k % 2 else 21, 2.5) for k in range(9))
    return h + g + '<path class="oro" d="M0 8q7 10 0 15 -7 -5 0 -15Z"/></g>'


def neuronas():
    """Contacto: neuronas que se tocan. El punto de contacto entre dos es una sinapsis."""
    a, h, cuerpos = azar(41), "", ""

    def rama(clase, x, y, g, largo, grueso, n):
        u, v = x + largo * cos(g), y - largo * sin(g)
        s = f'<path class="{clase} brazo" d="M{x:.0f} {y:.0f}Q{(x + u) / 2 + 9 * (next(a) - .5):.0f} {(y + v) / 2 + 9 * (next(a) - .5):.0f} {u:.0f} {v:.0f}" stroke-width="{grueso:.1f}"/>'
        if n == 0:
            return s + f'<circle class="{clase}" cx="{u:.0f}" cy="{v:.0f}" r="{grueso * 1.1:.1f}"/>'
        return s + "".join(rama(clase, u, v, g + lado * (.32 + .28 * next(a)), largo * (.66 + .14 * next(a)), grueso * .66, n - 1) for lado in (-1, 1))

    for clase, lista in (("q", ((250, 292, 15, 34), (560, 268, 18, 44), (875, 232, 22, 58), (1210, 214, 24, 62))),
                         ("p", ((90, 306, 17, 30), (400, 300, 20, 38), (715, 274, 25, 52), (1045, 250, 31, 66), (1375, 240, 33, 66)))):
        previo = None
        for x, y, r, largo in lista:
            for k in range(6):
                h += rama(clase, x, y, .25 + k * .53 + .2 * (next(a) - .5), largo, r * .46, 3 if largo > 40 else 2)
            h += f'<path class="{clase} brazo" d="M{x} {y}C{x + 6} {y + 50} {x - 14} 330 {x + 8} 345" stroke-width="{r * .5:.0f}"/>'
            if previo:  # el axón llega casi hasta la siguiente
                px, py = previo
                h += f'<path class="{clase} brazo" d="M{px} {py}C{px + 90} {py + 48} {x - 120} {y + 62} {x - r - 26} {y + 12}" stroke-width="{r * .2:.1f}"/><circle class="{"oro" if clase == "p" else "rosa"}" cx="{x - r - 20}" cy="{y + 10}" r="{r * .27:.1f}"/>'
            previo = (x, y)
            cuerpos += f'<circle class="{clase}" cx="{x}" cy="{y}" r="{r}"/><circle class="{"rosa" if clase == "p" else "f"}" cx="{x}" cy="{y}" r="{r * .42:.0f}"/>'
        h, cuerpos = h + cuerpos, ""
    return h


PORTADAS = {"contacto": neuronas, "profesional": puerto, "academicos": dipolo, "docencia": salon, "personales": vellosidades,
            "formacion": libros, "habilidades": latido, "actividades": vacunas}
