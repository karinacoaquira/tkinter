import tkinter as tk
from tkinter import messagebox

def saludar():
    nombre = entrada.get()
    if nombre:
        messagebox.showinfo("Saludo", f"¡Hola, {nombre}!")
    else:
        messagebox.showwarning("Advertencia", "Por favor, introduce tu nombre.")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Saludo")

# Campo de entrada de texto
entrada = tk.Entry(ventana)
entrada.pack(pady=10)

# Botón para saludar
boton = tk.Button(ventana, text="Saludar", command=saludar)
boton.pack(pady=5)

# Ejecutar la aplicación
ventana.mainloop()
