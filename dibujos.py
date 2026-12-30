"""Las ilustraciones de "Trabajos destacados", en SVG de 640 x 400.

Cada función devuelve un dibujo; DIBUJOS dice a qué entrada corresponde cada una.
Los colores salen de plantilla.html: a = blanco, b = color de acento, c = tono medio, f = fondo.
"""


def flujo(x):
    """Automatizar: muchas hojas sueltas entran a un engrane y salen ordenadas."""
    def hoja(cx, cy, giro, clase="a"):
        return (f'<g transform="translate({cx} {cy}) rotate({giro})"><path class="{clase}" d="M-24 -31H12L24 -19V31H-24Z"/>'
                + "".join(f'<path class="raya" d="M-14 {y}H{f}"/>' for y, f in ((-12, 6), (0, 14), (12, 10))) + "</g>")
    h = '<path class="c" d="M0 232H640V400H0Z"/>'
    h += "".join(hoja(*p) for p in ((52, 96, -18), (128, 176, 14), (44, 214, 9), (150, 74, 24), (112, 292, -26), (190, 236, -8), (36, 330, 20)))
    dientes = "".join(f'<path class="b" transform="rotate({k * 36} 320 200)" d="M304 102h32l6 34h-44Z"/>' for k in range(10))
    h += dientes + '<circle class="b" cx="320" cy="200" r="78"/><circle class="f" cx="320" cy="200" r="47"/><path class="a" d="M306 174L346 200 306 226Z"/>'
    return h + "".join(hoja(470 + 62 * c, 108 + 92 * f, 0) for c in range(3) for f in range(3))


def tejido(x):
    """Campo de microscopio: el mismo tejido de muestra que dibuja la app."""
    s = 7
    for letra in "epitelial":
        s = (s * 31 + ord(letra)) % 100000

    def azar():
        nonlocal s
        s = (s * 9301 + 49297) % 233280
        return s / 233280

    celulas = []
    for _ in range(4000):
        cx, cy, giro = 320 + (azar() - .5) * 330, 200 + (azar() - .5) * 330, azar() * 180
        if (cx - 320) ** 2 + (cy - 200) ** 2 < 172 ** 2 and all((cx - a) ** 2 + (cy - b) ** 2 > 27 ** 2 for a, b, _ in celulas):
            celulas.append((cx, cy, giro))
    h = '<clipPath id="visor"><circle cx="320" cy="200" r="160"/></clipPath><circle class="campo-visor" cx="320" cy="200" r="160"/><g clip-path="url(#visor)">'
    for i, (cx, cy, giro) in enumerate(celulas):
        h += f'<ellipse class="{"b" if i % 4 == 0 else "f"}" cx="{cx:.0f}" cy="{cy:.0f}" rx="9.5" ry="6.5" transform="rotate({giro:.0f} {cx:.0f} {cy:.0f})"/>'
    return h + '</g><circle class="aro" cx="320" cy="200" r="172"/>'


def estudiantes(x):
    """Seiscientos puntos, uno por estudiante."""
    return "".join(f'<circle class="{"b" if (i + j) % 3 == 0 else "a"}" cx="{59 + i * 18}" cy="{29 + j * 18}" r="4.5"/>' for j in range(20) for i in range(30))


def campeones(x):
    """Barras con la probabilidad de ser campeón, tomadas de la tabla de la entrada."""
    filas = [(p, float(v.split()[0])) for p, v in x["tabla"]["filas"]]
    h = ""
    for i, (pais, v) in enumerate(filas):
        y, w = 47 + i * 45, v / filas[0][1] * 380
        h += f'<text x="142" y="{y + 23}" text-anchor="end">{pais}</text><path class="{"a" if i == 0 else "b"}" d="M156 {y}H{156 + w:.0f}V{y + 34}H156Z"/>'
        h += f'<text x="{166 + w:.0f}" y="{y + 23}">{v:g} %</text>'
    return h


def epidemia(x):
    """Las tres curvas de un modelo SIR de ejemplo: susceptibles, recuperados e infectados."""
    s, i, r, dt = .995, .005, 0, .1
    pasos = []
    for _ in range(1000):
        nuevos, sanan = .42 * s * i * dt, .12 * i * dt
        s, i, r = s - nuevos, i + nuevos - sanan, r + sanan
        pasos.append((s, i, r))
    xs = [k * 640 / 720 for k in range(0, 721, 8)]
    pt = lambda n: "L".join(f"{u:.0f} {400 - 330 * pasos[int(u / 640 * 760)][n]:.0f}" for u in xs)
    return (f'<path class="c" d="M0 400L{pt(0)}L640 400Z"/><path class="b" d="M0 400L{pt(2)}L640 400Z"/>'
            f'<path class="a" d="M0 400L{pt(1)}L640 400Z"/>')


def tiroides(x):
    """La tiroides sobre la tráquea."""
    h = '<path class="c" d="M276 0h88v400h-88Z"/>' + "".join(f'<path class="f" d="M276 {y}h88v7h-88Z"/>' for y in range(18, 400, 30))
    ala = "M320 232C300 120 236 64 196 84 146 110 152 262 204 318 244 356 292 322 296 276H320Z"
    h += f'<path class="a" d="{ala}"/><path class="a" transform="translate(640 0) scale(-1 1)" d="{ala}"/>'
    s = 11
    puestos = []
    for _ in range(900):  # folículos, como en un corte de tejido
        s = (s * 9301 + 49297) % 233280; u = s / 233280
        s = (s * 9301 + 49297) % 233280; v = s / 233280
        s = (s * 9301 + 49297) % 233280; r = 6 + 9 * s / 233280
        cx, cy = 172 + 116 * u, 104 + 200 * v
        borde = 170 + max(0, cy - 215) * .5
        if borde + r < cx < 246 + (cy - 104) * .22 - r and all((cx - a) ** 2 + (cy - b) ** 2 > (r + q + 4) ** 2 for a, b, q in puestos):
            puestos.append((cx, cy, r))
    return h + "".join(f'<circle class="b" cx="{k:.0f}" cy="{b:.0f}" r="{q:.0f}"/>' for a, b, q in puestos for k in (a, 640 - a))


DIBUJOS = {"covid": epidemia, "iimas": tiroides, "cemex": flujo, "app-histologia": tejido, "prepa7": estudiantes, "mundial": campeones}
