import tkinter as tk

# Función para convertir unidades
def convert_units():
    try:
        value = float(input_value.get())
        unit_from = unit_from_var.get()
        unit_to = unit_to_var.get()
        result = "N/A"

        # Lógica de conversión simplificada
        if unit_from == "Metros" and unit_to == "Pies":
            result = f"{value * 3.28084:.2f} pies"
        elif unit_from == "Pies" and unit_to == "Metros":
            result = f"{value / 3.28084:.2f} metros"
        elif unit_from == unit_to:
            result = f"{value:.2f} {unit_to}"
        else:
            result = "Conversión no soportada"

        output_result.set(result)
    except ValueError:
        output_result.set("Entrada inválida")

# Crear ventana principal
root = tk.Tk()
root.title("Conversor de Unidades")

# Lista de unidades disponibles
units = ["Metros", "Pies", "Kilogramos", "Libras"]  # Aún no implementadas todas

# Variables para selección de unidades
unit_from_var = tk.StringVar(root)
unit_from_var.set(units[0])  # Valor por defecto

unit_to_var = tk.StringVar(root)
unit_to_var.set(units[1])  # Valor por defecto

# Entrada del valor numérico
input_value = tk.Entry(root)
input_value.pack(pady=5)

# Menús desplegables para elegir unidades
tk.OptionMenu(root, unit_from_var, *units).pack()
tk.OptionMenu(root, unit_to_var, *units).pack()

# Botón para realizar la conversión
tk.Button(root, text="Convertir", command=convert_units).pack(pady=5)

# Mostrar el resultado
output_result = tk.StringVar()
tk.Label(root, textvariable=output_result).pack(pady=5)

# Ejecutar la aplicación
root.mainloop()
