class BaseDatos:
    def __init__(self):
        self.registros = []

    def guardar(self, carro):
        self.registros.append(carro)

    def obtener_todos(self):
        return self.registros