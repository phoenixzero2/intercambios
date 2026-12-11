'''
Created on Nov 24, 2026

@author: lmo
'''
from pydantic import BaseModel, ConfigDict
from _datetime import datetime

class ObtenerParticipantesResponse(BaseModel):
    id_participante: int
    nombre: str
    url: str
    url_utilizado: bool
    
    model_config = ConfigDict(from_attributes=True)
    
class AgregarParticipantesRequest(BaseModel):
    creador: str
    nombre: str
    
class AgregarParticipantesResponse(BaseModel):
    id_participante: int
    nombre: str
    url: str
    url_utilizado: bool
    
    model_config = ConfigDict(from_attributes=True)
    
class ModificarParticipanteRequest(BaseModel):
    creador: str
    nombre: str

class ModificarParticipanteResponse(BaseModel):
    id_participante: int
    nombre: str
    url: str
    ultima_modificacion: datetime
    
    model_config = ConfigDict(from_attributes=True)

class BorrarParticipanteRequest(BaseModel):
    creador: str

class AsignarParticipantesRequest(BaseModel):
    creador: str

class RevelarParticipanteRequest(BaseModel):
    creador: str

class RevelarParticipanteResponse(BaseModel):
    id_participante: int
    nombre: str
    
    model_config = ConfigDict(from_attributes=True)