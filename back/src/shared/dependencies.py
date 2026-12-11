'''
Created on Nov 24, 2026

@author: lmo
'''
from functools import lru_cache
from typing import Generator, Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from .config import get_configuration
from .interfaces import IConfiguration
from .database import DatabaseManager


ConfigDep = Annotated[IConfiguration, Depends(get_configuration)]

# 2. Singleton del DatabaseManager (mantiene el pool de conexiones en memoria)
@lru_cache
def get_db_manager() -> DatabaseManager:
    config = get_configuration()
    return DatabaseManager(config=config)


# 3. Generador de sesiones por cada petición HTTP
def get_db(
    db_manager: Annotated[DatabaseManager, Depends(get_db_manager)]
) -> Generator[Session, None, None]:
    yield from db_manager.get_session()


# Alias limpio para inyectar en tus endpoints o repositorios
DbSessionDep = Annotated[Session, Depends(get_db)]
