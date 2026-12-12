"""Known-good indicator codes for the INEGI Indicadores API 2.0.

Every code here has been verified live against the API (correct bank,
correct response shape) - do not add a code without the same verification,
since INEGI's numeric ids cannot be guessed reliably and silently return
"no resultados" (or in some cases a soft-404 HTML page) for wrong bank/id
combinations.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Indicator:
    code: str
    bank: str  # "BISE" or "BIE-BISE" (the data-endpoint's spelling for BIE)
    name: str
    description: str


INPC_GENERAL = Indicator(
    code="910420",
    bank="BIE-BISE",
    name="inpc_general",
    description="INPC Indice General (inflacion, base 2a quincena julio 2018 = 100)",
)

INPC_SUBYACENTE = Indicator(
    code="910421",
    bank="BIE-BISE",
    name="inpc_subyacente",
    description="INPC Subyacente (inflacion nucleo)",
)

TASA_OCUPACION_PARCIAL_DESOCUPACION = Indicator(
    code="444604",
    bank="BIE-BISE",
    name="topd1",
    description="Tasa de Ocupacion Parcial y Desocupacion 1 (TOPD1)",
)

PIB_TRIMESTRAL = Indicator(
    code="733671",
    bank="BIE-BISE",
    name="pib_trimestral",
    description="PIB trimestral (millones de pesos, 185 observaciones)",
)

TASA_DESOCUPACION = Indicator(
    code="444666",
    bank="BIE-BISE",
    name="tasa_desocupacion",
    description="Tasa de Desocupacion nacional (%, mensual, desde 2005/01)",
)

IGAE_MENSUAL = Indicator(
    code="737121",
    bank="BIE-BISE",
    name="igae_mensual",
    description="Indicador Global de la Actividad Economica (indice, base 2018=100, mensual, desde 1993/01)",
)

# Inflacion ya calculada y publicada DIRECTO por INEGI (no derivada por
# nosotros via pct_change del INPC) - MoM (mensual) e interanual (YoY), para
# General, Subyacente (nucleo) y No Subyacente (energeticos + agropecuarios,
# el componente volatil que excluye Subyacente). Prefijo "oficial_" para no
# confundirlas con las columnas "inflacion_general"/"inflacion_subyacente"
# que el resto del pipeline calcula por su cuenta a partir de INPC_GENERAL/
# INPC_SUBYACENTE. No Subyacente no tiene contraparte propia en el proyecto
# todavia (antes solo teniamos General y Subyacente).
INFLACION_MENSUAL_GENERAL = Indicator(
    code="910399",
    bank="BIE-BISE",
    name="oficial_inflacion_mensual_general",
    description="Inflacion mensual (MoM) - Indice general (%, publicada directo por INEGI)",
)

INFLACION_MENSUAL_SUBYACENTE = Indicator(
    code="910400",
    bank="BIE-BISE",
    name="oficial_inflacion_mensual_subyacente",
    description="Inflacion mensual (MoM) - Subyacente (%, publicada directo por INEGI)",
)

INFLACION_MENSUAL_NO_SUBYACENTE = Indicator(
    code="910403",
    bank="BIE-BISE",
    name="oficial_inflacion_mensual_no_subyacente",
    description="Inflacion mensual (MoM) - No subyacente: energeticos y agropecuarios (%, publicada directo por INEGI)",
)

INFLACION_INTERANUAL_GENERAL = Indicator(
    code="910406",
    bank="BIE-BISE",
    name="oficial_inflacion_interanual_general",
    description="Inflacion interanual (YoY) - Indice general (%, publicada directo por INEGI)",
)

INFLACION_INTERANUAL_SUBYACENTE = Indicator(
    code="910407",
    bank="BIE-BISE",
    name="oficial_inflacion_interanual_subyacente",
    description="Inflacion interanual (YoY) - Subyacente (%, publicada directo por INEGI)",
)

INFLACION_INTERANUAL_NO_SUBYACENTE = Indicator(
    code="910410",
    bank="BIE-BISE",
    name="oficial_inflacion_interanual_no_subyacente",
    description="Inflacion interanual (YoY) - No subyacente: energeticos y agropecuarios (%, publicada directo por INEGI)",
)

# Misma inflacion interanual (YoY) General/Subyacente/No Subyacente de arriba,
# pero a frecuencia QUINCENAL en vez de mensual. Serie NUEVA de INEGI: arranca
# 2024-08-01, ~45 observaciones al momento de agregarla. Verificada y util
# para catalogo/consulta puntual, pero DEMASIADO CORTA para el pipeline
# econometrico (ADF/PELT/ARDL necesitan decadas de historia; PELT solo ya
# requiere min_size=20 obs para probar UN quiebre) - no conectada a
# 01_diagnostico/02_ardl todavia.
INFLACION_QUINCENAL_GENERAL = Indicator(
    code="910438",
    bank="BIE-BISE",
    name="oficial_inflacion_quincenal_general",
    description="Inflacion interanual (YoY) QUINCENAL - Indice general (%, publicada directo por INEGI, desde 2024-08)",
)

INFLACION_QUINCENAL_SUBYACENTE = Indicator(
    code="910439",
    bank="BIE-BISE",
    name="oficial_inflacion_quincenal_subyacente",
    description="Inflacion interanual (YoY) QUINCENAL - Subyacente (%, publicada directo por INEGI, desde 2024-08)",
)

INFLACION_QUINCENAL_NO_SUBYACENTE = Indicator(
    code="910442",
    bank="BIE-BISE",
    name="oficial_inflacion_quincenal_no_subyacente",
    description="Inflacion interanual (YoY) QUINCENAL - No subyacente: energeticos y agropecuarios (%, publicada directo por INEGI, desde 2024-08)",
)

# Variacion QUINCENAL (quincena vs. quincena INMEDIATA anterior, no interanual)
# del INPC - historia larga (desde 1988/1995/2011 segun componente), a
# diferencia de la interanual quincenal de arriba (solo 45 obs desde 2024).
# Se usa para RECONSTRUIR un indice de nivel sintetico (ver
# construir_indice_desde_variacion() en Estdadisticas_descriptivas.py) cuando
# no existe un codigo de indice propio - en particular No Subyacente, que no
# tiene INPC_GENERAL/INPC_SUBYACENTE equivalente, asi que no se podia llevar
# a trimestral (QoQ/YoY) como las otras dos. Con el indice reconstruido si.
VARIACION_QUINCENAL_GENERAL = Indicator(
    code="910427",
    bank="BIE-BISE",
    name="oficial_variacion_quincenal_general",
    description="Variacion quincenal (vs. quincena anterior) - Indice general (%, publicada directo por INEGI, desde 1988)",
)

VARIACION_QUINCENAL_SUBYACENTE = Indicator(
    code="910428",
    bank="BIE-BISE",
    name="oficial_variacion_quincenal_subyacente",
    description="Variacion quincenal (vs. quincena anterior) - Subyacente (%, publicada directo por INEGI, desde 1995)",
)

VARIACION_QUINCENAL_NO_SUBYACENTE = Indicator(
    code="910431",
    bank="BIE-BISE",
    name="oficial_variacion_quincenal_no_subyacente",
    description="Variacion quincenal (vs. quincena anterior) - No subyacente: energeticos y agropecuarios (%, publicada directo por INEGI, desde 2011)",
)

CATALOG = {
    ind.name: ind
    for ind in (
        INPC_GENERAL,
        INPC_SUBYACENTE,
        TASA_OCUPACION_PARCIAL_DESOCUPACION,
        PIB_TRIMESTRAL,
        TASA_DESOCUPACION,
        IGAE_MENSUAL,
        INFLACION_MENSUAL_GENERAL,
        INFLACION_MENSUAL_SUBYACENTE,
        INFLACION_MENSUAL_NO_SUBYACENTE,
        INFLACION_INTERANUAL_GENERAL,
        INFLACION_INTERANUAL_SUBYACENTE,
        INFLACION_INTERANUAL_NO_SUBYACENTE,
        INFLACION_QUINCENAL_GENERAL,
        INFLACION_QUINCENAL_SUBYACENTE,
        INFLACION_QUINCENAL_NO_SUBYACENTE,
        VARIACION_QUINCENAL_GENERAL,
        VARIACION_QUINCENAL_SUBYACENTE,
        VARIACION_QUINCENAL_NO_SUBYACENTE,
    )
}
