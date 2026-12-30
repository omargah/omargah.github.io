"""Un icono por entrada, en SVG de 48 x 48. Va dentro de un círculo, como el campo de un microscopio.

ICONOS usa el mismo id que la entrada en trayectoria.json.
Colores (en plantilla.html): a = figura, b = acento, c = tono de la pestaña, f = fondo del círculo,
l = línea del color de la figura, lb = línea de acento, lf = línea del color del fondo.
"""
from math import cos, pi, sin


def d(clase, trazo):
    return f'<path class="{clase}" d="{trazo}"/>'


def o(clase, x, y, r):
    return f'<circle class="{clase}" cx="{x:g}" cy="{y:g}" r="{r:g}"/>'


def virus():
    h = o("a", 24, 24, 8.5)
    for k in range(8):
        g = pi * k / 4 + .2
        x, y = cos(g), sin(g)
        h += d("l", f"M{24 + 8 * x:.1f} {24 + 8 * y:.1f}L{24 + 13 * x:.1f} {24 + 13 * y:.1f}") + o("b" if k % 2 else "a", 24 + 14 * x, 24 + 14 * y, 2.3)
    return h + o("f", 21, 22, 1.7) + o("f", 27, 21, 1.3) + o("f", 25, 28, 1.7)


def balon():
    p = [(24 + 4.6 * sin(2 * pi * k / 5), 24 - 4.6 * cos(2 * pi * k / 5)) for k in range(5)]
    q = [(24 + 14 * sin(2 * pi * k / 5), 24 - 14 * cos(2 * pi * k / 5)) for k in range(5)]
    h = o("a", 24, 24, 14) + d("f", "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z")
    for (x, y), (u, v) in zip(p, q):
        h += d("lf", f"M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}") + o("f", u, v, 2.8)
    return h


def engrane():
    dientes = "".join(f'<path class="a" transform="rotate({k * 45} 24 24)" d="M21 10h6v6h-6Z"/>' for k in range(8))
    return dientes + o("a", 24, 24, 10.5) + o("f", 24, 24, 6.5) + d("b", "M22 20.5l5.5 3.5-5.5 3.5Z")


