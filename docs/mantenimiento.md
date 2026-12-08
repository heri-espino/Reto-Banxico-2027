# Mantenimiento y diagnóstico

Las órdenes de esta guía se ejecutan desde la raíz del repositorio con el [entorno Conda `retobanxico`](../README.md#entorno-de-trabajo) creado.

## Investigar una figura

1. Identifica la figura en el [catálogo](../graficas/README.md). Abre el módulo Python y localiza los archivos que lee en el [índice de insumos](../datos/insumos_graficas_2024.csv). Un módulo con varias salidas, como el VAR, comparte sus insumos entre esas salidas.
2. Reproduce el resultado en un directorio temporal. Este ejemplo genera la figura de inflación anual de México.

   ```bash
   git status --short
   rg '^g047_' datos/insumos_graficas_2024.csv
   salida="$(mktemp -d)"
   MPLBACKEND=Agg conda run -n retobanxico python -m retobanxico.graficas g047 --salida "$salida"
   ```

3. Compara el resultado con la versión publicada. Revisa la cobertura temporal, la unidad, la leyenda y las anotaciones. Si cambian los valores, compara primero las series que recibe la función y después el cálculo del modelo o de la figura.
4. Regenera en la carpeta de publicación cuando el cambio esté verificado. Si la figura usa otros CSV, actualiza el índice de insumos junto con el [catálogo](../graficas/README.md).

## Investigar una serie o un modelo

| Síntoma | Qué revisar |
| --- | --- |
| Una serie desaparece, cambia de nivel o tiene huecos | Fechas antes y después de combinar las tablas, valores faltantes y unidades. Distingue variaciones mensuales, trimestrales y anuales antes de cambiar una transformación. |
| Falla la lectura de un CSV | La ruta entregada al cargador, el encabezado, la codificación y el formato de fecha del archivo concreto. Busca su ruta de origen en el [inventario de 2024](../archivo/2024/inventario.csv). |
| Cambia un pronóstico | La muestra efectiva, la frecuencia y el orden de las variables del modelo. Para el VAR, compara con [la tabla histórica](../datos/2024/consolidado/predicciones_var.csv) con la prueba indicada abajo. |
| Falla la verificación del inventario | La ruta reportada, su estado en Git y la huella SHA-256 registrada. Verifica los cambios locales antes de editar la referencia histórica. |

Para ejecutar solo la comparación del VAR, usa la prueba existente.

```bash
MPLBACKEND=Agg conda run -n retobanxico python -m unittest discover -s tests -k test_var_coincide_con_tabla_original -v
```

Para compartir una revisión, deja el ID afectado, los insumos y la fecha de corte, el comando que reproduce el resultado y la comprobación que hiciste. [Guía de contribución](../CONTRIBUTING.md)
