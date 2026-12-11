'''
Created on Nov 27, 2026

@author: lmo
'''
from src.modulos.participantes.application.interfaces import IParticipantesRepository
from src.modulos.participantes.application.dtos import (
    ObtenerParticipantesResponse,
    AgregarParticipantesRequest,
    AgregarParticipantesResponse, 
    ModificarParticipanteRequest,
    ModificarParticipanteResponse, 
    BorrarParticipanteRequest,
    RevelarParticipanteRequest, 
    RevelarParticipanteResponse
)
from src.modulos.participantes.domain.ports.port_interfaces import IIntercambioPortProvider
from fastapi import HTTPException, status
from uuid import UUID
from src.shared.enums import EstatusIntercambioEnum

class ParticipantesService:
    def __init__(self, repository: IParticipantesRepository, IntercambioPort: IIntercambioPortProvider):
        self.repository = repository
        self.intercambioPort = IntercambioPort

    def obtener_participantes(self, id_intercambio: int, creador: UUID) -> list[ObtenerParticipantesResponse]:
        if not self.intercambioPort.ValidarIntercambio(id_intercambio, str(creador)):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="creador o intercambio no validos"
            )
        return self.repository.obtener_participantes(id_intercambio)
    
    def agregar_participante(self, id_intercambio: int, datos: AgregarParticipantesRequest) -> AgregarParticipantesResponse:
        if not self.intercambioPort.ValidarIntercambio(id_intercambio, datos.creador):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="creador o intercambio no validos"
            )        
        return self.repository.agregar_participante(id_intercambio, datos.creador, datos.nombre)
    
    def modificar_participante(self, id_intercambio: int, id_participante: int, datos: ModificarParticipanteRequest) -> ModificarParticipanteResponse:
        if not self.intercambioPort.ValidarIntercambio(id_intercambio, datos.creador):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="creador o intercambio no validos"
            )
        return self.repository.modificar_participante(id_participante, id_intercambio, datos.nombre)
    
    def borrar_participante(self, id_intercambio: int, id_participante: int, datos: BorrarParticipanteRequest) -> bool:
        if not self.intercambioPort.ValidarIntercambio(id_intercambio, datos.creador):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="creador o intercambio no validos"
            )
        return self.repository.borrar_participante(id_participante, id_intercambio)
    
    def asignar_parejas_participantes(self, id_intercambio: int, creador: str) -> bool:
        if not self.intercambioPort.ValidarIntercambio(id_intercambio, creador):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="creador o intercambio no validos"
            )
        
        asignar_parejas = self.repository.asignar_participantes(id_intercambio)
        self.intercambioPort.CambiarStatusIntercambio(id_intercambio, EstatusIntercambioEnum.ACTIVO)
        return asignar_parejas
    
    def revelar_participante_asignado(self, id_intercambio: int, id_participante: int, datos: RevelarParticipanteRequest) -> RevelarParticipanteResponse:
        
        if not self.intercambioPort.ValidarIntercambio(id_intercambio, datos.creador):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="creador o intercambio no validos"
            )
        respuesta = self.repository.revelar_participante_asignado(id_intercambio, id_participante)
        
        if respuesta is not None: 
            if self.repository.intercambio_se_puede_cerrar(id_intercambio):
                self.intercambioPort.CambiarStatusIntercambio(id_intercambio, EstatusIntercambioEnum.TERMINADO)
        else:
            raise HTTPException(
                status_code=status.HTTP_410_GONE,
                detail="Participante revelado anteriormente"
            )

        return respuesta
        
