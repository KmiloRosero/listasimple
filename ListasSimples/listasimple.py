import tkinter as tk
from tkinter import messagebox


class Tarea:
    def __init__(self, titulo, descripcion, estado="Pendiente"):
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = estado
        self.siguiente = None


class ListaTareas:
    def __init__(self):
        self.cabecera = None
        self.ultimo = None

    def agregar(self, titulo, descripcion):
        nueva = Tarea(titulo, descripcion)
        if self.cabecera is None:
            self.cabecera = nueva
            self.ultimo = nueva
        else:
            self.ultimo.siguiente = nueva
            self.ultimo = nueva

    def eliminar(self, titulo):
        actual = self.cabecera
        anterior = None
        while actual is not None:
            if actual.titulo == titulo:
                if anterior is None:
                    self.cabecera = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                if actual.siguiente is None:
                    self.ultimo = anterior
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def completar(self, titulo):
        actual = self.cabecera
        while actual is not None:
            if actual.titulo == titulo:
                actual.estado = "Completada"
                return True
            actual = actual.siguiente
        return False

    def obtener_tareas(self):
        tareas = []
        actual = self.cabecera
        while actual is not None:
            tareas.append(actual)
            actual = actual.siguiente
        return tareas

    def cadena_visual(self):
        tareas = self.obtener_tareas()
        if not tareas:
            return "NULL"
        return " → ".join([t.titulo for t in tareas]) + " → NULL"


class App:
    def __init__(self, root):
        self.lista = ListaTareas()
        self.root = root
        self.root.title("Taller - Lista de Tareas Pendientes")
        self.root.geometry("560x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f4f8")

        self._construir_ui()

        self.lista.agregar("Comprar alimentos", "Ir al supermercado")
        self.lista.agregar("Estudiar Python", "Repasar listas simples")
        self.lista.agregar("Lavar ropa", "Ropa de la semana")
        self._actualizar_vista()

    def _construir_ui(self):
        tk.Label(self.root, text="Lista de Tareas Pendientes",
                 font=("Helvetica", 15, "bold"),
                 bg="#f0f4f8", fg="#2d3748").pack(pady=(16, 2))

        tk.Label(self.root, text="Estructuras de Datos — Listas Simples (POO)",
                 font=("Helvetica", 9), bg="#f0f4f8", fg="#718096").pack()

        frame_campos = tk.Frame(self.root, bg="#f0f4f8")
        frame_campos.pack(pady=10, padx=30, fill="x")

        tk.Label(frame_campos, text="Título:", font=("Helvetica", 10),
                 bg="#f0f4f8").grid(row=0, column=0, sticky="w")
        self.entrada_titulo = tk.Entry(frame_campos, width=38,
                                       font=("Helvetica", 10),
                                       relief="solid", bd=1)
        self.entrada_titulo.grid(row=0, column=1, padx=(6, 0), ipady=3)

        tk.Label(frame_campos, text="Descripción:", font=("Helvetica", 10),
                 bg="#f0f4f8").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.entrada_desc = tk.Entry(frame_campos, width=38,
                                     font=("Helvetica", 10),
                                     relief="solid", bd=1)
        self.entrada_desc.grid(row=1, column=1, padx=(6, 0), ipady=3, pady=(6, 0))

        frame_botones = tk.Frame(self.root, bg="#f0f4f8")
        frame_botones.pack(pady=8)

        tk.Button(frame_botones, text="Agregar",
                  font=("Helvetica", 10, "bold"),
                  bg="#4a90d9", fg="white", relief="flat",
                  padx=12, pady=4, cursor="hand2",
                  command=self._agregar).pack(side="left", padx=4)

        tk.Button(frame_botones, text="✔ Completar",
                  font=("Helvetica", 10),
                  bg="#38a169", fg="white", relief="flat",
                  padx=12, pady=4, cursor="hand2",
                  command=self._completar).pack(side="left", padx=4)

        tk.Button(frame_botones, text="🗑 Eliminar",
                  font=("Helvetica", 10),
                  bg="#e53e3e", fg="white", relief="flat",
                  padx=12, pady=4, cursor="hand2",
                  command=self._eliminar).pack(side="left", padx=4)

        frame_lista = tk.Frame(self.root, bg="#f0f4f8")
        frame_lista.pack(padx=30, fill="both")

        scrollbar = tk.Scrollbar(frame_lista)
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(frame_lista,
                                  font=("Helvetica", 10),
                                  height=9,
                                  selectbackground="#4a90d9",
                                  activestyle="none",
                                  relief="solid", bd=1,
                                  yscrollcommand=scrollbar.set)
        self.listbox.pack(fill="both")
        scrollbar.config(command=self.listbox.yview)

        tk.Frame(self.root, height=1, bg="#cbd5e0").pack(fill="x", padx=30, pady=(10, 0))

        tk.Label(self.root, text="Estructura de la lista:",
                 font=("Helvetica", 9, "bold"),
                 bg="#f0f4f8", fg="#4a5568").pack(pady=(8, 2))

        self.lbl_cadena = tk.Label(self.root, text="NULL",
                                   font=("Courier", 9),
                                   bg="#edf2f7", fg="#2d3748",
                                   wraplength=500, justify="left",
                                   relief="solid", bd=1, padx=8, pady=6)
        self.lbl_cadena.pack(padx=30, fill="x")

    def _agregar(self):
        titulo = self.entrada_titulo.get().strip()
        desc = self.entrada_desc.get().strip()
        if not titulo:
            messagebox.showwarning("Campo vacío", "El título es obligatorio.")
            return
        self.lista.agregar(titulo, desc)
        self.entrada_titulo.delete(0, tk.END)
        self.entrada_desc.delete(0, tk.END)
        self._actualizar_vista()

    def _completar(self):
        seleccion = self.listbox.curselection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "Selecciona una tarea.")
            return
        titulo = self.listbox.get(seleccion[0]).split(" | ")[0].strip()
        self.lista.completar(titulo)
        self._actualizar_vista()

    def _eliminar(self):
        seleccion = self.listbox.curselection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "Selecciona una tarea.")
            return
        titulo = self.listbox.get(seleccion[0]).split(" | ")[0].strip()
        self.lista.eliminar(titulo)
        self._actualizar_vista()

    def _actualizar_vista(self):
        self.listbox.delete(0, tk.END)
        for t in self.lista.obtener_tareas():
            icono = "✔" if t.estado == "Completada" else "○"
            self.listbox.insert(tk.END, f"{t.titulo} | {t.descripcion} | {icono} {t.estado}")
        self.lbl_cadena.config(text=self.lista.cadena_visual())


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()