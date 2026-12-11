'''
Created on Nov 27, 2026

@author: lmo
'''
from typing import Protocol
from uuid import UUID
from src.shared.enums import EstatusIntercambioEnum

class IIntercambioPortProvider(Protocol):
    def ValidarIntercambio(self, id_intercambio: int, creador: UUID) -> bool: ...
    def CambiarStatusIntercambio(self, id_intercambio: int, estatus: EstatusIntercambioEnum) -> None: ...