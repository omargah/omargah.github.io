# Página web de Omar García

Se publica con GitHub Pages en https://omargah.github.io

## Cómo actualizarla

1. Edita `trayectoria.json`: cada pestaña, sus grupos, sus entradas y los destacados de la portada. `"actual": true` pone un aro alrededor del icono y agrega la entrada a la lista "Ahora" de Inicio; dentro de la entrada, `"ahora"` cambia el título que sale ahí, y la lista `"ahora"` del inicio del archivo pone el orden. `"tono": "medicina"` pinta de rosa lo que toca salud. `"servicios"` es la sección "Trabajo por proyecto" y `"contacto"` son las opciones de la pestaña Contacto: con `"asunto"` abren un correo, con `"liga"` llevan a otra página (ahí va el canal o la futura página de Hipatia). Un grupo con `"copia"` repite entradas de otra pestaña. En Habilidades, `"lista"` tiene las áreas; cada una lleva sus habilidades en `"sabe"` y enlaces a los trabajos donde se ven en `"ejemplos"`.
2. La presentación, el contacto y la fecha del pie están en `plantilla.html`.
3. Corre `python3 build.py`, que vuelve a escribir `index.html`. No edites `index.html` a mano.

Cada pestaña y cada entrada tienen enlace directo: `/#profesional`, `/#covid`.

`casos-diarios.json` guarda la curva de la portada: casos confirmados de COVID-19 por día en México, del 26 de febrero de 2020 al 24 de junio de 2023, en promedio de siete días. Se leyó de la gráfica del Proyecto Terminal (datos de la DGE), por lo que cada valor es aproximado.

`foto.jpg` es el retrato de Inicio y Contacto. Para cambiarlo, pon otra foto cuadrada con ese mismo nombre.

Las letras son STIX Two Text y Libre Franklin, con licencia SIL Open Font License (carpeta `fonts`).

`dibujos.py` hace las ilustraciones de los trabajos destacados. Si agregas un destacado, necesita su dibujo ahí.

`iconos.py` hace el icono de cada entrada y de cada servicio. Toda entrada necesita su icono ahí y una descripción; si falta algo, `build.py` avisa.

`portadas.py` hace el dibujo de la portada de cada pestaña. Si agregas una pestaña, necesita el suyo ahí.

Colores: azul `#003D79` y oro `#D59F0F` de la UNAM (manual de la Facultad de Medicina), verde `#57A519` de la UAM Iztapalapa (Pantone 369 C, reglas de identidad de la UAM), rosa y morado de la tinción H&E para medicina, y azul de Cherenkov para física. No se usan escudos ni logotipos. Cada pestaña define los suyos al inicio de `plantilla.html`, con versión clara y oscura.
