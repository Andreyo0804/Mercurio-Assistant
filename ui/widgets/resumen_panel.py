import customtkinter as ctk
from CTkListbox import CTkListbox


class ResumenPanel(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.registros = []
        self.mapa_indices = []

        self.crear()

    # ---------------------------------------------------------

    def crear(self):

        ctk.CTkLabel(
            self,
            text="Resumen del día",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=(15, 10))

        self.lista = CTkListbox(
            self,
            width=330,
            height=320
        )

        self.lista.pack(
            fill="x",
            padx=10,
            pady=10
        )

        self.lbl_total = ctk.CTkLabel(
            self,
            text="Total: 00:00",
            font=("Segoe UI", 18, "bold")
        )

        self.lbl_total.pack(pady=10)

        self.btn_editar = ctk.CTkButton(
            self,
            text="✏ Editar actividad seleccionada"
        )

        self.btn_editar.pack(
            fill="x",
            padx=15,
            pady=(0, 10)
        )

        self.btn_eliminar = ctk.CTkButton(
            self,
            text="🗑 Eliminar actividad seleccionada",
            fg_color="#C0392B",
            hover_color="#922B21"
        )

        self.btn_eliminar.pack(
            fill="x",
            padx=15,
            pady=(0, 10)
        )

        self.btn_registrar = ctk.CTkButton(
            self,
            text="Registrar en Google Sheets",
            height=40
        )

        self.btn_registrar.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

    # ---------------------------------------------------------

    def limpiar(self):

        self.registros.clear()
        self.refrescar()

    # ---------------------------------------------------------

    def agregar(self, registro):

        self.registros.append(registro)
        self.refrescar()

    # ---------------------------------------------------------

    def refrescar(self):

        self.lista.delete("all")

        self.mapa_indices.clear()

        total = 0

        cliente_actual = ""

        for indice, r in enumerate(self.registros):

            if r["cliente"] != cliente_actual:

                cliente_actual = r["cliente"]

                self.lista.insert(
                    "END",
                    f"===== {cliente_actual} ====="
                )

                # El encabezado no representa un registro
                self.mapa_indices.append(None)

            texto = (
                f'{r["inicio"]} - {r["fin"]} | '
                f'{r["nombre"]}'
            )

            self.lista.insert("END", texto)

            self.mapa_indices.append(indice)

            total += r["duracion"]

        horas = total // 60
        minutos = total % 60

        self.lbl_total.configure(
            text=f"Total: {horas:02d}:{minutos:02d}"
        )

    # ---------------------------------------------------------

    def indice_seleccionado(self):

        fila = self.lista.curselection()

        if fila is None:
            return None

        if fila >= len(self.mapa_indices):
            return None

        return self.mapa_indices[fila]