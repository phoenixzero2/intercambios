'''
Created on Nov 27, 2026

@author: lmo
'''
from src.modulos.intercambios.application.contracts.IntercambioQueryService import IntercambioQueryService
from uuid import UUID
from src.modulos.intercambios.application.contracts.dtos import IntercambioActivoInterno
from src.shared.enums import EstatusIntercambioEnum

class IntercambioAdapter:
    def __init__(self, query_service: IntercambioQueryService):
        self.query_service=query_service
    
    def ValidarIntercambio(self, id_intercambio: int, creador: UUID) -> bool:
        datos_validacion = IntercambioActivoInterno(
            id_intercambio=id_intercambio,
            creador=str(creador)
        )
        return self.query_service.ValidarIntercambioActivo(datos_validacion)
    
    def CambiarStatusIntercambio(self, id_intercambio: int, estatus: EstatusIntercambioEnum) -> None:
        return self.query_service.CambiarStatusIntercambio(id_intercambio, estatus) 
        