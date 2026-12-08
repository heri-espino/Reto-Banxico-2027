# Archivo de 2024

El [inventario](inventario.csv) permite localizar archivos que antes estaban mezclados en `graficas/`, `ensayo/` y `folio/`. Las rutas de destino se expresan desde la raíz del repositorio. Las copias idénticas de un mismo tipo comparten una ruta cuando los análisis activos no requieren copias en directorios de datos distintos.

El [cuaderno consolidado](codigo/consolidado/catalogo_graficas_2024.ipynb) fija la numeración principal 1–60. Los scripts, notebooks, ejercicios y el script SARIMA en R se conservan en [`codigo/`](codigo/) con sus contenidos originales. Algunos usan directorios absolutos o dependen del estado de una sesión antigua. Los PNG y JPEG originales están en [`graficas/raster/2024/`](../../graficas/raster/2024/).

## Cambios necesarios para reproducir las figuras

- Cada figura se puede generar sin ejecutar las celdas anteriores. La migración mantiene las series y transformaciones del consolidado y corrige referencias a variables de otras celdas, formatos de fecha y el cruce de las tasas objetivo de México y EUA.
- La descomposición de varianza del VAR, que en el cuaderno compartía el nombre de archivo «Gráfica 60» con el cambio de régimen, se publica como `g059_var_descomposicion_varianza`. La gráfica 60 corresponde a una regresión de Markov de dos regímenes.
- Se incluyen figuras adicionales del ensayo. La curva de rendimientos usa los plazos observados y descarta filas vacías o de separación. El SARIMAX de Python conserva la especificación original y usa Powell para obtener convergencia con los datos archivados. El script R de selección automática de ARIMA permanece en el archivo.
- Las exportaciones usan tipografía incluida en Matplotlib y se regeneran a partir de los datos locales. Las variantes raster conservan su aspecto original.
