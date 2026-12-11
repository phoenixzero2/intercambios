'''
Created on Nov 24, 2026

@author: lmo
'''
from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from src.shared.database import Base
from sqlalchemy.sql.schema import ForeignKey
from datetime import datetime

class IntercambioParejas(Base):
    __tablename__="intercambio_parejas"
    
    id_intercambio: Mapped[int] = mapped_column(
        ForeignKey("intercambios.id_intercambio"),
        primary_key=True, 
        index=True,
        nullable=False
    )
    
    id_participante_principal: Mapped[int] = mapped_column(
        ForeignKey("participantes.id_participante"),
        primary_key=True, 
        index=True,
        nullable=False
    )
    
    id_participante_asignado: Mapped[int] = mapped_column(
        ForeignKey("participantes.id_participante"),
        index=True,
        nullable=False
    )
    
    fecha_creacion: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
