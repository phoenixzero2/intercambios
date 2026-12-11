'''
Created on Nov 24, 2026

@author: lmo
'''
from sqlalchemy import select
from sqlalchemy.orm import Session
from src.shared.enums import EstatusIntercambioEnum
from ..modelos.intercambios import EstatusIntercambio
from src.shared.seeder import BaseSeeder

class IntercambioSeeder(BaseSeeder):
    
    def run(self, session: Session) -> None:
        Items = [
            EstatusIntercambio(
                id_estatus=EstatusIntercambioEnum.CREADO, 
                descripcion="Intercambio abierto", 
                abierto=True
            ),
            EstatusIntercambio(
                id_estatus=EstatusIntercambioEnum.CANCELADO, 
                descripcion="Intercambio cancelado", 
                abierto=False
            ),
            EstatusIntercambio(
                id_estatus=EstatusIntercambioEnum.ACTIVO, 
                descripcion="Intercambio en proceso", 
                abierto=True
            ),
            EstatusIntercambio(
                id_estatus=EstatusIntercambioEnum.TERMINADO, 
                descripcion="Intercambio terminado", 
                abierto=False
            )
        ]
        
        for item in Items:
            validar_catalogo = select(EstatusIntercambio).where(EstatusIntercambio.id_estatus==item.id_estatus)
            
            if(not(session.scalars(validar_catalogo).first())):
                session.merge(item)