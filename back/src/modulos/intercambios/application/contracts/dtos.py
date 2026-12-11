'''
Created on Nov 27, 2026

@author: lmo
'''
from pydantic import BaseModel

class IntercambioActivoInterno(BaseModel):
    id_intercambio: int
    creador: str