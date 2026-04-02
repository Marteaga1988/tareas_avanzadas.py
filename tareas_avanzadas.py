import tkinter as tk

# =========================
# FUNCIONES
# =========================

def agregar_tarea(event=None):
    tarea = entrada.get()
    if tarea != "":
        lista.insert(tk.END, tarea)
        entrada.delete(0, tk.END)

def marcar_completada(event=None):
    seleccion = lista.curselection()
    if seleccion:
        texto = lista.get(seleccion)
        if not texto.startswith("✔ "):
            lista.delete(seleccion)
            lista.insert(seleccion, "✔ " + texto)
            lista.itemconfig(seleccion, fg="gray")  # color diferente

def eliminar_tarea(event=None):
    seleccion = lista.curselection()
    if seleccion:
        lista.delete(seleccion)

def cerrar_app(event=None):
    ventana.destroy()

# =========================
# VENTANA
# =========================

ventana = tk.Tk()
ventana.title("Lista de Tareas con Atajos - Maribel")
ventana.geometry("450x400")

# =========================
# ENTRADA
# =========================

entrada = tk.Entry(ventana, width=40)
entrada.pack(pady=10)

# ENTER agrega tarea
entrada.bind("<Return>", agregar_tarea)

# =========================
# BOTONES
# =========================

tk.Button(ventana, text="Añadir Tarea", command=agregar_tarea).pack(pady=5)
tk.Button(ventana, text="Marcar como Completada", command=marcar_completada).pack(pady=5)
tk.Button(ventana, text="Eliminar Tarea", command=eliminar_tarea).pack(pady=5)

# =========================
# LISTA
# =========================

lista = tk.Listbox(ventana, width=50, height=15)
lista.pack(pady=10)

# =========================
# ATAJOS DE TECLADO
# =========================

ventana.bind("c", marcar_completada)     # tecla C
ventana.bind("C", marcar_completada)

ventana.bind("<Delete>", eliminar_tarea) # tecla Delete
ventana.bind("d", eliminar_tarea)        # tecla D

ventana.bind("<Escape>", cerrar_app)     # tecla ESC

# =========================
# EJECUTAR
# =========================

ventana.mainloop()