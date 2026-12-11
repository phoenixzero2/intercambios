'''
Created on Nov 24, 2026

@author: lmo
'''
from abc import ABC, abstractmethod
from sqlalchemy.orm import Session
from typing import List

class BaseSeeder(ABC):
    order: int = 100 #Controla los catalogos que se insertaran primero
    
    @abstractmethod
    def run(self, session: Session) -> None:
        pass
    
class DatabaseSeeder:
    def __init__(self, seeders: List[BaseSeeder]):
        #Ordena seeders en base al atributo order (menor a mayor)
        self.seeders = sorted(seeders, key=lambda s: s.order)
    
    def run_all(self, session:Session) -> None:
        for seeder in self.seeders:
            seeder.run(session)
        
        session.commit()