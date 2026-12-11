'''
Created on Nov 24, 2026

@author: lmo
@note: Modulo de intercambios
'''
from uuid import UUID
from fastapi import status
from src.shared.base_controller import BaseController, endpoint, HttpMethod
from src.modulos.intercambios.application.dtos import (
    CrearIntercambioRequest,
    CrearIntercambioResponse,
    ValidarIntercambioResponse
)
from src.modulos.intercambios.api.dependencies import IntercambioServiceDep

class IntercambiosController(BaseController):
    
    def __init__(self):
        super().__init__(prefix="/api/intercambios", tags=["Intercambios"])
    
    @endpoint("/", HttpMethod.POST, response_model=CrearIntercambioResponse, status_code=status.HTTP_201_CREATED)
    def crear_intercambio(
            self,
            datos: CrearIntercambioRequest,
            service: IntercambioServiceDep
    ):
        return service.crear_intercambio(datos)
    
    @endpoint("/{id_intercambio}/validar", HttpMethod.GET, response_model=ValidarIntercambioResponse, status_code=status.HTTP_200_OK)
    def validar_intercambio(
            self,
            id_intercambio: int, 
            creador: UUID,
            service: IntercambioServiceDep
    ):
        return service.validar_intercambio(id_intercambio, str(creador))
    
    @endpoint("/{id_intercambio}", HttpMethod.DELETE, response_model=dict[str, bool], status_code=status.HTTP_200_OK)
    def cancelar_intercambio(
            self,
            id_intercambio: int, 
            creador: UUID,
            service: IntercambioServiceDep
    ):
        respuesta = service.cancelar_intercambio(id_intercambio, str(creador))
        
        return {
            "intercambio_borrado": respuesta
        }