"""Genera index.html a partir de trayectoria.json, casos-diarios.json y plantilla.html.

Uso: python3 build.py
"""
import json
import re
from html import escape as e
from pathlib import Path
from urllib.parse import quote

from dibujos import DIBUJOS
from iconos import icono
from portadas import PORTADAS

AQUI = Path(__file__).parent
CORREO = "omargahfis@gmail.com"
ALTO = 1000  # alto interno del dibujo de la curva


def detalle(x):
    """Lo que aparece al expandir una entrada. Vacío si no hay nada que expandir."""
    h = "".join(f"<p>{e(p)}</p>" for p in x.get("parrafos", []))
    if x.get("puntos_titulo"):
        h += f'<h5>{e(x["puntos_titulo"])}</h5>'
    if x.get("puntos"):
        h += "<ul>" + "".join(f"<li>{e(p)}</li>" for p in x["puntos"]) + "</ul>"
    if x.get("grupos"):
        h += f'<h5>{e(x["grupos_titulo"])}</h5>' if x.get("grupos_titulo") else ""
        h += "<dl>" + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in x["grupos"]) + "</dl>"
    if t := x.get("tabla"):
        # Junto a cada porcentaje va su barra, a escala del mayor
        mayor = max(float(b.split()[0]) for _, b in t["filas"])
        filas = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td class="barrita" aria-hidden="true"><i style="width:{float(b.split()[0]) / mayor * 100:.0f}%"></i></td></tr>' for a, b in t["filas"])
        h += f'<table><caption>{e(t["titulo"])}</caption><tbody>{filas}</tbody></table>'
    if x.get("usa"):
        h += f'<p class="usa">Herramientas: {e(x["usa"])}</p>'
    if x.get("enlace"):
        h += f'<p><a href="{e(x["enlace"][1])}">{e(x["enlace"][0])}</a></p>'
    return h


def entrada(x, prefijo=""):
    """Una entrada. Con prefijo es la copia que se muestra también en otra pestaña."""
    cuando = f'<p class="cuando">{e(x["cuando"])}</p>' if x.get("cuando") else ""
    resumen = f'<span class="resumen">{e(x["resumen"])}</span>' if x.get("resumen") else ""
    cabeza = f'<h4>{e(x["que"])}</h4><span class="donde">{e(x["donde"])}</span>{resumen}'
    cuerpo = detalle(x)
    assert cuerpo, f'falta la descripción de {x["id"]}'
    cuerpo = f'<details><summary>{cabeza}</summary><div class="detalle">{cuerpo}</div></details>'
    clases = " ".join(["actual"] * bool(x.get("actual")) + [f"t-{t}" for t in [x.get("tono")] if t])
    clases += " copia" if prefijo else ""
    clase = f' class="{clases.strip()}"' if clases else ""
    return f'<li id="{prefijo}{x["id"]}"{clase}>{cuando}{icono(x["id"])}{cuerpo}</li>'


def grupo(g):
    """Una línea de tiempo con su título. Sin fechas, queda como lista simple."""
    titulo = f'<h3>{e(g["titulo"])}</h3>\n' if g["titulo"] else ""
    clase = "linea" if any("cuando" in x for x in g["entradas"]) else "linea suelta"
    return f'{titulo}<ol class="{clase}">\n' + "\n".join(entrada(x, g.get("prefijo", "")) for x in g["entradas"]) + "\n</ol>"


def panel(p):
    # "copia": entradas de otra pestaña que también se leen aquí
    grupos = [{**g, "entradas": [entradas[i] for i in g["copia"]], "prefijo": "exp-"} if "copia" in g else g for g in p.get("grupos", [])]
    portada = (f'<div class="cielo cubierta"><svg viewBox="0 0 1440 320" aria-hidden="true">{PORTADAS[p["id"]]()}</svg>'
               f'<div class="hoja"><h2>{e(p["titulo"])}</h2></div></div>\n')
    h = ""
    if sum(bool(detalle(x)) for g in grupos for x in g["entradas"]) > 1:
        h = '<button class="todas" hidden>Abrir todo</button>\n'
    h += "\n".join(map(grupo, grupos))
    if p.get("intro"):
        h = f'<p class="intro">{e(p["intro"])}</p>\n<div class="tras-intro">{h}</div>'
    if "lista" in p:
        h += '<dl class="lista">' + "".join(map(area, p["lista"])) + "</dl>"
    if t := p.get("llamada"):
        h += f'<p class="llamada">{e(t[0])} <a class="boton" href="#{t[2]}">{e(t[1])}</a></p>'
    if p.get("contacto"):
        h += f'<div class="saludo"><img class="foto" src="foto.jpg" width="640" height="640" alt="Retrato de Omar García"><p>{e(p["saludo"])}</p></div>'
        h += '<div class="servicios"><ul>' + "".join(map(via, datos["contacto"])) + "</ul></div>"
    return f'<section class="panel" id="p-{p["id"]}" data-panel="{p["id"]}">\n{portada}<div class="hoja cuerpo">\n{h}\n</div></section>'


def ejemplos(ligas=()):
    """Debajo de una habilidad, las entradas donde se ve en uso."""
    return f'<p class="ejemplos">{"".join(f'<a href="{e(u)}">{e(t)}</a>' for t, u in ligas)}</p>' if ligas else ""


