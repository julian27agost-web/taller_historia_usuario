class Carro:
    def __init__(self, placa, modelo, color):
        self.placa = placa
        self.modelo = modelo 
        self.color = color 
        self.fecha_entrada = None
        self.fecha_salida = None
        self.chofer = None

    def get_placa(self):
        return self.placa
    
    def set_placa(self, nuevo_dato):
        self.placa = nuevo_dato
    
    def get_modelo(self):
        return self.modelo 
    
    def set_modelo(self, nuevo_dato):
        self.modelo = nuevo_dato

    def get_color(self):
        return self.color 
    
    def set_color(self, nuevo_dato):
        self.color = nuevo_dato

    def get_fecha_entrada(self):
        return self.fecha_entrada

    def set_fecha_entrada(self, fecha):
        self.fecha_entrada = fecha

    def get_fecha_salida(self):
        return self.fecha_salida

    def set_fecha_salida(self, fecha):
        self.fecha_salida = fecha

    def get_chofer(self):
        return self.chofer

    def set_chofer(self, chofer):
        self.chofer = chofer

    def ver_info(self):
        print(f"Placa: {self.placa}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")