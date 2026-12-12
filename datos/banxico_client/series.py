"""Known-good series codes for Banxico's SIE API v1.

Every code here has been verified live against the API - do not add a code
without the same verification (fetch it and confirm the response shape and
magnitude make sense).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Serie:
    code: str
    name: str
    description: str


TASA_OBJETIVO = Serie(
    code="SF61745",
    name="tasa_objetivo",
    description="Tasa objetivo de Banxico (anual, diaria, desde 2008)",
)

TIIE = Serie(
    code="SF331451",
    name="tiie",
    description="TIIE de Fondeo a Un Día Hábil Bancario, Mediana ponderada por volumen",
)

# Indice de NIVEL de INPC No Subyacente (Banxico republica datos de INEGI).
# A diferencia del cliente de INEGI, aqui las fechas quincenales son REALES
# (dia 1 y dia 16 de cada mes, no dia1/dia2 simbolico) - quincenal, desde
# 1988-01-01. Es el reemplazo directo del indice sintetico que se reconstruia
# via cumprod() de la variacion quincenal 910431 (que solo alcanzaba desde
# 2011): con este indice real, No Subyacente tiene la MISMA historia que
# INPC_GENERAL/INPC_SUBYACENTE de INEGI.
INPC_NO_SUBYACENTE = Serie(
    code="SP74637",
    name="inpc_no_subyacente",
    description="INPC No Subyacente (subindice complementario al Subyacente: energeticos y agropecuarios), indice, quincenal, desde 1988-01-01",
)

CATALOG = {s.name: s for s in (TASA_OBJETIVO, TIIE, INPC_NO_SUBYACENTE)}
