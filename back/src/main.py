'''
Created on Nov 24, 2026

@author: lmo
'''
from contextlib import asynccontextmanager
from fastapi import FastAPI

from src.shared.dependencies import get_db_manager
from src.shared.seeder import DatabaseSeeder
from src.modulos.intercambios.infrastructure.seeders.intercambios_seeder import IntercambioSeeder
from src.shared.database import DatabaseManager
from src.shared.interfaces import IConfiguration
from src.shared.config import get_configuration
from fastapi.middleware.cors import CORSMiddleware
from src.modulos.intercambios.api.intercambios_controller import IntercambiosController
from src.modulos.participantes.api.participantes_controller import ParticipantesController

class Application:
    def __init__(self, config: IConfiguration, db_manager: DatabaseManager):
        self.config = config
        self.db_manager = db_manager
        self.app = FastAPI(
            title=self.config.get("app_name", "Aplicacion de FastAPI"),
            debug=self.config.get("debug", False),
            lifespan=self.lifespan
        )
    
    def build(self) -> FastAPI:
        """Ensambla y devuelve la instancia final de FastAPI."""
        self.configure_middlewares()
        self.configure_routes()
        return self.app
    
    def configure_middlewares(self) -> None:
        """Configura CORS, autenticación, logs, etc."""
        allowed_origins = self.config.get("cors.origins", ["*"])
        self.app.add_middleware(
            CORSMiddleware,
            allow_origins=allowed_origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
    
    def configure_routes(self) -> None:
        """Registra los routers de cada módulo y endpoints base."""
        @self.app.get("/api/health", tags=["Sistema"])
        def health_check():
            return {"status": "ok", "app": self.config.get("app_name")}
        
        #Controlador de intercambios
        self.app.include_router(ParticipantesController().router)
        self.app.include_router(IntercambiosController().router)
        
    @asynccontextmanager
    async def lifespan(self, app: FastAPI):
        # Se ejecuta al iniciar la aplicación
        if(self.config.get("database.create_tables", False)):
            self.db_manager.create_tables()
        
        if(self.config.get("database.run_seeders", False)):
            orquestador = DatabaseSeeder([
                IntercambioSeeder()
            ])
            
            with self.db_manager.SessionLocal() as session:
                try:
                    orquestador.run_all(session)
                except Exception as e:
                    session.close()
                    print(f"[Startup failed in seeders: {e}")
                    raise
            
        yield
        self.db_manager.engine.dispose()

    
def createapp() -> FastAPI:
    config = get_configuration()
    db_manager = get_db_manager()
    
    return Application(config=config, db_manager=db_manager).build()
            
            # Aquí conectas los routers de tus módulos:
            # self.app.include_router(usuarios_router, prefix="/api/usuarios", tags=["Usuarios"])

app = createapp()

if __name__=="__main__":
    import uvicorn
    
    config = get_configuration()
    
    uvicorn.run(
        app, 
        host=config.get("uvicorn.url_host", ""), 
        port=config.get("uvicorn.port", 0), 
        reload=False
    )
