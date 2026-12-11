'''
Created on Nov 24, 2026

@author: lmo
'''
from typing import Annotated
from fastapi import Depends

from ..application.intercambio_service import IntercambioService
from ..application.interfaces import IIntercambioService
from ..infrastructure.intercambio_repository import IntercambioRepository
from ....shared.dependencies import DbSessionDep
from src.shared.interfaces import IConfiguration
from src.shared.config import get_configuration


def get_intercambio_service(db: DbSessionDep, 
                            config: IConfiguration = Depends(get_configuration)) -> IIntercambioService:
    repository = IntercambioRepository(db=db, conf=config)
    return IntercambioService(repository=repository)

IntercambioServiceDep = Annotated[IIntercambioService, Depends(get_intercambio_service)]
