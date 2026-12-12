# Experiment001 — Tamaño del cuerpo tipográfico

## Objetivo
Elegir el tamaño de Poppins para el informe editorial a dos columnas. Se comparan 6, 7, 8, 9, 10 y 11 pt, manteniendo el informe vigente de 12 pt como referencia sin modificar. No se cambia el contenido, los gráficos, los márgenes, los tamaños explícitos de títulos y fuentes de gráficas ni la configuración de interlineado sencillo. Las notas mantienen su estilo base; por ello las variantes de 6–8 pt pueden tener notas más grandes que el cuerpo, una limitación deliberada del experimento.

## Método
Cada variante se compila desde el mismo Markdown con Quarto, en un directorio temporal con idéntica profundidad de rutas. Se mantiene la clase LaTeX article de 12 pt, redefiniendo únicamente normalsize (en puntos PDF de 1/72 pulgada) para evitar que article ignore 6–9 pt. Se ajusta la plantilla Word y se normaliza el DOCX. Se valida el tamaño efectivo del primer párrafo en PDF y los estilos, columnas, 53 notas y al menos 63 SVG en Word. Se registran páginas y bytes; no se supone que Word y PDF paginen igual.

## Reproducción
Con retobanxico, Quarto, XeLaTeX, python-docx y PyMuPDF instalados:
```powershell
python experimentos/experiment001-font-size/comparar.py --quarto (Get-Command quarto).Source
```

El workflow dedicado usa el runner Windows reto-banxico y guarda los 12 documentos, CSV, JSON, vista general PNG y PDF comparativo con primeras páginas en tamaño real bajo resultados/. Los resultados numéricos se generan con los documentos, no se estiman.

## Interpretación y siguiente paso
Priorizar legibilidad a escala de impresión y la jerarquía de notas/cuerpo antes que minimizar páginas. Hipótesis previa: 10–11 pt ofrece mejor compromiso; 6–8 pt probablemente resulta demasiado pequeño. Elegir tras revisar las muestras, no cambiar automáticamente el documento base. Esta variante editorial no sustituye las reglas oficiales (2026: 12 pt y doble espacio); para la edición 2027 comprobar las bases y plantilla. El render nativo de Word puede diferir del PDF y requiere revisión independiente.

## Resultado y decisión

Se compilaron las seis variantes; el equipo seleccionó 9 pt (21 páginas en el experimento previo a reducir notas y desactivar guiones). Para reproducir el experimento original, usar un worktree del commit `bd8fcb3ada6822943530ac4af8e3501ae331dd19` y ejecutar el comando anterior allí; el script depende de la plantilla histórica de 12 pt. No sobrescribir los resultados de referencia con la nueva plantilla.
