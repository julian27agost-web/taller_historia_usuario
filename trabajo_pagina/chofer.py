class Chofer:
    def __init__(self, nombre, documento, licencia):
        self.nombre = nombre
        self.documento = documento
        self.licencia = licencia

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nuevo_dato):
        self.nombre = nuevo_dato

    def get_documento(self):
        return self.documento

    def set_documento(self, nuevo_dato):
        self.documento = nuevo_dato

    def get_licencia(self):
        return self.licencia

    def set_licencia(self, nuevo_dato):
        self.licencia = nuevo_dato