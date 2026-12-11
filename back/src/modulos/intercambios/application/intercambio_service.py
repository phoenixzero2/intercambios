'''
Created on Nov 24, 2026

@author: lmo
'''
from src.modulos.intercambios.application.interfaces import IIntercambioRepository
from src.modulos.intercambios.application.dtos import (
    CrearIntercambioRequest, 
    CrearIntercambioResponse, 
    ValidarIntercambioResponse
)

import uuid

class IntercambioService:
    def __init__(self, repository: IIntercambioRepository):
        self.repository = repository
    
    def crear_intercambio(self, datos: CrearIntercambioRequest) -> CrearIntercambioResponse:
        is_valid = False;
        
        while not is_valid:
            creador = str(uuid.uuid4())
            is_valid = len(creador) > 0 and self.repository.validar_creador_uuid(creador)
         
        return self.repository.crear_intercambio(datos.nombre, datos.presupuesto, creador)
    
    def validar_intercambio(self, id_intercambio: int, creado_por: str) -> ValidarIntercambioResponse:
        return self.repository.validar_intercambio(creado_por, id_intercambio)
    
    def cancelar_intercambio(self, id_intercambio: int, creador: str) -> bool:
        return self.repository.cancelar_intercambio(id_intercambio, creador)
        