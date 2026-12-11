'''
Created on Nov 24, 2026

@author: lmo
'''
from ..application.dtos import (
    CrearIntercambioResponse,
    ValidarIntercambioResponse
)

from ..infrastructure.modelos.creadores import Creadores
from ..infrastructure.modelos.intercambios import Intercambios
from ..application.interfaces import IIntercambioRepository
from sqlalchemy.orm.session import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from src.shared.interfaces import IConfiguration
from src.shared.enums import EstatusIntercambioEnum
from src.modulos.intercambios.infrastructure.modelos.intercambios import EstatusIntercambio

class IntercambioRepository(IIntercambioRepository):
    
    def __init__(self, db: Session, conf: IConfiguration):
        self.db = db
        self.config = conf
    
    def crear_intercambio(self, nombre: str, presupuesto: float, creador: str) -> CrearIntercambioResponse:
        id_intercambio = -1
        admin_url = ""
            
        try:
            with self.db.begin_nested():
                creador_registro = Creadores(
                    seed_id = creador
                ) 
                self.db.add(creador_registro)
                self.db.flush()
                
                intercambio = Intercambios(
                    nombre=nombre,
                    presupuesto = presupuesto,
                    id_creador = creador_registro.id_creador
                )
                self.db.add(intercambio)
                self.db.flush()
                
                intercambio.adminurl = self.config.get("Modulos.Intercambios.adminUrlFormat", "").format(a=creador, b=intercambio.id_intercambio)
                
                id_intercambio=intercambio.id_intercambio
                admin_url = intercambio.adminurl
                creador=creador
                self.db.commit()
                
        except SQLAlchemyError as e:
            self.db.rollback()
            print(f"Ocurrio el siguiente error: {e}")
            raise
        
        except Exception as e:
            self.db.rollback()
            print(f"Ocurrio el siguiente error inesperado: {e}")
            raise
        
        return CrearIntercambioResponse (
            id = id_intercambio,
            admin_url = admin_url,
            creador = creador
        )
                
    def validar_creador_uuid(self, seedid: str) -> bool:
        try:
            query = select(Creadores).where(Creadores.seed_id==seedid)
            duplicados=self.db.scalars(query).first()
        except Exception as e:
            print(f"Ocurrio el siguiente error inesperado: {e}")
        
        return duplicados is None
    
    def validar_intercambio(self, creador: str, id_intercambio: int) -> ValidarIntercambioResponse:
        respuesta = False
        
        try:
            query = select(
                Intercambios.id_intercambio
            ).join(
                Creadores.intercambio
            ).where(
                Creadores.seed_id==creador,
                Intercambios.id_intercambio==id_intercambio,
                Intercambios.estatus.has(EstatusIntercambio.abierto == True)
            )
            registro=self.db.scalars(query).first()
            respuesta = registro is not None
            
        except Exception as e:
            print(f"Ocurrio el siguiente error inesperado: {e}")
        
        return ValidarIntercambioResponse (
            valido = respuesta
        )
    
    def cambiar_estatus_intercambio(self, id_intercambio: int, estatus: EstatusIntercambioEnum) -> None:
        try:
            query = select(Intercambios).where(
                Intercambios.id_intercambio==id_intercambio, 
                Intercambios.estatus!=estatus
            )
            registro = self.db.scalars(query).first()
            registro.id_estatus = int(estatus.value)
            self.db.commit()
        except Exception as e:
            self.db.rollback()
            print(f"Ocurrio el siguiente error inesperado: {e}")
    
    def cancelar_intercambio(self, id_intercambio: int, creador: str) -> bool:
        respuesta = False
        try:
            intercambio_valido = self.validar_intercambio(creador, id_intercambio)
            
            if intercambio_valido.valido:
                self.cambiar_estatus_intercambio(id_intercambio, EstatusIntercambioEnum.CANCELADO)
                respuesta = True
        except Exception as e:
            print(f"Ocurrio el siguiente error inesperado: {e}")
        
        return respuesta