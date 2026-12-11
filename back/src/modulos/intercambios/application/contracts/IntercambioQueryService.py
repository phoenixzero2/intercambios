'''
Created on Nov 27, 2026

@author: lmo
'''
from src.modulos.intercambios.application.interfaces import IIntercambioRepository
from src.modulos.intercambios.application.contracts.dtos import IntercambioActivoInterno
from src.shared.enums import EstatusIntercambioEnum

class IntercambioQueryService:
    def __init__(self, repositorio: IIntercambioRepository):
        self.repository = repositorio
    
    def ValidarIntercambioActivo(self, datos: IntercambioActivoInterno) -> bool:
        return self.repository.validar_intercambio(datos.creador, datos.id_intercambio).valido
    
    def CambiarStatusIntercambio(self, id_intercambio: int, estatus:EstatusIntercambioEnum) -> None:
        return self.repository.cambiar_estatus_intercambio(id_intercambio, estatus)