'''
Created on Nov 27, 2026

@author: lmo
'''
from .modelos.participantes import Participantes
from src.modulos.participantes.application.interfaces import IParticipantesRepository
from ..application.dtos import (
    ObtenerParticipantesResponse,
    AgregarParticipantesResponse
)
from sqlalchemy.orm.session import Session
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select, update, and_, exists
from src.shared.interfaces import IConfiguration
from src.modulos.participantes.application.dtos import ModificarParticipanteResponse,\
    RevelarParticipanteResponse
from src.modulos import participantes
from datetime import datetime
import random
from src.modulos.participantes.infrastructure.modelos.intercambio_parejas import IntercambioParejas
from sqlalchemy import func

class ParticipantesRepository(IParticipantesRepository):
    def __init__(self, db: Session, conf: IConfiguration):
        self.db = db
        self.config = conf

    def obtener_participantes(self, id_intercambio: int) -> list[ObtenerParticipantesResponse]:
        respuesta = list[ObtenerParticipantesResponse]
        
        try:
            query = select(Participantes).where(Participantes.id_intercambio==id_intercambio)
            
            participantes=self.db.scalars(query).all()
            
            if not participantes:
                respuesta = []
            else:
                respuesta = [
                    ObtenerParticipantesResponse.model_validate(p)
                    for p in participantes
                ]
        except Exception as e:
            print(f"Ocurrio el siguiente error inesperado: {e}")

        return respuesta
    
    def agregar_participante(self, id_intercambio:int, creador:str, nombre:str)->AgregarParticipantesResponse:
        resultado: AgregarParticipantesResponse | None = None
        
        try:
            with self.db.begin_nested():                
                participante = Participantes (
                    nombre = nombre,
                    id_intercambio = id_intercambio,
                    url = ""
                )
                self.db.add(participante)
                self.db.flush()
                
                participante.url = self.config.get("Modulos.Personas.participanteUrl", "") \
                    .format(a=id_intercambio, b=participante.id_participante, c=creador)
                self.db.flush()
                
                resultado = AgregarParticipantesResponse.model_validate(participante)
                self.db.commit()
                
        except SQLAlchemyError as e:
            self.db.rollback()
            print(f"Ocurrio el siguiente error: {e}")
            raise
        
        except Exception as e:
            self.db.rollback()
            print(f"Ocurrio el siguiente error inesperado: {e}")
            raise
        
        return resultado
    
    def modificar_participante(self, id_participante: int, id_intercambio: int, nombre: str) -> ModificarParticipanteResponse:
        respuesta: ModificarParticipanteResponse | None = None
        
        try:
            query = select(Participantes).where(
                Participantes.id_participante==id_participante,
                Participantes.id_intercambio==id_intercambio
            )
            participante=self.db.scalars(query).first()
            
            if not participante:
                respuesta = None
            else:
                participante.nombre = nombre
                participante.ultima_modificacion=datetime.now()
                self.db.flush()
                respuesta = ModificarParticipanteResponse.model_validate(participante)
                self.db.commit()
        except Exception as e:
            self.db.rollback()
            print(f"Ocurrio el siguiente error inesperado: {e}")
            raise
        
        return respuesta
    
    def borrar_participante(self, id_participante: int, id_intercambio: int) -> bool:
        respuesta = False;
        
        try:
            query = select(Participantes).where(
                Participantes.id_participante==id_participante, 
                Participantes.id_intercambio==id_intercambio, 
                participantes.url_utilizado==False
            )
            participante=self.db.scalars(query).first()
            
            if participante:
                self.db.delete(participante)
                self.db.commit()
                respuesta = True
                
        except Exception as e:
            self.db.rollback()
            print(f"Ocurrio el siguiente error inesperado: {e}")
            raise
        
        return respuesta
    
    def asignar_participantes(self, id_intercambio: int) -> bool:
        respuesta = False
        
        try:
            query = select(Participantes.id_participante).where(
                Participantes.id_intercambio==id_intercambio,
                Participantes.url_utilizado==False
            ).order_by(Participantes.id_participante.asc())
            lista_participantes=self.db.scalars(query).all()
            lista_mezclada = lista_participantes.copy() 
            
            hay_coincidencias = any(p == n for p, n in zip(lista_participantes, lista_mezclada))
            
            while hay_coincidencias:
                random.shuffle(lista_mezclada)
                hay_coincidencias = any(p == n for p, n in zip(lista_participantes, lista_mezclada))
            
            numeros_unicos = lista_mezclada
            
            with self.db.begin_nested():
                for participante, asignado in zip(lista_participantes, numeros_unicos):
                    Pareja = IntercambioParejas (
                        id_intercambio = id_intercambio,
                        id_participante_principal = participante,
                        id_participante_asignado = asignado,
                        fecha_creacion = datetime.now()
                    )
                    self.db.add(Pareja)
                    self.db.flush()
                respuesta = True        
        except Exception as e:
            respuesta = False
            self.db.rollback()
            print(f"Ocurrio el siguiente error inesperado: {e}")
            raise
        
        return respuesta
    def revelar_participante_asignado(self, id_intercambio: int, id_participante: int) -> RevelarParticipanteResponse:
        respuesta: RevelarParticipanteResponse | None
        
        try: 
            subquery = select(1).where(
                Participantes.id_intercambio==id_intercambio,
                Participantes.id_participante == id_participante,
                Participantes.url_utilizado==False
            )
            query = select(
                Participantes.nombre,
                IntercambioParejas.id_participante_asignado.label("ParejaAsignada")
            ).join(
                IntercambioParejas,
                and_(
                    IntercambioParejas.id_intercambio == Participantes.id_intercambio,
                    IntercambioParejas.id_participante_asignado == Participantes.id_participante   
                )
            ).where(
                Participantes.id_intercambio==id_intercambio,
                IntercambioParejas.id_participante_principal == id_participante,
                exists(subquery)
            )
             
            pareja_asignada = self.db.execute(query).first()
            
            if pareja_asignada is not None:
                respuesta = RevelarParticipanteResponse (
                    id_participante = pareja_asignada.ParejaAsignada,
                    nombre = pareja_asignada.nombre
                )
                
                update_query = update(Participantes).where(
                    Participantes.id_intercambio==id_intercambio, 
                    Participantes.id_participante==id_participante
                ).values(
                    url_utilizado = True
                )
                
                self.db.execute(update_query)
                self.db.commit()
            else:
                respuesta = None
                
        except Exception as e:
            print(f"Ocurrio el siguiente error inesperado: {e}")
            raise
        return respuesta
    
    def intercambio_se_puede_cerrar(self, id_intercambio: int) -> bool:
        respuesta = False
        
        try:
            query = select(func.count()).select_from(
                Participantes
            ).where(
                Participantes.id_intercambio==id_intercambio,
                Participantes.url_utilizado==False
            )
            pendientes_revisar = self.db.scalar(query)
            respuesta = pendientes_revisar==0
        except Exception as e:
            print(f"Ocurrio el siguiente error inesperado: {e}")
            raise
        
        return respuesta