# Cuadernos de aprendizaje de MiniNeutron

Esta sección reúne materiales educativos escritos desde la perspectiva de un
estudiante que sigue aprendiendo. Buscan compartir fundamentos, modelos y
preguntas abiertas sin presentar una simulación como medición ni un ejercicio
ideal como caracterización de hardware.

## Volumen I — Del fenómeno físico al dato

El primer volumen introduce instrumentación científica mediante cuatro etapas:
interacción y transferencia de energía, línea base y amplitud, muestreo y ADC,
y trigger con histéresis.

- [Cuaderno PDF](volumen-01/main.pdf)
- [Laboratorio interactivo autocontenido](volumen-01/laboratorio.html)
- [Fuente LaTeX](volumen-01/main.tex)
- [Plantilla visual](volumen-01/nikucode.sty)
- [Revisión y limitaciones](volumen-01/REVISION.md)

El laboratorio funciona como un único archivo HTML, sin frameworks ni recursos
externos. Puede descargarse y abrirse localmente en un navegador con JavaScript.

## Compilar el cuaderno

Desde la raíz del repositorio:

```bash
cd docs/learning/volumen-01
lualatex -interaction=nonstopmode -halt-on-error main.tex
lualatex -interaction=nonstopmode -halt-on-error main.tex
```

Se requieren LuaLaTeX, `fontspec`, TikZ, `tcolorbox` y los demás paquetes
indicados en `nikucode.sty`. El PDF precompilado permite leer el cuaderno sin
instalar TeX.

## Probar el laboratorio

La prueba entregada usa Python, Playwright y Chromium:

```bash
cd docs/learning/volumen-01
python test_lab.py
```

`RESULTADOS.txt` conserva el registro histórico de 50 comprobaciones. La
distinción entre ese registro y las verificaciones reproducidas durante la
integración está documentada en `REVISION.md`.

## Trazabilidad técnica

La rama educativa parte de `main` en `fb20f4d`. Las referencias al DAQ, al
modelo simplificado de respuesta y al pipeline corresponden a esa revisión. El
trabajo posterior de la rama experimental `feat/optical-daq-bench` permanece
separado y puede consultarse en `36a188e`; no fue fusionado para preparar estos
materiales.

## Contribuir y reutilizar

Las correcciones científicas, mejoras de accesibilidad y nuevas preguntas son
bienvenidas mediante issues o pull requests. Conviene explicar qué cambia, qué
evidencia lo respalda y si el ejemplo representa un modelo, una simulación o una
medición.

El repositorio no contiene actualmente una licencia que autorice de forma clara
la reutilización de estos materiales educativos. La elección de licencia queda
pendiente del autor; no debe suponerse una licencia por omisión.
