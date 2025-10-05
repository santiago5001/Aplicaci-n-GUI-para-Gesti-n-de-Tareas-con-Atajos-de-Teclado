import tkinter as tk
from tkinter import messagebox


class AppTareas:
    """Clase principal para la Aplicación de Gestión de Tareas (To-Do List)."""

    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Tareas (To-Do List)")
        self.root.geometry("400x450")  # Establece un tamaño inicial

        # Lista para almacenar las tareas (texto y estado: True/False)
        self.tareas = []

        # 1. Configurar la interfaz de usuario
        self._configurar_widgets()

        # 2. Configurar los atajos de teclado
        self._configurar_atajos()

    def _configurar_widgets(self):
        """Inicializa y coloca los widgets de la interfaz."""

        # --- Marco para la entrada de tareas ---
        frame_entrada = tk.Frame(self.root)
        frame_entrada.pack(pady=10)

        # Campo de entrada (Entry) para nuevas tareas
        self.entrada_tarea = tk.Entry(frame_entrada, width=30, font=('Arial', 12))
        self.entrada_tarea.pack(side=tk.LEFT, padx=5)

        # Botón para añadir la tarea
        self.btn_anadir = tk.Button(frame_entrada, text="Añadir Tarea", command=self.anadir_tarea)
        self.btn_anadir.pack(side=tk.LEFT, padx=5)

        # --- Listbox para mostrar las tareas ---
        # Usaremos un Listbox para mostrar las tareas.
        self.lista_tareas = tk.Listbox(
            self.root,
            height=15,
            width=50,
            font=('Arial', 10),
            selectmode=tk.SINGLE  # Permite seleccionar solo una tarea a la vez
        )
        self.lista_tareas.pack(pady=10, padx=20)

        # --- Marco para los botones de acción ---
        frame_acciones = tk.Frame(self.root)
        frame_acciones.pack(pady=10)

        self.btn_completar = tk.Button(frame_acciones, text="Completar", command=self.marcar_completada)
        self.btn_completar.pack(side=tk.LEFT, padx=10)

        self.btn_eliminar = tk.Button(frame_acciones, text="Eliminar", command=self.eliminar_tarea)
        self.btn_eliminar.pack(side=tk.LEFT, padx=10)

    def _configurar_atajos(self):
        """Configura los eventos de atajos de teclado."""
        # Requisito: Cerrar la aplicación con 'Escape'
        self.root.bind('<Escape>', lambda event: self.root.destroy())

        # Requisito: Añadir nueva tarea al presionar 'Enter'
        self.entrada_tarea.bind('<Return>', lambda event: self.anadir_tarea())

        # Requisito: Implementar atajo para marcar/desmarcar como completada (usamos 'Control-c')
        self.root.bind('<Control-c>', lambda event: self.marcar_completada())

        # Requisito: Implementar atajo para eliminar la tarea seleccionada (usamos 'Delete')
        self.root.bind('<Delete>', lambda event: self.eliminar_tarea())
        # Requisito Opcional 'D'
        self.root.bind('<d>', lambda event: self.eliminar_tarea())
        # Requisito Opcional 'd' en mayúscula
        self.root.bind('<D>', lambda event: self.eliminar_tarea())

    # --- LÓGICA COMPLETA DE LA APLICACIÓN ---

    def anadir_tarea(self):
        """Añade la tarea del campo de entrada a la lista."""
        tarea_texto = self.entrada_tarea.get().strip()  # .strip() remueve espacios en blanco

        if tarea_texto:
            # 1. Añadir la tarea como un diccionario (texto y estado inicial: False)
            self.tareas.append({'texto': tarea_texto, 'completada': False})
            self.entrada_tarea.delete(0, tk.END)  # Limpia el campo de entrada

            # 2. Actualizar la interfaz
            self.actualizar_lista()
        else:
            messagebox.showwarning("Advertencia", "Debes escribir una tarea.")

    def actualizar_lista(self):
        """Actualiza el Listbox con las tareas y aplica el feedback visual."""
        self.lista_tareas.delete(0, tk.END)  # Limpia la lista actual

        for i, tarea in enumerate(self.tareas):
            texto = tarea['texto']

            if tarea['completada']:
                # Requisito: Feedback visual (usamos un checkmark y color de fondo)
                texto_mostrado = f"✔️ {texto}"  # Agrega un checkmark
                self.lista_tareas.insert(tk.END, texto_mostrado)

                # Configurar el color de fondo para la tarea completada
                self.lista_tareas.itemconfig(tk.END, {'bg': '#d3f9d3', 'fg': 'gray'})  # Verde claro y texto gris
            else:
                texto_mostrado = f"⏳ {texto}"  # Símbolo de pendiente
                self.lista_tareas.insert(tk.END, texto_mostrado)
                # La tarea pendiente se mantiene con el color por defecto

    def marcar_completada(self):
        """Marca la tarea seleccionada como completada (o revierte su estado)."""
        try:
            # Obtiene el índice de la tarea seleccionada
            indice_seleccionado = self.lista_tareas.curselection()[0]

            # Cambia el estado en la lista interna de Python (toggle)
            tarea_actual = self.tareas[indice_seleccionado]
            tarea_actual['completada'] = not tarea_actual['completada']

            # Actualiza la interfaz para reflejar el cambio visual
            self.actualizar_lista()

        except IndexError:
            # message box por si el usuario presiona el botón/atajo sin seleccionar nada
            messagebox.showwarning("Advertencia", "Debes seleccionar una tarea para marcarla.")

    def eliminar_tarea(self):
        """Elimina la tarea seleccionada."""
        try:
            # Obtiene el índice de la tarea seleccionada
            indice_seleccionado = self.lista_tareas.curselection()[0]

            # Elimina la tarea de la lista interna de Python
            del self.tareas[indice_seleccionado]

            # Actualiza la interfaz
            self.actualizar_lista()

        except IndexError:
            # message box por si el usuario presiona el botón/atajo sin seleccionar nada
            messagebox.showwarning("Advertencia", "Debes seleccionar una tarea para eliminarla.")


if __name__ == "__main__":
    root = tk.Tk()
    app = AppTareas(root)
    root.mainloop()