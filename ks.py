import tkinter as tk
from tkinter import messagebox

# Función que se ejecuta al hacer clic en el botón
def saludar():
    karina = entrada.get()
    if karina:
        messagebox.showinfo("Saludo", f"¡Hola, {karina}!")
    else:
        messagebox.showwarning("Advertencia", "Por favor, introduce tu karina.")

# Crear la ventana principal de la aplicación
ventana = tk.Tk()
ventana.title("Mi Primera GUI")
ventana.geometry("500x150")  # Establece el tamaño inicial de la ventana

# Crear y configurar widgets (elementos de la interfaz)
etiqueta = tk.Label(ventana, text="Introduce tu nombre:")
entrada = tk.Entry(ventana, width=25)  # Se aumenta el ancho para mejor visualización
boton = tk.Button(ventana, text="Saludar", command=saludar)

# Organizar los widgets en la ventana (gestión de layout)
etiqueta.pack(pady=10)   # Añade un espacio vertical de 10 píxeles
entrada.pack(pady=5)
boton.pack(pady=10)

# Iniciar el bucle principal de eventos de la GUI
ventana.mainloop()
