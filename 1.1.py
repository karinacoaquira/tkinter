import tkinter as tk
import math

# Función para calcular el resultado
def calculate():
    try:
        result.set(eval(entry.get()))
    except Exception:
        result.set("Error")

# Crear la ventana principal
root = tk.Tk()
root.title("Calculadora Científica")

# Campo de entrada
entry = tk.Entry(root, width=40, borderwidth=5)
entry.grid(row=0, column=0, columnspan=4)

# Resultado
result = tk.StringVar()
tk.Label(root, textvariable=result).grid(row=1, column=0, columnspan=4)

# Botones de números y operaciones básicas
tk.Button(root, text="7", command=lambda: entry.insert(tk.END, "7")).grid(row=2, column=0)
tk.Button(root, text="+", command=lambda: entry.insert(tk.END, "+")).grid(row=2, column=3)

# Botón de igual para calcular
tk.Button(root, text="=", command=calculate).grid(row=5, column=3)

# Botón para funciones científicas (ejemplo: seno)
tk.Button(root, text="sin", command=lambda: entry.insert(tk.END, "math.sin(")).grid(row=5, column=0)

# Iniciar la aplicación
root.mainloop()
