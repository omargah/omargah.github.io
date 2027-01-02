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


def ciudad():
    """Profesional: la Ciudad de México al anochecer, con los volcanes al fondo y ventanas encendidas."""
    a = azar(31)
    # Iztaccíhuatl y Popocatépetl, con su nieve
    h = '<path class="q" d="M420 320L600 262 700 232 760 196 800 188 838 160 872 170 912 142 958 150 1000 178 1040 190 1100 176 1180 104 1216 78 1244 76 1280 108 1372 190 1440 226V320Z"/>'
    h += '<path class="r" d="M819 174L838 160 872 170 912 142 958 150 978 163 960 160 944 168 926 157 908 165 888 176 868 176 846 170Z"/><path class="r" d="M1184 101L1216 78 1244 76 1280 108 1264 103 1252 112 1238 99 1222 110 1208 98Z"/>'

    def ventanas(x, y, w, alto, paso=(13, 16), prob=.3, clase="f"):
        """Renglones de ventanas; algunas quedan encendidas."""
        nx, ny = int((w - 8) // paso[0]), int((alto - 8) // paso[1])
        x0 = x + (w - nx * paso[0] + paso[0] - 7) / 2
        return "".join(caja("oro" if next(a) < prob else clase, round(x0 + i * paso[0], 1), y + 10 + j * paso[1], 7, 9) for j in range(ny) for i in range(nx))

    # segunda fila de edificios
    x = -12
    while x < 1440:
        w, sube = 40 + 34 * next(a), max(0, min(1, (x - 500) / 420))
        alto = round(50 + 34 * next(a) + sube * (40 + 56 * next(a)))
        h += caja("r", round(x), 320 - alto, round(w), alto) + ventanas(round(x), 320 - alto, round(w), alto, prob=.1, clase="q")
        x += w + 5 * next(a)
    # primera fila: edificios sencillos, y huecos para los conocidos
    for x, w, alto in ((-8, 74, 44), (72, 52, 66), (130, 88, 38), (224, 46, 74), (276, 92, 50), (374, 58, 82), (438, 80, 54), (524, 54, 88), (584, 84, 66),
                       (760, 62, 118), (930, 58, 142), (1040, 74, 96), (1214, 66, 128), (1388, 60, 112)):
        y = 320 - alto
        h += caja("p", x, y, w, alto) + ventanas(x, y, w, alto)
        if alto > 110:
            h += caja("p", x + w * .2, y - 9, w * .36, 10)
    # Monumento a la Revolución
    h += '<path class="p" d="M676 320V232h74V320h-20v-44a17 17 0 0 0 -34 0v44Z"/><path class="oro" d="M686 232a27 30 0 0 1 54 0Z"/>' + caja("p", 709, 192, 8, 12) + caja("p", 672, 228, 82, 6)
    # Torre Latinoamericana
    h += caja("p", 836, 176, 80, 144) + caja("p", 848, 96, 56, 84) + caja("p", 858, 74, 36, 24) + '<path class="p" d="M866 74h20l-7 -18h-6ZM874 58h4L876.600 4h-1.200Z"/>'
    h += ventanas(836, 180, 80, 140) + ventanas(848, 98, 56, 78) + ventanas(858, 72, 36, 26, prob=1)
    # Ángel de la Independencia
    h += caja("p", 1008, 128, 9, 192) + caja("p", 1001, 300, 23, 20) + caja("p", 1004, 122, 17, 7)
    h += '<path class="oro" d="M1010 122l1 -16h4l1 16ZM1011.500 110q-14 -3 -17 -17q13 2 18 11ZM1014.500 110q14 -3 17 -17q-13 2 -18 11Z"/><circle class="oro" cx="1013" cy="101" r="3.600"/>'
    # Torre Reforma, con su corte inclinado, y Torre Mayor, de frente curvo
    h += '<path class="p" d="M1122 320V98L1204 46V320Z"/>' + "".join(f'<path class="f" d="M1130 {y}L1196 {y - 26}v5L1130 {y + 5}Z"/>' for y in range(124, 318, 24))
    h += '<path class="p" d="M1288 320V92q44 -46 88 0V320Z"/>'
    # en la Torre Mayor, las ventanas encendidas dibujan una cruz
    h += "".join(caja("oro" if (i in (2, 3) and 2 <= j <= 7) or 4 <= j <= 5 and 1 <= i <= 4 else "f", 1295 + i * 13, 98 + j * 16, 7, 9) for j in range(14) for i in range(6))
    return h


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


def cartas():
    """Contacto: un montón de cartas, con sellos de lo que hay en el resto de la página."""
    # el motivo de cada sello, dibujado en un cuadro de 34 x 40 con centro en 0, 0
    corazon = '<path class="blanco" d="M0 11C-15 1 -12 -11 -5.500 -11Q-1 -11 0 -6Q1 -11 5.500 -11C12 -11 15 1 0 11Z"/>'
    celula = '<circle class="blanco" r="12"/><circle class="morado" cx="2" cy="-1" r="5"/>'
    atomo = "".join(f'<ellipse class="orbita" rx="13" ry="5" transform="rotate({g})"/>' for g in (0, 60, 120)) + '<circle class="blanco" r="2.600"/>'
    curva = '<path class="blanco" d="M-14 13Q-6 12 -3 -4T2 -4Q5 12 14 13Z"/>'
    molecula = '<path class="orbita" d="M0 -11L9.500 -5.500V5.500L0 11L-9.500 5.500V-5.500Z"/>' + "".join(f'<circle class="blanco" cx="{x}" cy="{y}" r="3.200"/>' for x, y in ((0, -11), (9.5, 5.5), (-9.5, 5.5)))
    libro = '<path class="blanco" d="M-1 -8Q-7 -12 -13 -9V9Q-7 6 -1 10ZM1 -8Q7 -12 13 -9V9Q7 6 1 10Z"/>'

    def carta(x, y, w, giro, papel, sello, motivo):
        """El frente: orilla de correo aéreo, dirección, sello y matasellos."""
        alto, orilla, n = round(w * .6), 9, int(w // 22)
        paso = w / n
        g = f'<g transform="translate({x} {y}) rotate({giro}) translate({-w / 2:g} 0)">' + caja("sombra", 5, 5, w, alto) + caja(papel, 0, 0, w, alto)
        for k in range(n):
            g += f'<path class="{("rosa", "unam")[k % 2]}" d="M{k * paso + 4:.1f} 0h{paso * .55:.1f}l-4 {orilla}h{-paso * .55:.1f}Z"/>'
        m = int((alto - 20) // 22)
        for k in range(m):
            for lado in (0, w - orilla):
                g += f'<path class="{("unam", "rosa")[k % 2]}" d="M{lado:g} {18 + k * 22}l{orilla} -4v12l{-orilla} 4Z"/>'
        g += "".join(caja("renglon", w * .2, alto * .5 + 17 * k, w * largo, 4) for k, largo in enumerate((.4, .32, .22)))
        sx, sy = w - 44, 46
        g += caja("blanco", sx - 21, sy - 25, 42, 50) + "".join(f'<circle class="{papel}" cx="{sx + i:g}" cy="{sy + j:g}" r="2"/>' for i, j in [(i, j) for i in (-21, 21) for j in range(-21, 25, 7)] + [(i, j) for j in (-25, 25) for i in range(-17, 21, 7)])
        g += caja(sello, sx - 17, sy - 21, 34, 42) + f'<g transform="translate({sx:g} {sy})">{motivo}</g>'
        cx = sx - 46
        g += f'<circle class="matasellos" cx="{cx:g}" cy="{sy + 2}" r="19"/><circle class="matasellos" cx="{cx:g}" cy="{sy + 2}" r="12"/>'
        for k in range(4):  # las ondas del matasellos
            onda = "L".join(f"{cx - 22 - t:.1f} {sy - 10 + k * 8 + 2.4 * sin(t / 5):.1f}" for t in range(0, 52, 2))
            g += f'<path class="matasellos" d="M{onda}"/>'
        return g + "</g>"

    def reverso(x, y, w, giro, papel, tapa, lacre):
        alto = round(w * .6)
        return (f'<g transform="translate({x} {y}) rotate({giro}) translate({-w / 2:g} 0)">' + caja("sombra", 5, 5, w, alto) + caja(papel, 0, 0, w, alto)
                + f'<path class="doblez" d="M0 {alto}L{w * .42:g} {alto * .5:g}M{w} {alto}L{w * .58:g} {alto * .5:g}"/><path class="{tapa}" d="M0 0H{w}L{w * .54:g} {alto * .58:g}q{-w * .04:g} {alto * .05:g} {-w * .08:g} 0Z"/>'
                + f'<circle class="{lacre}" cx="{w / 2:g}" cy="{alto * .56:g}" r="15"/><g transform="translate({w / 2:g} {alto * .56:g}) scale(.62)">{corazon}</g></g>')

    # de derecha a izquierda, para que cada carta deje ver el sello de la que sigue
    h = reverso(1335, 62, 260, 8, "blanco", "crema", "oro") + carta(1120, 52, 260, -6, "crema", "unam", atomo) + reverso(905, 124, 240, -9, "r", "q", "rosa")
    h += carta(1400, 190, 260, -7, "crema", "verde", corazon) + carta(1180, 176, 270, 5, "blanco", "rosa", celula) + reverso(985, 206, 240, -5, "blanco", "crema", "rosa")
    h += carta(770, 200, 240, 6, "crema", "oro", curva) + reverso(585, 236, 220, -6, "r", "q", "oro") + carta(400, 250, 220, 5, "blanco", "cian", molecula)
    h += reverso(215, 268, 210, -6, "blanco", "crema", "rosa") + carta(50, 262, 210, 4, "crema", "verde", libro)
    return h


PORTADAS = {"contacto": cartas, "profesional": ciudad, "academicos": dipolo, "docencia": salon, "personales": vellosidades,
            "formacion": libros, "habilidades": latido, "actividades": vacunas}
