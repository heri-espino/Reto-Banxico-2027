# Guía para agentes

El repositorio prepara el trabajo del Reto Banxico 2027 y conserva la edición 2024 como referencia reproducible. Queremos usar `retobanxico` como biblioteca Python instalable. Los cuadernos y la terminal llaman a sus funciones mediante importaciones de `retobanxico`.

## Dónde empezar

| Si vas a trabajar en… | Lee primero |
| --- | --- |
| La estructura del paquete o sus interfaces | [Arquitectura de retobanxico](docs/arquitectura.md) |
| Una figura existente | [Catálogo de gráficas](graficas/README.md), que enlaza cada figura con su módulo Python y sus exportaciones |
| Los datos que alimentan una figura | [Índice de insumos por figura](datos/insumos_graficas_2024.csv) |
| Una serie o un archivo histórico | [Guía de datos](datos/README.md) e [inventario de 2024](archivo/2024/inventario.csv) |
| Un cuaderno | [Cuadernos de ejemplo](notebooks/README.md) |
| Diagnosticar un cambio en datos, modelos o gráficas | [Guía de mantenimiento](docs/mantenimiento.md) |
| Un cambio que se publicará en Git | [Guía de contribución](CONTRIBUTING.md) |

## Entorno de trabajo

Usa de preferencia el entorno Conda `retobanxico` con Python 3.13. [`environment.yml`](environment.yml) instala el paquete en modo editable, JupyterLab y las herramientas de verificación. [El README](README.md#entorno-de-trabajo) tiene los comandos para crear y actualizar el entorno. Si Conda ya está configurado y necesitas ejecutar un comando sin activar el entorno, usa `conda run -n retobanxico`.

## Cómo organizar cambios

- Coloca las implementaciones reutilizables en `src/retobanxico/`. Usa `extraccion_datos/` para lectores y preparación de series, `modelos/` para estimación y pronóstico y `graficas/` para visualización.
- Conserva los cuadernos en `notebooks/` como ejemplos, análisis y exploraciones. Mueve al paquete la lógica que deba reutilizarse. Usa la instalación editable para resolver las importaciones.
- Usa rutas relativas al repositorio o parámetros `Path`. Recibe datos y opciones como argumentos cuando sean parte de la operación. Deja las escrituras en disco para las funciones que exportan archivos.
- Para figuras nuevas, usa un identificador estable y descriptivo como `g001_pib_mundial`. Conserva el identificador de una figura existente cuando actualices su código o sus datos.
- Guarda los SVG para Word y los PDF para LaTeX en `graficas/svg/` y `graficas/pdf/`. Versiona ambos formatos junto con su código y actualización del catálogo, para que el asesor pueda usarlos desde GitHub.
- Registra la fuente, frecuencia, unidad y fecha de corte de cada serie nueva. Trata `archivo/2024/` y `datos/2024/` como referencias históricas. Usa el inventario para rastrear las rutas de origen.

## Verificación

Ejecuta las comprobaciones desde la raíz. El flujo de GitHub Actions usa las mismas dependencias de Python y los mismos comandos de verificación.

```bash
ruff check src tests
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Para cambios de figuras, ejecuta primero el identificador afectado con `python -m retobanxico.graficas ID --salida DIRECTORIO` en un directorio temporal. Revisa el PDF y el SVG antes de actualizar los archivos de publicación. En la entrega indica qué verificaste y qué decisiones afectan los resultados.

## Estilo de gráficas

Usa el contexto y la normalización de `src/retobanxico/graficas/estilo.py` mediante la API del catálogo; consulta [la guía de estilo](docs/estilo-graficas.md). Ejecuta `python -m retobanxico.graficas.fuentes` para instalar Poppins antes de verificar. No cambies datos, modelos ni identificadores para un ajuste editorial; conserva las excepciones de ejes justificadas. No ejecutes workflows de contribuciones externas en runners propios.

## Informe Quarto

Para maquetación del informe histórico consulta `informes/2024/quarto/README.md`. El Markdown es fuente única; `preparar.py`, `estilo.tex` y `finalizar_word.py` definen la presentación. No reescribir análisis para cambios editoriales. Verificar los archivos generados y conservar ambos formatos en Git.

## Experimentos de presentación

`experimentos/experiment001-font-size/` compara seis tamaños del cuerpo del informe con Quarto. Conservar los resultados, no sobrescribir el informe canónico hasta que el equipo elija. Revisar el README y las validaciones antes de ejecutar.

La decisión editorial posterior a Experiment001 es cuerpo Poppins 9 pt, notas 7.5 pt y leyendas 8 pt. Mantener justificación sin división automática de palabras en DOCX y PDF. Las bases oficiales prevalecen al preparar la entrega.

Conservar dos ediciones del informe, editorial (9 pt, dos columnas) y entrega (12 pt, una columna, doble espacio, sin encabezados). Seleccionar con RETO_EDICION; ambas usan el mismo Markdown. No duplicar ni reescribir el contenido.

En ambas ediciones las notas textuales se anclan al pie de página (no debajo del último párrafo). Mantener fuentes y notas de gráficas junto a sus figuras. Preservar notas nativas y revisar los resultados de `verificar_notas.py`.

Para cambios de ejes usa `graficas/ejes.py`, conserva cortes reales y datos. El workflow `informe-quarto.yml` reconstruye figuras y ambas ediciones en orden; no ejecutar en paralelo el workflow manual de solo figuras.
