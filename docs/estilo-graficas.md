# Estilo editorial de gráficas

Referencia: Banco de México, Informe Trimestral enero–marzo de 2026, gráfica de indicadores PMI en página impresa 5 (página PDF 17). El PDF usa Calibri; por solicitud del equipo se adopta Poppins de Google Fonts. Los colores de referencia observados incluyen negro, azul y rojo primarios, verde #00B050, violeta #7030A0 y azul #0070C0. Los ejes tienen trazos de aproximadamente 0.75 pt y las series de aproximadamente 1 pt.

- Sin cuadrícula; fondo blanco; spines izquierdo e inferior, salvo ejes secundarios o ejes ocultos deliberadamente.
- Ticks exteriores. Se alinean los extremos automáticos de escalas numéricas lineales a los ticks principales cuando es razonable; fechas con corte real, categorías, ejes compartidos, escalas no lineales y límites explícitos conservan sus dominios.
- No se interpolan ni suavizan las series. Conservar discontinuidades, guiones, marcas, etiquetas, unidades, intervalos y colores semánticos. La paleta se aplica a series por defecto y normaliza algunos colores heredados; paletas de bandas y colores explícitos especiales se conservan. Las leyendas no tienen marco; el emplazamiento heredado se conserva para evitar oclusión y preservar composiciones multipanel.
- Poppins Regular/Bold/Italic/BoldItalic: descarga desde una revisión fija de Google Fonts, validada por huella Git, con licencia OFL en caché local. No se instala a nivel del sistema. Los SVG mantienen texto como contornos vectoriales y los PDF incrustan fuentes TrueType.
- Se aplican los cambios a todas las salidas a través de crear_figuras/exportar_figuras. Los módulos históricos de archivo/2024 no se modifican.

## Bootstrap y reproducción

El workflow dedicado de Windows usa las etiquetas self-hosted, Windows, X64, reto-banxico. Busca una instalación funcional de Conda existente y crea o actualiza únicamente el entorno `retobanxico`. Si no existe Conda, instala Miniforge en un prefijo aislado bajo `LOCALAPPDATA`, con versión fija y SHA256 verificado. No modifica base, perfiles ni otros entornos. Registra Poppins y comprueba el entorno. El workflow de regeneración llama al bootstrap y ejecuta pruebas antes de regenerar las figuras publicadas. No se ejecuta para pull requests externos. Las salidas se publican como artefacto de Actions y se versionan en la rama de trabajo cuando se habilita la publicación. El runner se selecciona por etiquetas, no por el nombre de la máquina.

Localmente:

```sh
conda env create -f environment.yml
conda activate retobanxico
python -m retobanxico.graficas.fuentes
ruff check src tests
python -m unittest discover -s tests -v
python -m retobanxico.graficas
```

Revisar visualmente cada salida antes de aprobar el PR, en especial leyendas extensas, ejes dobles, fechas parciales, barras, rupturas de eje y paneles de modelos. La equivalencia estilística con el informe es aproximada, no una reproducción exacta de la composición tipográfica ni un cambio de metodología.

### Incidencia del primer bootstrap

La ejecución [48917089186](https://github.com/heri-espino/Reto-Banxico-2027/actions/runs/48917089186) falló con código 2 al intentar instalar Miniforge en un directorio `miniconda3` no vacío. La CI Linux pasó. Se reemplazó el instalador incondicional por `.github/scripts/bootstrap-windows.ps1`, que reutiliza Conda cuando existe y evita sobrescribir instalaciones previas. El nuevo flujo debe superar las pruebas de Windows antes de publicar las exportaciones.

### Incidencia del segundo bootstrap

La ejecución [48922337236](https://github.com/heri-espino/Reto-Banxico-2027/actions/runs/48922337236) no llegó a ejecutar el script: `pwsh: command not found`. Se establece `shell: powershell` (Windows PowerShell 5.1), sin depender de PowerShell 7. Se agrega diagnóstico de versión, descarga compatible con PowerShell 5.1, UTF-8 con BOM en el script y escritura sin BOM en GITHUB_ENV. El entorno se ejecuta mediante su prefijo absoluto para no depender de la activación ni de PATH. La regeneración sigue condicionada a las pruebas.
