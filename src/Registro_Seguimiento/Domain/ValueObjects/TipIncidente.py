class TipoIncidente:
    def __init__(self, tipo):
        self.tipo = tipo

    def es_hardware(self):
        return self.tipo == "hardware"

    def es_software(self):
        return self.tipo == "software"

    def es_red(self):
        return self.tipo == "red"

    def es_perifericos(self):
        return self.tipo == "perifericos"

    def es_otro(self):
        return self.tipo == "otro"