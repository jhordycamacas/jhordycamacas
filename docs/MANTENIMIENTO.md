# Mantenimiento del perfil

Guía para mantener el README del perfil. GitHub solo muestra `README.md` en el perfil; esta carpeta no afecta lo que se ve.

## Estructura

| Ruta | Qué es |
|---|---|
| `README.md` | Página del perfil. |
| `assets/*-light.svg`, `assets/*-dark.svg` | Imágenes generadas (banner, títulos, botones, tarjetas). **No se editan a mano.** |
| `scripts/generate_assets.py` | Única fuente de la paleta y del diseño de todas las imágenes. |
| `scripts/validate_readme.py` | Pruebas del README y de los assets. |
| `.github/workflows/snake.yml` | Genera la serpiente de contribuciones a diario en la rama `output`. |

## Tareas comunes

**Cambiar colores o textos de las imágenes**

1. Editar las paletas `DARK` y `LIGHT` (o los textos) en `scripts/generate_assets.py`.
2. Ejecutar `python -I scripts/generate_assets.py`.
3. Ejecutar `python -I scripts/validate_readme.py`.
4. Hacer commit de `scripts/` y `assets/` juntos.

**Agregar un proyecto**: añadir la tarjeta en `build()` de `generate_assets.py`, regenerar y referenciarla en el README con un `<picture>` (ver abajo).

Los colores que **no** salen del script:

- Serpiente: parámetros `color_snake` y `color_dots` en `.github/workflows/snake.yml`.
- Typing, stats y racha: parámetros en las URLs del `README.md`.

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
- **Servicios externos:**
  - `github-readme-stats.vercel.app` está pausado (`DEPLOYMENT_PAUSED`). Se reemplazó por `github-profile-summary-cards` con los temas `merko` (oscuro) y `vue` (claro).
  - Ese servicio devuelve 200 aunque el tema no exista; hay que verificar los colores, no el código HTTP.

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

Usar `preferredColorScheme=1` para el modo claro. Las capturas toman el primer frame de las animaciones: textos tenues en el banner, el typing o la racha no son un error.
