# Mantenimiento del perfil

Guía para mantener el README del perfil. GitHub solo muestra `README.md` en el perfil; esta carpeta no afecta lo que se ve.

## Estructura

| Ruta | Qué es |
|---|---|
| `README.md` | Página del perfil (español). |
| `README.en.md` | Versión en inglés. El botón **English / Español** enlaza una con otra. |
| `assets/<nombre>-<es\|en>-<light\|dark>.svg` | Imágenes generadas por idioma y tema (banner, botones, tarjeta de Solnus, tarjetas de roles y proyectos). **No se editan a mano.** |
| `assets/icons/<tec>-<dark\|light>.svg` | Logos de tecnologías de [skill-icons](https://github.com/tandpfun/skill-icons) (licencia MIT), incrustados en los chips. Para agregar uno: descargar `https://skillicons.dev/icons?i=<tec>&theme=dark` y `&theme=light` y mapearlo en `LOGOS`. |
| `assets/photos/*.jpg` | Fotos del banner (1280×440, JPEG ~60 de calidad). El generador las incrusta en base64 dentro del banner. |
| `scripts/generate_assets.py` | Única fuente de la paleta y del diseño de todas las imágenes. |
| `scripts/validate_readme.py` | Pruebas del README y de los assets. |

## Tareas comunes

**Cambiar colores o textos de las imágenes**

1. Editar las paletas `DARK` y `LIGHT` (o los textos) en `scripts/generate_assets.py`.
2. Ejecutar `python -I scripts/generate_assets.py`.
3. Ejecutar `python -I scripts/validate_readme.py`.
4. Hacer commit de `scripts/` y `assets/` juntos.

**Agregar un proyecto**: añadir la tarjeta en `build()` de `generate_assets.py`, regenerar y referenciarla en el README con un `<picture>` (ver abajo).

**Cambiar las fotos del banner**: guardar la foto recortada en `assets/photos/`, agregarla a `SLIDES` en `generate_assets.py`, regenerar y actualizar los créditos al pie del `README.md`. Usar solo fotos con licencia libre (Wikimedia Commons) y citar autor y licencia.

**Cambiar textos de las imágenes**: todos están en el diccionario `COPY` de `generate_assets.py`, con una entrada `es` y otra `en`. Cambiar siempre los dos idiomas.

**Cambiar textos del README**: editar `README.md` y `README.en.md` a la vez, con el mismo orden de secciones. Hablar de Solnus en prosa y en términos generales: no nombrar clientes, bancos, versiones ni datos internos de la empresa.

## Modo claro y oscuro

Cada imagen usa este patrón. GitHub elige la fuente según el tema del visitante:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ejemplo-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/ejemplo-light.svg">
  <img src="assets/ejemplo-light.svg" alt="Descripción">
</picture>
```

## Reglas aprendidas

- **Nunca comas crudas en `srcset`.** La coma separa candidatos de imagen, y GitHub corta la URL. Usar `%2C` (por ejemplo `skillicons.dev/icons?i=python%2Cts`). El `src` del `<img>` sí acepta comas.
- **Dar `width` y `height` a las imágenes dentro de tablas**, o la celda puede recortarlas. En skillicons: ancho = `(n·300 − 44) · 48 / 256` para `n` íconos a 48 px de alto.
- **GitHub no ejecuta JavaScript.** Toda la animación es CSS dentro de los SVG, y respeta `prefers-reduced-motion`.
- **Los badges de shields.io siempre usan Verdana.** Por eso los botones son SVG propios.
- **Un SVG dentro de `<img>` no carga recursos externos.** Por eso las fotos del banner van en base64 dentro del SVG (unos 290 KB). Tampoco carga fuentes web: `Cormorant Garamond` cae a Georgia.
- **Las ilustraciones de las tarjetas (`ill_*`) y los íconos (`glyph`) son SVG de línea dibujados en el script**, con el color de acento del tema. Mantenerlos discretos: el banner es el protagonista.
- **El texto del banner no se anima.** Algunos visores solo muestran el primer frame; si el nombre tuviera fade-in, aparecería vacío.
- **El botón de correo abre Gmail (`mail.google.com/mail/?view=cm&to=...`)**, no `mailto:`. Un `mailto:` no hace nada si el visitante no tiene una app de correo configurada. La dirección también aparece en texto para copiarla.
- **Sin servicios de estadísticas externos.** `github-readme-stats` y `github-profile-summary-cards` se caían y dejaban imágenes rotas; se quitaron junto con la racha y la serpiente.

## Pruebas

`python -I scripts/validate_readme.py` comprueba:

- el generador reproduce exactamente los assets del repo;
- todos los SVG son XML válido y tienen par claro/oscuro;
- todas las imágenes referenciadas existen y no hay archivos sin usar;
- cada `<picture>` tiene fuente oscura, fuente clara y `alt`, y no hay imágenes sin tema fuera de `<picture>`;
- ningún `srcset` contiene comas crudas;
- todas las imágenes externas responden 200 con tipo imagen;
- todos los links responden. LinkedIn devuelve 999 a los bots y se acepta.

Sale con código 1 si algo falla.

**Prueba visual**: renderizar `https://github.com/jhordycamacas` con Edge headless en ambos temas:

```sh
msedge --headless=new --blink-settings=preferredColorScheme=0 --screenshot=dark.png --window-size=1280,4200 https://github.com/jhordycamacas
```

Usar `preferredColorScheme=1` para el modo claro. Las capturas toman el primer frame de las animaciones: siempre se verá la primera foto (Chimborazo).
