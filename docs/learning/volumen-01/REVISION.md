# Revisión de integración — Volumen I

**Fecha:** 13 de diciembre de 2026

**Base del repositorio:** `main` en `fb20f4d`

**Material recibido:** `/home/minimodecoro/Projects/minineutron-entrega`

## Procedencia e integridad

Durante la integración inicial, los seis materiales definitivos se copiaron sin
modificar su contenido. Estos SHA-256 registran aquel estado de entrega, anterior
a la incorporación de los enlaces públicos:

- `main.tex`: `e07d984ce15fe15d6ad879df824606fbba32635daad073e3204917daf2f4cff0`
- `nikucode.sty`: `e17c5ffa2b057a6a7e9e3d13acb5962019546773bfe072cec570b1e0efb8645f`
- `main.pdf`: `c94c82dc3917e93f99dbe92bf61a86e58f4f29b0da7a7724d49501faeabf9489`
- `laboratorio.html`: `98e19048981d7326b5aaba59a3b0084953ea65c6c360b16e19ad6d8f68318edc`
- `test_lab.py`: `a487814df0ef7f833d2066116e818a8773d8c75bb0bd762b4d9532cf074fb1de`
- `RESULTADOS.txt`: `40d85591cf589755e7885a0dfe42545b4e6beaac0c54b6f1b010be744f18c93c`

La rama experimental `feat/optical-daq-bench` (`36a188e`) no se fusionó ni
modificó. Las referencias educativas al transporte, la respuesta simplificada,
la generación de pulsos, ADC y trigger se contrastaron con los módulos presentes
en la revisión base de `main`. Las cuatro etapas del laboratorio son modelos
independientes: no representan una cadena experimental validada.

## Comprobaciones reproducidas ahora

- **Revisión científica estática: PASS.** Se recalcularon los ejemplos de
  transferencia elástica, línea base/amplitud, cuantización ADC con redondeo al
  par y trigger con histéresis. Se comprobó la separación entre modelos
  sintéticos, simulación y medición física.
- **Estructura HTML: PASS.** Cuatro etapas, identificadores únicos, once
  controles asociados a etiquetas, tres SVG con nombre accesible, enlace de
  salto, reglas adaptables y ausencia de recursos externos de ejecución.
- **Contraste estático: PASS.** Las combinaciones principales de texto, enlaces
  y fondos comprobadas alcanzan al menos 4.5:1.
- **Enlaces locales y artefacto Pages: PASS.** La portada resuelve sus rutas y
  el artefacto preparado contiene únicamente la portada, PDF, laboratorio y dos
  fuentes LaTeX.
- **PDF entregado: PASS de inspección.** Es un PDF 1.7 de 16 páginas A4, con
  texto extraíble. No fue regenerado durante esta revisión.
- **Suite existente de MiniNeutron: PASS.** `python -m unittest discover -s
  tests` ejecutó 17 pruebas sin fallos. No se modificó código científico.

## Evidencia histórica y bloqueos actuales

`RESULTADOS.txt` es un registro histórico proporcionado con la entrega. Aunque
se describió como un conjunto de 50 comprobaciones, el archivo contiene **52
líneas `PASS`**; se conserva literalmente. No se presenta como una reproducción
actual.

La ejecución actual de `python test_lab.py` quedó **BLOCKED** antes de comenzar:
el entorno no tiene el módulo Python `playwright`. Un intento alternativo con el
Chromium instalado también quedó bloqueado por las restricciones de sockets del
sandbox. Por ello no se reproducen aquí la interacción real, descargas, teclado,
reflow ni ausencia de excepciones JavaScript.

Para cerrar la primera edición se incorporaron los enlaces públicos y se compiló
dos veces con LuaLaTeX después de disponer de `texlive-luatex` y
`texlive-fontsrecommended`. El PDF resultante conserva 16 páginas A4, tiene
texto extraíble y contiene enlaces funcionales a la página educativa, el PDF,
el laboratorio y el repositorio. `qpdf --check` no encontró errores de sintaxis
ni de codificación de streams. La revisión visual abarcó las 16 páginas.

## Limitaciones pendientes

- Ejecutar las 52 comprobaciones en un entorno con Playwright y Chromium.
- Una revisión estática no equivale a una auditoría completa con tecnologías de
  asistencia ni a pruebas en navegadores y dispositivos diversos.
- La página educativa, el laboratorio y el PDF fueron publicados mediante
  GitHub Pages y comprobados personalmente en navegador por el autor. Los
  enlaces definitivos quedaron incorporados en `main.tex` y en el PDF compilado.
- Latin Modern Mono no proporciona la forma negrita solicitada; LuaLaTeX usa una
  sustitución tipográfica. No se observaron pérdidas de texto ni problemas de
  composición asociados durante la revisión visual.
- El repositorio no define todavía una licencia clara para reutilizar estos
  materiales; la decisión corresponde al autor.
