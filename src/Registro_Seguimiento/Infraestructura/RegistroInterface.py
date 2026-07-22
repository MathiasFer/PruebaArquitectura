from Domain.Entidades import Usuario, Laboratorio
from Domain.Agregados import Novedad
from Domain.ValueObjects import TipoIncidente, EstadoTicket
arreglo = []
class RegistroInterface:
    def __init__(self):
        self.db = arreglo
    
    def registrar_novedad(self, usuario, lab, maquina, tipo, descripcion):
        novedad = Novedad(usuario, lab, maquina, tipo, descripcion)
        self.db.registrar_novedad(novedad)
        return novedad
    
    