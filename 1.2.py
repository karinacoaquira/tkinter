import tkinter as tk
from tkinter import filedialog, messagebox

# Función para abrir un archivo
def open_file():
    filepath = filedialog.askopenfilename()
    if filepath:
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                text_area.delete(1.0, tk.END)
                text_area.insert(tk.END, file.read())
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

# Crear ventana principal
root = tk.Tk()
root.title("Editor de Texto Simple")

# Área de texto
text_area = tk.Text(root, wrap="word")
text_area.pack(expand=True, fill="both")

# Crear barra de menú
menubar = tk.Menu(root)

# Crear menú "Archivo"
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="Abrir", command=open_file)
file_menu.add_command(label="Guardar")  # Puedes implementar esta función después
file_menu.add_separator()
file_menu.add_command(label="Salir", command=root.quit)

# Agregar menú "Archivo" a la barra
menubar.add_cascade(label="Archivo", menu=file_menu)

# Configurar la ventana para usar la barra de menú
root.config(menu=menubar)

# Iniciar el bucle de la app
root.mainloop()
