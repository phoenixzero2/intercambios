'''
Created on Nov 24, 2026

@author: lmo
'''
from sqlalchemy import DateTime, String, func, Boolean, false
from sqlalchemy.orm import Mapped, mapped_column
from src.shared.database import Base
from sqlalchemy.sql.schema import ForeignKey
from datetime import datetime

class Participantes(Base):
    __tablename__="participantes"
    
    id_participante: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    id_intercambio: Mapped[int] = mapped_column(
        ForeignKey("intercambios.id_intercambio"), 
        index=True,
        nullable=False
    )
    nombre: Mapped[str] = mapped_column(String(100), unique=False)
    url: Mapped[str] = mapped_column(String(150), nullable=False)
    url_utilizado: Mapped[bool] = mapped_column(Boolean, default=False, server_default=false())
    fecha_creacion: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    ultima_modificacion: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())