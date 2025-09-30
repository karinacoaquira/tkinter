import tkinter as tk
from tkinter import messagebox

# Función para añadir una tarea
def add_task():
    task = task_entry.get()
    if task:
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Advertencia", "Por favor, introduce una tarea.")

# Función para eliminar una tarea seleccionada
def delete_task():
    try:
        selected_task_index = task_listbox.curselection()[0]
        task_listbox.delete(selected_task_index)
    except IndexError:
        messagebox.showwarning("Advertencia", "Selecciona una tarea para eliminar.")

# Crear ventana principal
root = tk.Tk()
root.title("Gestor de Tareas")

# Campo de entrada para nuevas tareas
task_entry = tk.Entry(root, width=50)
task_entry.pack(pady=10)

# Botón para añadir tarea
add_button = tk.Button(root, text="Añadir Tarea", command=add_task)
add_button.pack()

# Lista de tareas
task_listbox = tk.Listbox(root, width=50, height=10)
task_listbox.pack(pady=10)

# Botón para eliminar tarea
delete_button = tk.Button(root, text="Eliminar Tarea", command=delete_task)
delete_button.pack()

# Ejecutar la app
root.mainloop()
