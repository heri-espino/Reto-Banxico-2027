# Contribuir

Trabaja de preferencia en el [entorno Conda `retobanxico`](README.md#entorno-de-trabajo). El entorno instala el paquete en modo editable. Importa las funciones de la biblioteca desde los cuadernos y conserva la lógica reutilizable en `src/retobanxico/`. [Arquitectura del paquete](docs/arquitectura.md)

## Figuras

1. Mantén un identificador por figura. Usa nombres descriptivos en minúsculas como `g001_pib_mundial` y añade una letra para paneles de una misma figura, como `g023a` y `g023b`.
2. Coloca la lógica en `src/retobanxico/graficas/`. Expón `crear(datos)` con un diccionario de nombres a objetos `matplotlib.figure.Figure`. Si el módulo produce varias salidas, declara sus nombres en `SALIDAS`.
3. Mantén la lectura y transformación de series reutilizable en `extraccion_datos/` y los ajustes econométricos en `modelos/`. En un cuaderno importa esas funciones con `from retobanxico…`. Incluye la procedencia, frecuencia, unidad y fecha de corte de las series nuevas en el directorio de datos correspondiente.
4. Ejecuta `python -m retobanxico.graficas <id>`. Abre el PDF y el SVG y verifica escalas, leyendas y rango temporal. Actualiza el [catálogo](graficas/README.md) y versiona los dos formatos junto con el código que los genera. Si agregas una figura de 2024 o cambias los CSV que consume, actualiza el [índice de insumos](datos/insumos_graficas_2024.csv).

## Verificación

```bash
ruff check src tests
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

GitHub Actions ejecuta las mismas comprobaciones. La prueba de reproducción exporta a una carpeta temporal y comprueba que el catálogo y los archivos publicados tengan las mismas entradas.
