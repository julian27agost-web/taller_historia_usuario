from registro import Registro

sistema = Registro()

sistema.registrar_entrada("ABC123", "Toyota", "Rojo")
sistema.asignar_chofer("ABC123", "Juan Perez", "123456", "LIC001")
sistema.registrar_salida("ABC123")

sistema.consultar()