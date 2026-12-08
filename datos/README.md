# Datos

`2024/consolidado/` contiene los insumos del cuaderno consolidado de 2024. `2024/ensayo/` y `2024/ensayo_hector/` guardan los datos de trabajo del ensayo. Los demás subdirectorios contienen variantes de las series de 2024. Los archivos originales mantienen su contenido y codificación, incluso cuando dos variantes tienen encabezados o formatos de fechas distintos.

El [índice de insumos por figura](insumos_graficas_2024.csv) registra los CSV que se leen al ejecutar los generadores de 2024 con sus rutas predeterminadas. Cada fila relaciona el nombre completo de una salida con su módulo Python y un archivo de datos. Las rutas se expresan desde la raíz del repositorio.

El [inventario histórico](../archivo/2024/inventario.csv) registra la ruta anterior, la ruta actual y el SHA-256 de cada archivo. Las tablas originales `predicciones_var.csv`, `pronosticos.csv` y `resultados_causalidad.csv` son resultados de referencia del ajuste de 2024.

Para incorporar datos de una edición posterior, crea un directorio para ese año y documenta la fuente, la unidad, la frecuencia y la fecha de corte de cada serie.
