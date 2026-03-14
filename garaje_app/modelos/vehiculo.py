# modelos/vehiculo.py

# Cumpliendo con el requisito de usar clases para representar los datos.
# Esta clase es nuestro modelo básico. Solo se encarga de estructurar la información.
class Vehiculo:
    def __init__(self, placa, marca, propietario):
        # Aquí guardamos la información básica que pide la tarea.
        # Ejemplo: placa="LBA-1234", marca="KIA Xcite", propietario="Cristofer"
        self.placa = placa
        self.marca = marca
        self.propietario = propietario
        