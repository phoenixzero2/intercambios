'''
Created on Nov 24, 2026

@author: lmo
'''
from enum import IntEnum

#Estatus de los pedidos
class EstatusIntercambioEnum(IntEnum):
    CREADO = 0
    ACTIVO = 1
    TERMINADO = 2
    CANCELADO = 3