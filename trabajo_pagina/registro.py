from datetime import datetime
from carro import Carro
from chofer import Chofer
from base_datos import BaseDatos

class Registro:
    def __init__(self):
        self.bd = BaseDatos()

    def registrar_entrada(self, placa, modelo, color):
        carro = Carro(placa, modelo, color)
        carro.set_fecha_entrada(datetime.now())
        self.bd.guardar(carro)
        print("Entrada registrada correctamente")

    def asignar_chofer(self, placa, nombre, documento, licencia):
        for carro in self.bd.obtener_todos():
            if carro.get_placa() == placa:
                chofer = Chofer(nombre, documento, licencia)
                carro.set_chofer(chofer)
                print("Chofer asignado correctamente")
                return
        print("Carro no encontrado")

    def registrar_salida(self, placa):
        for carro in self.bd.obtener_todos():
            if carro.get_placa() == placa:
                carro.set_fecha_salida(datetime.now())
                print("Salida registrada correctamente")
                return
        print("Carro no encontrado")

    def consultar(self, placa=None, nombre_chofer=None):
        for carro in self.bd.obtener_todos():
            if placa and carro.get_placa() != placa:
                continue

            chofer = carro.get_chofer()

            if nombre_chofer and (chofer is None or chofer.get_nombre() != nombre_chofer):
                continue

            print("\n--- REGISTRO ---")
            print(f"Placa: {carro.get_placa()}")
            print(f"Modelo: {carro.get_modelo()}")
            print(f"Color: {carro.get_color()}")
            print(f"Entrada: {carro.get_fecha_entrada()}")
            print(f"Salida: {carro.get_fecha_salida()}")

            if chofer:
                print(f"Chofer: {chofer.get_nombre()}")
                print(f"Documento: {chofer.get_documento()}")
                print(f"Licencia: {chofer.get_licencia()}")
            else:
                print("Chofer: No asignado")