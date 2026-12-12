# Informe histórico 2024 — Quarto

El documento fuente es `folio_2954713.markdown` (Markdown de Quarto). Editar ese archivo, no los entregables ni el QMD temporal. El DOCX original se conserva sin cambios en `../folio/documentos_editables/folio_2954713.docx`; su SHA256 coincide con el archivo aportado por el equipo. `migrar.py` permite reproducir la conversión inicial desde el XML del Word, incluidas las cajas de texto flotantes que Pandoc puede omitir, 60 gráficas numeradas (63 paneles) y 53 notas al pie.

La numeración del informe no siempre coincide con los identificadores del catálogo: el script documenta las correspondencias especiales (12–15, 23, 32–33, 44–45, 59–60). El gráfico adicional de expectativas con escala alternativa se conserva como PNG histórico sin número. Las figuras numeradas se toman de los SVG/PDF actualizados de la biblioteca, no se cambia la muestra de 2024. Se eliminan marcadores residuales de campos Word y dos restos de edición aislados ("dd", "Canadá."). Los gráficos se reordenan dentro de cada grupo flotante por su número original, no se reescribe el análisis. Se preservan ambas propuestas contradictorias de política monetaria del archivo editable original; el equipo debe decidir cuál corresponde a su versión final. Algunas referencias múltiples y referencias inconsistentes del texto original quedan literales. La bibliografía y anexos originales se conservan en su carpeta existente.

La maquetación editorial (no oficial) sigue la referencia visual del Informe Trimestral julio–septiembre 2026: dos columnas de flujo real, Poppins 9 pt en texto, interlineado sencillo, texto justificado, encabezados azul oscuro, folio arriba en el margen exterior, número de página abajo en el margen exterior (impar derecha, par izquierda), pie centrado, secciones principales desde nueva página, notas al pie y fuentes de gráficos a 7.5 pt, leyendas a 8 pt. La primera sección comparte página con el título. Los tres grupos multipanel se apilan dentro de una columna para preservar legibilidad. El PDF usa archivos Poppins verificados por fontspec y el DOCX se normaliza después de Pandoc para asegurar estilos, columnas y tamaños; la fuente debe instalarse en cada equipo que abra Word. No se incluye tipografía en el repositorio. No es una plantilla oficial 2027 ni una actualización de coyuntura. El límite de 5 MB deberá comprobarse antes de una entrega real. No se afirma equivalencia visual exacta con el Word histórico.

## Reproducción local

Desde esta carpeta, con el entorno retobanxico activo y Quarto instalado:

```powershell
python -m pip install python-docx==1.2.0 pymupdf==1.26.7
# Ejecutar una sola vez para migración inicial (sobrescribe Markdown).
python migrar.py
python preparar.py docx
quarto render folio_2954713.qmd --to docx
python finalizar_word.py
python preparar.py pdf
quarto render folio_2954713.qmd --to pdf
python verificar.py
```

El flujo `informe-quarto.yml` compila ambos formatos en el runner Windows, publica artefactos y versiona las salidas en la rama de trabajo. El verificador registra estructura, fuentes PDF, tamaños y vistas previas del PDF en el artefacto. La paginación de Word puede diferir y debe comprobarse en Word con Poppins instalado antes de aprobar el PR. El diseño de dos columnas, cuerpo de 9 pt y espaciado sencillo es una variante editorial, no una declaración de cumplimiento de las bases de 2026 (12 pt e interlineado doble).

## Decisión editorial tras Experiment001

Se eligió Poppins 9 pt. Se mantienen los títulos principales y las gráficas. Las notas de gráfica y al pie usan 7.5 pt, los títulos de gráfica 8 pt. Word desactiva autoHyphenation y activa suppressAutoHyphens, con wordWrap=0; XeLaTeX usa penalizaciones 10000 para guiones automáticos y explícitos, y espacio elástico. Se conservan los guiones ortográficos y los textos históricos; en casos excepcionales (URL, identificadores largos, palabras con guiones originales) se debe comprobar el ajuste visual. El verificador mide tamaños reales del PDF y busca posibles particiones en líneas contiguas.

## Dos ediciones desde la misma fuente

- Editorial: archivos `folio_2954713.docx/pdf`, Poppins 9 pt, dos columnas, sencillo, encabezados alternos.
- Entrega: archivos `folio_2954713_entrega.docx/pdf`, Poppins 12 pt, carta, una columna, doble espacio en cuerpo, justificación sin división silábica, sin encabezados, número inferior derecho en todas las páginas. Márgenes laterales y superior 1.10 pulgadas, inferior 1.05, notas 9 pt sencillas, títulos de gráficas 10 pt. Se mantienen los grupos de paneles lado a lado y secciones continuas. Estas decisiones se inspiran en la captura histórica; no certifican cumplimiento de la plantilla oficial 2027, ni del límite de palabras. Los datos y el Markdown son comunes.

Para generar la edición de entrega, desde esta carpeta:

```powershell
$env:RETO_EDICION = 'entrega'
python preparar.py docx
quarto render folio_2954713_entrega.qmd --to docx
python finalizar_word.py
python preparar.py pdf
quarto render folio_2954713_entrega.qmd --to pdf
python verificar_entrega.py
Remove-Item Env:RETO_EDICION
```

El workflow genera y valida ambas ediciones, conservando plantillas y resultados independientes. No se modifica ni elimina el experimento histórico de tamaños. Verificar la paginación de Word en una instalación con Poppins antes de la entrega.

## Notas al pie y citas

Ambas ediciones anclan las notas textuales al pie de la página (en la columna correspondiente para PDF editorial), con espacio blanco elástico por encima. LaTeX conserva `raggedbottom` y usa `footmisc` con la opción `bottom`; no estira los párrafos. Word fija `w:footnotePr/w:pos=pageBottom` en las opciones globales y cada sección, sin alterar numeración. Los pies de gráficas y fuentes permanecen junto a las gráficas. Los verificadores revisan los ajustes OOXML y la geometría de los separadores y últimas líneas de los bloques de notas en PDF; el artefacto incluye una página de ejemplo por edición. La paginación real de Word requiere comprobación en Word. Para el trabajo de investigación, las citas textuales se entrecomillan y se identifican las fuentes en notas al pie, de acuerdo con el inciso h) mostrado por el equipo. No se agregan comillas a paráfrasis ni se inventan citas en el manuscrito histórico; la revisión de atribuciones corresponde al equipo.
