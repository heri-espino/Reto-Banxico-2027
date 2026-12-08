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
| [`.github/`](.github/) | Verificación automática y plantillas para colaborar |

## Reproducir las figuras

Usa Python 3.13 y ejecuta estos comandos desde la raíz del repositorio.

```bash
python -m pip install -e .
python -m retobanxico.graficas --listar
python -m retobanxico.graficas g001 g023b
python -m retobanxico.graficas
```

La última orden reconstruye el catálogo completo con los CSV incluidos. La salida predeterminada es `graficas/pdf/` y `graficas/svg/`. Usa `--salida` para escribir en otro directorio y `--formato png` para obtener una copia PNG.

Para trabajar en Jupyter, instala `python -m pip install -e '.[notebooks]'` y abre [los cuadernos](notebooks/) desde ese mismo entorno.

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para incorporar gráficas y mantener actualizados sus archivos publicados.
