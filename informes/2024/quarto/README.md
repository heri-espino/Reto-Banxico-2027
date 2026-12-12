# Informe histórico 2024 — Quarto

El documento fuente es `folio_2954713.markdown` (Markdown de Quarto). Editar ese archivo, no los entregables ni el QMD temporal. El DOCX original se conserva sin cambios en `../folio/documentos_editables/folio_2954713.docx`; su SHA256 coincide con el archivo aportado por el equipo. `migrar.py` permite reproducir la conversión inicial desde el XML del Word, incluidas las cajas de texto flotantes que Pandoc puede omitir, 60 gráficas numeradas (63 paneles) y 53 notas al pie.

La numeración del informe no siempre coincide con los identificadores del catálogo: el script documenta las correspondencias especiales (12–15, 23, 32–33, 44–45, 59–60). El gráfico adicional de expectativas con escala alternativa se conserva como PNG histórico sin número. Las figuras numeradas se toman de los SVG/PDF actualizados de la biblioteca, no se cambia la muestra de 2024. Se eliminan marcadores residuales de campos Word y dos restos de edición aislados ("dd", "Canadá."). Los gráficos se reordenan dentro de cada grupo flotante por su número original, no se reescribe el análisis. Se preservan ambas propuestas contradictorias de política monetaria del archivo editable original; el equipo debe decidir cuál corresponde a su versión final. Algunas referencias múltiples y referencias inconsistentes del texto original quedan literales. La bibliografía y anexos originales se conservan en su carpeta existente.

La portada y maquetación son nuevas, provisionales: una columna, Arial 12, carta, interlineado doble, numeración de secciones y notas al pie. No es una plantilla oficial 2027 ni una actualización de coyuntura. El límite de 5 MB deberá comprobarse antes de una entrega real. No se afirma equivalencia visual exacta con el Word histórico.

## Reproducción local

Desde esta carpeta, con el entorno retobanxico activo y Quarto instalado:

```powershell
python -m pip install python-docx==1.2.0
# Ejecutar una sola vez para migración inicial (sobrescribe Markdown).
python migrar.py
python preparar.py docx
quarto render folio_2954713.qmd --to docx
python preparar.py pdf
quarto render folio_2954713.qmd --to pdf
python verificar.py
```

El flujo `informe-quarto.yml` compila ambos formatos en el runner Windows, publica artefactos y versiona las salidas en la rama de trabajo. Revisión visual de todas las páginas y referencias pendiente antes de aprobar el PR.
