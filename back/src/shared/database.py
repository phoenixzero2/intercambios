'''
Created on Nov 24, 2026

@author: lmo
'''
from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from pathlib import Path
from .interfaces import IConfiguration

# Clase base para tus modelos (Tablas)
class Base(DeclarativeBase):
    pass


class DatabaseManager:
    def __init__(self, config: IConfiguration):
        # Extraemos valores dinámicamente usando rutas con puntos y valores por defecto
        db_url = config.get("database.url")
        if not db_url:
            raise ValueError("Falta configurar 'database.url' en appsettings.json")

        pool_size = config.get("database.pool_size", 5)
        debug = config.get("debug", False)
        connect_args = {"check_same_thread": False} if db_url.startswith("sqlite") else {}
        
        self.__ConfirmarRuta(config.get("database.url"))

        # Creamos el engine una sola vez al instanciar el Manager
        self.engine = create_engine(
            url=db_url,
            pool_size=pool_size,
            echo=debug,
            connect_args=connect_args
        )

        self.SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine
        )

    def get_session(self) -> Generator[Session, None, None]:
        db = self.SessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    def _discover_module_models(self) -> None:
        """Busca y carga todos los modelos en src/modulos/*/infrastructure/modelos/."""
        # Sube de src/shared/database.py -> src/
        src_dir = Path(__file__).resolve().parent.parent
        modulos_dir = src_dir / "modulos"

    def create_tables(self) -> None:
        import src.modulos.intercambios.infrastructure.modelos
        import src.modulos.participantes.infrastructure.modelos
                        
        #Aqui se importan los modelos
        Base.metadata.create_all(bind=self.engine)
    
    def __ConfirmarRuta(self, ruta: str) -> None:
        db_path = ruta.replace("sqlite:///", "")
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)