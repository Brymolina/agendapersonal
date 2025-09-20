import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry   # use este widget como calendario tipo DatePicker


class AgendaPersonal:
    def __init__(self, root):
        self.root = root
        self.root.title("Agenda Personal")
        self.root.geometry("700x400")

        # frame principal donde va todo lo que vamos a colocar
        frame_principal = ttk.Frame(self.root, padding="10")
        frame_principal.pack(fill="both", expand=True)

        # frame para la tabla de los eventos
        frame_lista = ttk.Frame(frame_principal)
        frame_lista.pack(side="top", fill="both", expand=True)

        # tabla TreeView
        self.tree = ttk.Treeview(frame_lista, columns=("Fecha", "Hora", "Descripción"), show="headings", height=10)
        self.tree.heading("Fecha", text="Fecha")
        self.tree.heading("Hora", text="Hora")
        self.tree.heading("Descripción", text="Descripción")
        self.tree.pack(side="left", fill="both", expand=True)

        # scrollbar vertical
        scrollbar = ttk.Scrollbar(frame_lista, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # frame para los campos de entrada
        frame_formulario = ttk.LabelFrame(frame_principal, text="Agregar nuevo evento")
        frame_formulario.pack(side="top", fill="x", pady=10)

        # campo fecha con DatePicker
        ttk.Label(frame_formulario, text="Fecha:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_fecha = DateEntry(frame_formulario, width=12, background="darkblue", foreground="white", borderwidth=2, date_pattern="yyyy-mm-dd")
        self.entry_fecha.grid(row=0, column=1, padx=5, pady=5)

        # campo hora
        ttk.Label(frame_formulario, text="Hora:").grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.entry_hora = ttk.Entry(frame_formulario, width=10)
        self.entry_hora.grid(row=0, column=3, padx=5, pady=5)

        # campo descripción
        ttk.Label(frame_formulario, text="Descripción:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_desc = ttk.Entry(frame_formulario, width=40)
        self.entry_desc.grid(row=1, column=1, columnspan=3, padx=5, pady=5)

        # frame de botones
        frame_botones = ttk.Frame(frame_principal)
        frame_botones.pack(side="bottom", fill="x", pady=10)

        # botón agregar
        btn_agregar = ttk.Button(frame_botones, text="Agregar Evento", command=self.agregar_evento)
        btn_agregar.pack(side="left", padx=10)

        # botón eliminar
        btn_eliminar = ttk.Button(frame_botones, text="Eliminar Evento Seleccionado", command=self.eliminar_evento)
        btn_eliminar.pack(side="left", padx=10)

        # botón salir
        btn_salir = ttk.Button(frame_botones, text="Salir", command=self.root.quit)
        btn_salir.pack(side="right", padx=10)

    # función para agregar evento
    def agregar_evento(self):
        fecha = self.entry_fecha.get()
        hora = self.entry_hora.get()
        desc = self.entry_desc.get()

        if fecha and hora and desc:
            self.tree.insert("", "end", values=(fecha, hora, desc))
            self.entry_hora.delete(0, tk.END)
            self.entry_desc.delete(0, tk.END)
        else:
            messagebox.showwarning("Campos vacíos", "Faltan datos para agregar el evento.")

    # función para eliminar evento
    def eliminar_evento(self):
        seleccionado = self.tree.selection()
        if seleccionado:
            confirmar = messagebox.askyesno("Confirmar", "¿Seguro que deseas eliminar este evento?")
            if confirmar:
                for item in seleccionado:
                    self.tree.delete(item)
        else:
            messagebox.showinfo("Sin selección", "Primero selecciona un evento para eliminarlo.")


# ejecutar app
if __name__ == "__main__":
    root = tk.Tk()
    app = AgendaPersonal(root)
    root.mainloop()