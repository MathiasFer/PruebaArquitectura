class Laboratorio:
    def __init__(self, codigo, nombre, edificio, piso, maquinas, activo):
        self.codigo = codigo
        self.nombre = nombre
        self.edificio = edificio
        self.piso = piso
        self.maquinas = maquinas
        self.activo = activo

    def es_activo(self):
        return self.activo

