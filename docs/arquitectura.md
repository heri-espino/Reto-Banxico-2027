# Arquitectura de retobanxico

`retobanxico` es una biblioteca Python para leer series, ajustar modelos y producir figuras. Se instala en modo editable desde la raíz del repositorio. Los cuadernos y el comando `retobanxico-graficas` usan el mismo código que se utiliza para publicar las figuras. [Configuración del paquete](../pyproject.toml)

## Componentes

| Componente | Responsabilidad | Entrada para leer el código |
| --- | --- | --- |
| `extraccion_datos/` | Leer CSV y preparar series temporales para los análisis | [`leer_serie_mensual`](../src/retobanxico/extraccion_datos/series.py) |
| `modelos/` | Cargar insumos específicos, estimar modelos y calcular pronósticos | [Funciones públicas de modelos](../src/retobanxico/modelos/__init__.py) |
| `graficas/` del paquete | Construir figuras de Matplotlib a partir de datos locales y resultados de modelos | [API de gráficas](../src/retobanxico/graficas/__init__.py) y [catálogo y exportación](../src/retobanxico/graficas/catalogo.py) |
| `notebooks/` | Mostrar cómo se importan y combinan las funciones en un análisis | [Cuadernos de ejemplo](../notebooks/README.md) |
| `datos/2024/` y `archivo/2024/` | Conservar series, fuentes históricas y la correspondencia de rutas | [Guía de datos](../datos/README.md) e [inventario](../archivo/2024/inventario.csv) |
| `graficas/` de la raíz | Publicar el catálogo, los PDF y los SVG junto con las imágenes históricas | [Catálogo de publicación](../graficas/README.md) |

Los valores predeterminados de los análisis de 2024 apuntan a `DATOS_2024`, definido desde la ubicación del paquete en el checkout. Los cargadores y generadores que reciben `datos` aceptan un directorio con la misma estructura. Los ajustes de modelos reciben series o tablas ya preparadas. [Rutas del paquete](../src/retobanxico/__init__.py)

## Usar modelos desde Python

```python
from retobanxico.modelos import ajustar_var, cargar_series_var, intervalos_var

series = cargar_series_var()
var = ajustar_var(series)
pronosticos = intervalos_var(var, pasos=12)
```

| Análisis | Funciones | Ejemplo en las figuras |
| --- | --- | --- |
| VAR | `cargar_series_var`, `ajustar_var`, `intervalos_var` | [`g059`](../src/retobanxico/graficas/g059_pronosticos_var.py) |
| Brecha del producto | `ajustar_brecha` | [`g025`](../src/retobanxico/graficas/g025_brecha_producto_mexico.py) |
| Regresión de Markov | `ajustar_regimenes` | [`g060`](../src/retobanxico/graficas/g060_regimenes_inflacion_mexico.py) |
| Curva de Phillips y SARIMAX | `cargar_inflacion_subyacente`, `ajustar_phillips`, `ajustar_sarimax` | [Cuaderno de modelos](../notebooks/02_modelos_2024.ipynb) |

Documenta los insumos, la unidad, la frecuencia y la salida de las funciones nuevas. Si cambias una especificación de 2024, describe el cambio y su efecto sobre la reproducción histórica. [Notas de la migración de 2024](../archivo/2024/README.md)

## De un identificador a una figura

1. Busca el ID en el [catálogo de publicación](../graficas/README.md). Por ejemplo, `g047` lleva al [módulo de inflación anual de México](../src/retobanxico/graficas/g047_inflacion_anual_mexico.py) y a sus dos archivos publicados.
2. El módulo expone `crear(datos)`, que construye un diccionario de nombres a figuras. Los módulos con varias salidas, como `g059`, declaran sus nombres en `SALIDAS`.
3. `crear_figuras("g047")` devuelve los objetos de Matplotlib para explorarlos. El consumidor puede cerrarlos con `plt.close(figura)` al terminar. Usa el nombre completo cuando quieras una salida concreta de un módulo con varias figuras.
4. `exportar_figuras("g047", salida=directorio)` escribe PDF y SVG en subdirectorios del destino y cierra las figuras que genera. La misma operación está disponible mediante `python -m retobanxico.graficas g047 --salida directorio`.

## Qué comprueba la integración continua

[Las pruebas de reproducción](../tests/test_reproduccion.py) comparan el catálogo con las exportaciones versionadas, regeneran los archivos en un directorio temporal, ejecutan ambos cuadernos y verifican las huellas del inventario histórico. También comprueban las observaciones de la curva de rendimientos y comparan el pronóstico VAR con la tabla original de 2024. [Flujo de GitHub Actions](../.github/workflows/verificar.yml)
