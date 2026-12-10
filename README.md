# Átomo ocular

Cortometraje generativo de 1 minuto 32 segundos hecho con miles de ojos dibujados en tiempo real. La animación se dibuja en un `<canvas>` de HTML y la música se sintetiza con Web Audio. No usa imágenes, videos ni archivos de audio.

## Escenas

| Tiempo | Escena | Qué pasa |
| --- | --- | --- |
| 0:00 | Título | Un ojo rojo se abre sobre el título. |
| 0:05 | I · Alados | Un enjambre de emoticonos de colores con alas (`:3`, `ˆ-ˆ`, `o_o`…). |
| 0:20 | Transición | Los emoticonos vuelan al centro mientras se abre el túnel de ojos. |
| 0:24 | II · El túnel | Los emoticonos se adentran en un túnel infinito de ojos con un átomo al fondo. |
| 0:40 | Clímax | El ojo central se traga el túnel y la cámara entra por su pupila. |
| 0:46 | III · Girasol | Una espiral de ojos brota desde la oscuridad de la pupila. |
| 1:02 | IV · El círculo | El girasol se pliega en una esfera de ojos que gira. |
| 1:20 | Final | La esfera se reduce a un solo ojo que se cierra. |

## Verlo

Abre `index.html` en un navegador. Pulsa **Activar sonido** para escuchar la música, porque los navegadores no permiten que el audio arranque solo.

Atajos y controles:
- Barra espaciadora: pausa y reproduce.
- Barra de tiempo: adelanta o regresa.
- Botones de capítulo: saltan a cada escena.
- Pantalla completa.

### Publicarlo con GitHub Pages

1. Sube esta carpeta a un repositorio.
2. En el repositorio, ve a **Settings → Pages**.
3. En **Source** elige **Deploy from a branch**, rama `main` y carpeta `/ (root)`.
4. Espera un minuto. El corto quedará en https://metafobian-code.github.io/tasas/.

## Exportarlo a video

El script `herramientas/renderizar_video.py` abre la página en un navegador sin ventana y avanza la película cuadro por cuadro. También genera la banda sonora y une todo en un MP4 de 1920×1080 a 30 fps.

```bash
pip install playwright
playwright install chromium
python herramientas/renderizar_video.py index.html atomo-ocular.mp4
```

Necesita tener [ffmpeg](https://ffmpeg.org/) instalado. Tarda unos 3 o 4 minutos.

Al abrir `index.html?render` la página entra en modo de renderizado: oculta los controles y expone `window.__film.frame(t)` y `window.__film.soundtrack()`.

## Archivos

```
index.html                       El cortometraje completo: animación, música y controles
herramientas/renderizar_video.py Exporta el corto a MP4
```

Si quieres subir el video al repositorio, mejor publícalo como archivo adjunto en una **Release** y no dentro del repositorio, porque pesa unos 60 MB.
