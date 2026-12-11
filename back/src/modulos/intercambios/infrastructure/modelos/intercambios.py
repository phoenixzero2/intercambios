'''
Created on Nov 24, 2026

@author: lmo
'''
from datetime import datetime
from sqlalchemy import DateTime, String, text, func
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.database import Base
from sqlalchemy.sql.sqltypes import SmallInteger
from sqlalchemy.sql.schema import ForeignKey
from sqlalchemy.orm._orm_constructors import relationship

from src.shared.enums import EstatusIntercambioEnum

#Catalogo de intercambios
class EstatusIntercambio(Base):
    __tablename__="estatus_intercambio"
    
    id_estatus: Mapped[int] = mapped_column(SmallInteger, primary_key=True, autoincrement=False)
    descripcion: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    abierto: Mapped[bool] = mapped_column(default=True, nullable=False)
    
class Intercambios(Base):
    __tablename__ ="intercambios"
    
    #Llave primaria
    id_intercambio: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    
    #Tablas adicionales
    nombre: Mapped[str] = mapped_column(String(100), unique=True)
    presupuesto: Mapped[int] = mapped_column(default=0, server_default=text("0"))
    fecha_creacion: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    ultima_modificacion: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    id_estatus: Mapped[int] = mapped_column(
        ForeignKey("estatus_intercambio.id_estatus"), 
        default=EstatusIntercambioEnum.CREADO,
        nullable=False
    )
    id_creador: Mapped[int] = mapped_column(
        ForeignKey("creadores.id_creador"), 
        nullable=False
    ) 
    adminurl: Mapped[str] = mapped_column(String(200), nullable=True)
    estatus: Mapped["EstatusIntercambio"] = relationship()
    participantes: Mapped[list["Participantes"]] = relationship()
    