ICONOS = {
    # Profesional
    "cemex": d("a", "M10 18.5L24 12l14 6.500V33L24 39.500 10 33Z") + d("lf", "M10.500 19L24 25l13.500-6M24 25v14") + d("b", "M16 15.800l14 6.400v6l-3.600-1.700v-2.700L12.600 17.300Z"),
    "colgate": d("a", "M10 12h28v19H10Z") + d("f", "M15 27v-5h4v5ZM22 27v-8h4v8Z") + d("b", "M29 27V16h4v11Z") + d("l", "M18 38l6-7 6 7"),
    "lcl": d("l", "M24 8v5M13 19l11-6 11 6") + d("a", "M8 19h32v15H8Z") + d("lf", "M13 22v9M18 22v9M30 22v9M35 22v9") + d("b", "M22 19h4v15h-4Z"),
    "ecu": d("b", "M16 19h7.500v6H16ZM24.500 19H32v6h-7.500ZM20 12h7.500v6H20Z") + d("a", "M8 26h32l-5 8.500H14Z") + d("l", "M10 39q3.500-3 7 0t7 0 7 0 7 0"),
    # Académicos
    "covid": virus(),
    "iimas": d("b", "M21 9h6v30h-6Z") + d("lf", "M20 13h8M20 17h8M20 35h8") + d("a", "M21 25c-2-9-6-13-9-9-3 5-2 15 3 18 4 1.500 6-1 6-4h6c0 3 2 5.500 6 4 5-3 6-13 3-18-3-4-7 0-9 9Z"),
    "retinoblastoma": d("a", "M7 24q17-18 34 0-17 18-34 0Z") + o("f", 24, 24, 7.5) + o("b", 24, 24, 3.6),
    "cadera": d("lb", "M8.500 17.500A9.500 9.500 0 0 1 22 7.500") + o("b", 18, 16, 6) + d("a", "M21 19l3-3 6 5c3 2.500 3 6 2 10l-2.500 10h-3L25 30l-6-8Z"),
    "fortran": d("a", "M11 34V26q6-13 13-8t13-5v21Z") + d("lf", "M17.500 14v20M24 14v20M30.500 14v20") + d("lb", "M11 26q6-13 13-8t13-5") + d("l", "M8 37.500h32"),
    "graficas": d("l", "M24 24C20 11 8 14 8 24s12 13 16 0c4-13 16-10 16 0s-12 13-16 0ZM24 24c-3-6-9-5-9 0s6 6 9 0c3-6 9-5 9 0s-6 6-9 0Z") + o("b", 24, 24, 3.6),
    # Docencia
    "hipatia": d("a", "M24 9l13 7.500v15L24 39l-13-7.500v-15Z") + d("lf", "M24 13.500l9 5.200v10.600l-9 5.200-9-5.200V18.700Z") + d("b", "M21 18.500l9 5.500-9 5.500Z"),
    "hipatia-2020": d("a", "M12 12h24v18H12ZM8 32h32l-2 4H10Z") + d("lb", "M18 21l4.500 4.500L31 17"),
    "prepa7": o("b", 13.5, 20, 4) + d("b", "M6.500 34q0-9 7-9t7 9Z") + o("b", 34.5, 20, 4) + d("b", "M27.500 34q0-9 7-9t7 9Z") + o("a", 24, 17.5, 5.2) + d("a", "M14.500 36q0-12 9.500-12t9.500 12Z"),
    "asesorias": d("a", "M10 11h28v20H25l-7 6v-6h-8Z") + d("lf", "M27 15.500c-4-2-4 1.500-3.500 6s.500 7-3.500 5"),
    "particular": d("a", "M13 9v28h28Z") + d("f", "M18.500 31.500v-9l9 9Z") + d("b", "M7 9h4v28H7Z"),
    "pilares": d("a", "M24 9l16 8.500H8ZM9 35h30v3.500H9ZM11 19.500h4.500V33H11ZM32.500 19.500H37V33h-4.500Z") + d("b", "M18 19.500h4.500V33H18ZM25.500 19.500H30V33h-4.500Z"),
    "guia": d("lb", "M12 34q12 8 24 0") + d("a", "M24 8.500a9.500 9.500 0 0 1 9.500 9.500c0 6.500-9.500 16-9.500 16s-9.500-9.500-9.500-16A9.500 9.500 0 0 1 24 8.500Z") + o("f", 24, 18, 3.8),
    # Personales
    "app-histologia": '<rect class="a" x="14.500" y="8" width="19" height="32" rx="3.500"/>' + o("celula", 24, 22.5, 7.5) + o("morado", 25.2, 21.8, 3.1) + d("f", "M20 34h8v1.800h-8Z"),
    "mundial": balon(),
    # Formación
    "medicina": d("l", "M13 11v7.500a7 7 0 0 0 14 0V11M20 25.500V30a7 7 0 0 0 14 0v-3.500") + o("b", 34, 23, 4.2) + o("f", 34, 23, 1.5) + o("a", 13, 11, 2) + o("a", 27, 11, 2),
    "fisica": d("l", "M6 27l12-4") + d("a", "M24 11l12.500 22h-25Z") + d("lb", "M31 23l11 1") + d("lrosa", "M32.500 26l9.500 3") + d("lverde", "M34 29l7 4.500"),
    "prepa": d("a", "M23 16.500c-4-3-8.500-4-13.500-3.500v19c5-.500 9.500.500 13.500 3.500ZM25 16.500c4-3 8.500-4 13.500-3.500v19c-5-.500-9.500.500-13.500 3.500Z") + d("b", "M30 11h4.500v11l-2.250-2-2.250 2Z"),
    "auxilios": d("l", "M18 17v-4.500h12V17") + '<rect class="a" x="9.500" y="17" width="29" height="19" rx="2.500"/>' + d("f", "M22 20.500h4v4h4v4h-4v4h-4v-4h-4v-4h4Z"),
    "curso-instagram": d("a", "M10 11h28v20H25l-7 6v-6h-8Z") + d("b", "M24 27.500c-8-5-7-11-3.500-11 2 0 3 1.300 3.500 2.300.500-1 1.500-2.300 3.500-2.300 3.500 0 4.500 6-3.500 11Z"),
    "curso-negocios": d("l", "M24 33V20") + d("a", "M24 24c-8 1-12-3-12-10 8-1 12 3 12 10ZM24 20c0-7 4-10 11-9 0 7-4 10-11 9Z") + '<ellipse class="b" cx="24" cy="35" rx="11" ry="3.600"/>',
    "curso-ventas": d("lb", "M18.500 20v-4a5.500 5.500 0 0 1 11 0v4") + d("a", "M12 18h24l2 19H10Z") + o("f", 18.5, 22, 1.4) + o("f", 29.5, 22, 1.4),
    "curso-redes": d("l", "M15 24L32 14M15 24l17 10") + o("a", 15, 24, 5.5) + o("b", 33, 14, 4.6) + o("b", 33, 34, 4.6),
    "curso-ingles": d("b", "M20 19h20v14h-4v5l-6-5H20Z") + d("a", "M8 10h22v15H18l-6 5v-5H8Z") + o("f", 14, 17.5, 1.5) + o("f", 19, 17.5, 1.5) + o("f", 24, 17.5, 1.5),
    # Actividades
    "vacunacion": '<g transform="rotate(45 24 24)">' + d("l", "M24 33v9M19 7h10M24 7v7") + d("a", "M19 14h10v19H19Z") + d("b", "M21 21h6v10h-6Z") + d("l", "M16.500 14h15") + "</g>",
    "carrera": d("a", "M10 13h28v22H10Z") + '<text class="f" x="24" y="30.500" text-anchor="middle">50</text>' + o("b", 13, 16, 1.4) + o("b", 35, 16, 1.4) + o("b", 13, 32, 1.4) + o("b", 35, 32, 1.4),
    "mueac": d("lb", "M29 20q0-7-6-8") + o("b", 21.5, 11.5, 2.8) + d("a", "M11 20h26l-3.500 7h-19ZM20 27h8v9h-8ZM15 36h18v3H15Z"),
    # Servicios de Inicio
    "servicio-automatizar": engrane(),
    "servicio-datos": d("l", "M10 11v26h29") + d("lb", "M14 29h5l2.500-4 3 7L29 15l3.500 16 2-4H39"),
    "servicio-ciencia": d("a", "M19 9h10v3h-1.500v8L37 36q1 3-2 3H13q-3 0-2-3l9.500-16v-8H19Z") + d("b", "M17.500 29h13l4 7h-21Z") + o("a", 22, 33, 1.5) + o("a", 27, 31.5, 1.1),
}


def icono(id):
    return f'<svg class="ic" viewBox="0 0 48 48" aria-hidden="true">{ICONOS[id]}</svg>'
