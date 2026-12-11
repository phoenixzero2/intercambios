'''
Created on Nov 24, 2026

@author: lmo
'''
from typing import Annotated
from fastapi import Depends

from ..application.participante_service import ParticipantesService
from ..application.interfaces import IParticipantesService
from ..infrastructure.participante_repository import ParticipantesRepository
from ....shared.dependencies import DbSessionDep
from src.modulos.intercambios.infrastructure.intercambio_repository import IntercambioRepository
from src.modulos.intercambios.application.contracts.IntercambioQueryService import IntercambioQueryService
from src.modulos.participantes.infrastructure.intercambio_adapter import IntercambioAdapter
from src.shared.interfaces import IConfiguration
from src.shared.config import get_configuration


def get_participantes_service(db: DbSessionDep, 
                              config: IConfiguration = Depends(get_configuration)) -> IParticipantesService:
    repository = ParticipantesRepository(db=db, conf=config)
    intercambio_repository = IntercambioRepository(db=db, conf=config)
    intercambio_service = IntercambioQueryService(repositorio=intercambio_repository)
    adaptador = IntercambioAdapter(intercambio_service)
    return ParticipantesService(repository=repository, IntercambioPort=adaptador)


ParticipantesServiceDep = Annotated[IParticipantesService, Depends(get_participantes_service)]
