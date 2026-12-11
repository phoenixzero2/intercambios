'''
Created on Nov 24, 2026

@author: lmo
'''
from src.shared.database import Base
from sqlalchemy import DateTime, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Creadores(Base):
    __tablename__ = "creadores"
    
    id_creador: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    seed_id: Mapped[str] = mapped_column(Text, unique=True)
    intercambio: Mapped["Intercambios"] = relationship()
