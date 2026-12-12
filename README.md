# Reto Banxico 2027

Repositorio de trabajo del equipo. La edición 2024 se conserva como referencia, con sus datos, modelos, figuras y entregables.

## Material para el asesor

El [catálogo de gráficas](graficas/README.md) enlaza cada figura con su código y con dos archivos listos para usar. Descarga el **SVG para Word** o el **PDF para LaTeX**. Los dos formatos están versionados en Git.

[Entrega de 2024 y anexos](informes/2024/folio/trabajo_final_y_anexos/) · [Documentos editables](informes/2024/folio/documentos_editables/) · [Bibliografía](bibliografia/)

## Estructura

| Carpeta | Contenido |
| --- | --- |
| [`datos/`](datos/) | Series de 2024 y sus versiones de trabajo |
| [`graficas/`](graficas/) | Catálogo, PDF, SVG e imágenes originales |
| [`informes/`](informes/) | Ensayo, folio, anexos, presentaciones e informes de referencia |
| [`src/retobanxico/`](src/retobanxico/) | Paquete Python con gráficas, modelos y lectura de datos |
| [`notebooks/`](notebooks/) | Cuadernos que importan el paquete para explorar figuras y modelos |
| [`archivo/2024/`](archivo/2024/) | Código histórico e inventario de rutas y archivos de 2024 |
| [`docs/`](docs/) | Arquitectura del paquete y puntos de entrada al código |
| [`.github/`](.github/) | Verificación automática y plantillas para colaborar |

Para trabajar con un agente, empieza por [AGENTS.md](AGENTS.md). La [guía de arquitectura](docs/arquitectura.md) explica cómo encajan la lectura de datos, los modelos, las gráficas y los cuadernos.

## Entorno de trabajo

El entorno preferido es Conda `retobanxico` con Python 3.13. Ejecuta estos comandos desde la raíz del repositorio.

```bash
conda env create --file environment.yml
conda activate retobanxico
python -m retobanxico.graficas.fuentes
```

[`environment.yml`](environment.yml) instala el paquete en modo editable, JupyterLab y las herramientas de verificación. Para actualizar un entorno que ya existe, usa `conda env update --file environment.yml`.

Si ya tienes otro entorno de Python 3.13, puedes instalar el mismo paquete y sus extras con `python -m pip install -e '.[notebooks,verificacion]'`.

## Reproducir las figuras

Con el entorno activo, ejecuta las órdenes desde la raíz.

```bash
python -m retobanxico.graficas --listar
python -m retobanxico.graficas g001 g023b
python -m retobanxico.graficas
```

La última orden reconstruye el catálogo completo con los CSV incluidos. La salida predeterminada es `graficas/pdf/` y `graficas/svg/`. Usa `--salida` para escribir en otro directorio y `--formato png` para obtener una copia PNG.

Para trabajar en Jupyter, ejecuta `jupyter lab` en el mismo entorno y abre [los cuadernos](notebooks/).

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para incorporar gráficas y mantener actualizados sus archivos publicados.

## Estilo editorial y runner

Las figuras del catálogo usan [el estilo inspirado en Banxico](docs/estilo-graficas.md). Instala Poppins antes de generar figuras, también si utilizas pip. El flujo específico de Windows inicializa el entorno y valida el catálogo sin permisos de administrador.
