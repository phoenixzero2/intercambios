'''
Created on Nov 24, 2026

@author: lmo
'''
from pydantic import BaseModel

class CrearIntercambioRequest(BaseModel):
    nombre: str
    presupuesto: int

class CrearIntercambioResponse(BaseModel):
    id: int
    creador: str
    admin_url: str

class ValidarIntercambioResponse(BaseModel):
    valido: bool