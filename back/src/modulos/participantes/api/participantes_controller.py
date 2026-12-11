'''
Created on Nov 26, 2026

@author: lmo
'''
from src.shared.base_controller import BaseController, HttpMethod, endpoint
from src.modulos.participantes.application.dtos import (
    ObtenerParticipantesResponse,
    AgregarParticipantesRequest,
    AgregarParticipantesResponse,
    ModificarParticipanteRequest,
    ModificarParticipanteResponse, 
    BorrarParticipanteRequest, 
    AsignarParticipantesRequest,
    RevelarParticipanteResponse, 
    RevelarParticipanteRequest
)
from fastapi import status
from src.modulos.participantes.api.dependencies import ParticipantesServiceDep

class ParticipantesController(BaseController):
    def __init__(self):
        super().__init__(prefix="/api/intercambios/{id_intercambio}/participantes", tags=["Participantes"])
        
    @endpoint("/", HttpMethod.GET, response_model=list[ObtenerParticipantesResponse], status_code=status.HTTP_200_OK)
    def obtener_participantes(
            self, 
            id_intercambio: int,
            creador: str, 
            service: ParticipantesServiceDep
    ):
        return service.obtener_participantes(id_intercambio, creador)
    
    @endpoint("/", HttpMethod.POST, response_model=AgregarParticipantesResponse, status_code=status.HTTP_201_CREATED)
    def agregar_participante(
            self,
            id_intercambio: int, 
            datos: AgregarParticipantesRequest, 
            service: ParticipantesServiceDep
    ):
        return service.agregar_participante(id_intercambio, datos)
    
    @endpoint("/{id_participante}", HttpMethod.PUT, response_model=ModificarParticipanteResponse, status_code=status.HTTP_200_OK)
    def modificar_nombre_participante(
            self,
            id_intercambio: int,
            id_participante: int,
            datos: ModificarParticipanteRequest, 
            service: ParticipantesServiceDep
    ):
        return service.modificar_participante(id_intercambio, id_participante, datos)
    
    @endpoint("/{id_participante}", HttpMethod.DELETE, response_model=dict[str, bool], status_code=status.HTTP_200_OK)
    def borrar_nombre_participante(
            self, 
            id_intercambio: int,
            id_participante: int,
            datos: BorrarParticipanteRequest, 
            service: ParticipantesServiceDep
    ):
        respuesta = service.borrar_participante(id_intercambio, id_participante, datos)
        
        return {
            "registro_borrado": respuesta
        }
    
    @endpoint("/asignaciones", HttpMethod.POST, response_model=dict[str, bool], status_code=status.HTTP_200_OK)
    def realizar_sorteo_parejas(
            self,
            id_intercambio: int,
            datos: AsignarParticipantesRequest,
            service: ParticipantesServiceDep
    ):
        respuesta = service.asignar_parejas_participantes(id_intercambio, datos.creador)
        
        return {
            "parejas_creadas": respuesta
        }
    
    @endpoint("/{id_participante}/asignaciones/revelar", HttpMethod.PATCH, response_model=RevelarParticipanteResponse, status_code=status.HTTP_200_OK)
    def revelar_pareja(
            self,
            id_intercambio: int,
            id_participante: int,
            datos: RevelarParticipanteRequest,
            service: ParticipantesServiceDep
    ):
        return service.revelar_participante_asignado(id_intercambio, id_participante, datos)
        