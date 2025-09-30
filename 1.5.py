import tkinter as tk
from tkinter import messagebox

# Función que simula la generación de un gráfico
def plot_data():
    # En una implementación real, aquí se usaría Matplotlib
    # para generar un gráfico y mostrarlo dentro del Frame de Tkinter
    messagebox.showinfo("Visualizador", "Mostrando gráfico de datos (conceptual)")

# Crear ventana principal
root = tk.Tk()
root.title("Visualizador de Datos")

# Etiqueta con datos simulados
data_label = tk.Label(root, text="Datos a visualizar (simulados): [1, 2, 5, 3, 7]")
data_label.pack(pady=10)

# Botón para generar gráfico
plot_button = tk.Button(root, text="Generar Gráfico", command=plot_data)
plot_button.pack(pady=5)

# Lugar reservado para el gráfico (en una app real se usaría Matplotlib aquí)
# plot_frame = tk.Frame(root)
# plot_frame.pack(expand=True, fill="both")

# Ejecutar la aplicación
root.mainloop()