def area(a):
    """Un área de Habilidades: cada renglón es una habilidad y lo que sé hacer con ella."""
    filas = "".join(f"<li><b>{e(t)}</b> <span>{e(d)}</span></li>" for t, d in a["sabe"])
    return f'<div><dt>{e(a["area"])}</dt><dd><ul>{filas}</ul>{ejemplos(a.get("ejemplos", ()))}</dd></div>'


def servicio(s):
    """Algo que se puede contratar, con la entrada que lo respalda."""
    return (f'<li class="t-{s.get("tono", "inicio")}">{icono(s["icono"])}<h3>{e(s["titulo"])}</h3><p>{e(s["texto"])}</p>'
            f'<p><a href="#{s["enlace"][1]}">{e(s["enlace"][0])}</a></p></li>')


def via(v):
    """Una forma de contacto: abre un correo con el asunto ya escrito, o lleva a "liga"."""
    liga = v.get("liga") or f'mailto:{CORREO}?subject={quote(v["asunto"])}'
    return (f'<li class="t-{v.get("tono", "inicio")}">{icono(v["icono"])}<h3>{e(v["titulo"])}</h3><p>{e(v["texto"])}</p>'
            f'<p><a class="boton" href="{e(liga)}">{e(v["boton"])}</a></p></li>')


def renglon(id, titulo, texto, color):
    """Un renglón de Inicio que lleva a su entrada. "Ahora" sale solo de las entradas con "actual"."""
    return f'<li class="t-{color}"><a href="#{id}">{icono(id)}<b>{e(titulo)}</b> <span>{e(texto)}</span></a></li>'


def destacado(d):
    """Ilustración, título y frase; todo junto lleva a la entrada."""
    dibujo = DIBUJOS[d["id"]](entradas[d["id"]])
    return (f'<li class="t-{entradas[d["id"]].get("tono", pestana[d["id"]])} d-{d["id"]}"><a href="#{d["id"]}"><svg viewBox="0 0 640 400" aria-hidden="true">{dibujo}</svg>'
            f'<b>{e(d["titulo"])}</b> <span>{e(d["texto"])}</span></a></li>')


casos = json.loads((AQUI / "casos-diarios.json").read_text("utf-8"))
maximo = max(casos)


def curva(serie, paso=1):
    """Trazo de la serie, cerrado por abajo, en la escala de los casos diarios."""
    dias = [*range(0, len(serie) - 1, paso), len(serie) - 1]
    return f"M0 {ALTO}L" + "L".join(f"{i} {ALTO - serie[i] / maximo * ALTO:.0f}" for i in dias) + f"L{len(serie) - 1} {ALTO}Z"


def promedio(serie, ventana):
    """Promedio móvil centrado; dos pasadas para que el trazo salga suave."""
    m = ventana // 2
    for _ in range(2):
        serie = [sum(t := serie[max(0, i - m):i + m + 1]) / len(t) for i in range(len(serie))]
    return serie


datos = json.loads((AQUI / "trayectoria.json").read_text("utf-8"))

entradas = {x["id"]: x for p in datos["pestanas"] for g in p.get("grupos", []) for x in g.get("entradas", [])}
pestana = {x["id"]: p["id"] for p in datos["pestanas"] for g in p.get("grupos", []) for x in g.get("entradas", [])}
for d in datos["destacados"]:
    assert d["id"] in entradas, f'destacado sin entrada: {d["id"]}'

# "ahora" en trayectoria.json solo pone el orden; lo que no esté ahí va al final
orden = {id: i for i, id in enumerate(datos["ahora"])}
ahora = sorted((x for x in entradas.values() if x.get("actual")), key=lambda x: orden.get(x["id"], 99))

html = (AQUI / "plantilla.html").read_text("utf-8")
for clave, valor in {
    "CURVA": curva(casos),
    "CURVA_MES": curva(promedio(casos, 45), 5),
    "CURVA_TRIMESTRE": curva(promedio(casos, 120), 10),
    "CASOS": json.dumps(casos, separators=(",", ":")),
    "PESTANAS": "".join(f'<a href="#{p["id"]}">{e(p.get("pestana", p["titulo"]))}</a>' for p in datos["pestanas"]),
    "PANELES": "\n\n".join(map(panel, datos["pestanas"])),
    "AHORA": "".join(renglon(x["id"], x.get("ahora", x["que"]), x["donde"], x.get("tono", pestana[x["id"]])) for x in ahora),
    "SERVICIOS": "".join(map(servicio, datos["servicios"])),
    "DESTACADOS": "".join(destacado(d) for d in datos["destacados"]),
}.items():
    html = html.replace("{{" + clave + "}}", valor)

# Evita que "COVID-19" se parta en dos renglones dentro del texto
inicio, fin = html.index("<body>"), html.index("<script>")
cuerpo = re.sub(r"(>[^<>]*)COVID-19", r'\1<span class="junto">COVID-19</span>', html[inicio:fin])
(AQUI / "index.html").write_text(html[:inicio] + cuerpo + html[fin:], "utf-8")
print(f"index.html listo, {len(entradas)} entradas")
