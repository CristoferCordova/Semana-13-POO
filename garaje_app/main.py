# main.py
import tkinter as tk
from servicios.garaje_servicio import GarajeServicio
from ui.app_tkinter import GarajeAppUI

# Archivo que inicia la aplicación conectando todas las piezas (arquitectura modular)
def main():
    # 1. Arrancamos la ventana base de Tkinter
    root = tk.Tk()
    
    # 2. Instanciamos la lógica del negocio (el servicio)
    servicio = GarajeServicio()
    
    # 3. Instanciamos la interfaz gráfica inyectándole el servicio para que se comuniquen
    app = GarajeAppUI(root, servicio)
    
    # 4. Ponemos la aplicación en bucle para que la ventana no se cierre sola
    root.mainloop()

if __name__ == "__main__":
    main()