# servicios/garaje_servicio.py

# Esta clase maneja la lógica central, separando los datos de la interfaz visual.
# Con esto cumplimos la arquitectura modular (separar responsabilidades).
class GarajeServicio:
    def __init__(self):
        # Usamos una lista en memoria para almacenar los vehículos que vayan ingresando
        self.vehiculos = []
    
    def existe_placa(self, placa):
        for v in self.vehiculos:
            if v.placa.upper() == placa.upper():
                return True
        return False

    def agregar_vehiculo(self, vehiculo):
        # Método encargado de registrar el vehículo en el sistema
        self.vehiculos.append(vehiculo)

    def obtener_vehiculos(self):
        # Nos sirve para poder recuperar los datos y luego mostrarlos en la tabla
        return self.vehiculos