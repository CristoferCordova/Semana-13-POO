# ui/app_tkinter.py
import tkinter as tk
from tkinter import ttk, messagebox

# Importamos nuestro modelo para poder crear objetos Vehiculo desde la interfaz
from modelos.vehiculo import Vehiculo

# Esta clase se encarga puramente de lo visual con Tkinter
class GarajeAppUI:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio
        
        # Requisito: Título de la aplicación
        self.root.title("Sistema Básico de Gestión de Garaje")
        self.root.geometry("500x400")

        # Llamamos a la función que dibuja todos los elementos en pantalla
        self._crear_widgets()

    def _crear_widgets(self):
        # --- Formulario de ingreso ---
        frame_form = tk.Frame(self.root)
        frame_form.pack(pady=10)

        # Requisito: Campos de texto para ingresar información del vehículo
        tk.Label(frame_form, text="Placa:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_placa = tk.Entry(frame_form)
        self.entry_placa.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Marca:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_marca = tk.Entry(frame_form)
        self.entry_marca.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="Propietario:").grid(row=2, column=0, padx=5, pady=5)
        self.entry_propietario = tk.Entry(frame_form)
        self.entry_propietario.grid(row=2, column=1, padx=5, pady=5)

        # --- Zona de Botones ---
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=5)

        # Requisito: Botón Agregar vehículo y Botón Limpiar (conectados a sus funciones)
        btn_agregar = tk.Button(frame_botones, text="Agregar vehículo", command=self.registrar_vehiculo)
        btn_agregar.grid(row=0, column=0, padx=10)

        btn_limpiar = tk.Button(frame_botones, text="Limpiar", command=self.limpiar_campos)
        btn_limpiar.grid(row=0, column=1, padx=10)

        # --- Tabla de visualización ---
        # Requisito: Una lista o tabla donde se muestren los vehículos registrados
        frame_tabla = tk.Frame(self.root)
        frame_tabla.pack(pady=10, fill="both", expand=True)

        columnas = ("Placa", "Marca", "Propietario")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        
        # Configuramos los encabezados de la tabla
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=150)
        
        self.tabla.pack(fill="both", expand=True)

    # --- Requisito: Implementar eventos de botones para interactuar ---
    
    def registrar_vehiculo(self):
        # Usamos .strip() por si el usuario deja espacios en blanco al inicio o final
        placa = self.entry_placa.get().strip()
        marca = self.entry_marca.get().strip()
        propietario = self.entry_propietario.get().strip()

        if not placa or not marca or not propietario:
            messagebox.showwarning("Atención", "Por favor, llena todos los campos.")
            return

        # --- Validación de placa duplicada consultando al servicio ---
        if self.servicio.existe_placa(placa):
            messagebox.showerror("Error", f"La placa {placa} ya se encuentra registrada.")
            return

        nuevo_vehiculo = Vehiculo(placa, marca, propietario)
        self.servicio.agregar_vehiculo(nuevo_vehiculo)

        self.actualizar_tabla()
        self.limpiar_campos()
        messagebox.showinfo("Éxito", "Vehículo registrado correctamente.")
        
    def limpiar_campos(self):
        # Requisito: Limpiar los campos del formulario
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)

    def actualizar_tabla(self):
        # Primero borramos todos los datos visuales de la tabla actual
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Traemos la lista actualizada desde la lógica y la redibujamos fila por fila
        vehiculos = self.servicio.obtener_vehiculos()
        for v in vehiculos:
            self.tabla.insert("", tk.END, values=(v.placa, v.marca, v.propietario))