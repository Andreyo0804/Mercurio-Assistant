import customtkinter as ctk


class ResumenPanel(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.registros = []

        self.crear()

    # ---------------------------------------------------------

    def crear(self):

        ctk.CTkLabel(
            self,
            text="Resumen del día",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=(15,10))

        self.texto = ctk.CTkTextbox(
            self,
            width=330,
            height=300
        )

        self.texto.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.lbl_total = ctk.CTkLabel(
            self,
            text="Total: 00:00",
            font=("Segoe UI",18,"bold")
        )

        self.lbl_total.pack(pady=10)

        self.btn_registrar = ctk.CTkButton(
            self,
            text="Registrar en Google Sheets",
            height=40
        )

        self.btn_eliminar = ctk.CTkButton(
            self,
            text="🗑 Eliminar última actividad",
            fg_color="#C0392B",
            hover_color="#922B21"
        )

        self.btn_editar = ctk.CTkButton(
     self,
     text="✏ Editar última actividad"
)

        self.btn_editar.pack(
            fill="x",
            padx=15,
            pady=(0,10)
        )

        self.btn_eliminar.pack(
            fill="x",
            padx=15,
            pady=(0,10)
        )

        self.btn_registrar.pack(
            fill="x",
            padx=15,
            pady=(0,15)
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

        self.texto.delete("1.0","end")

        total = 0

        cliente_actual = ""

        for r in self.registros:

            if r["cliente"] != cliente_actual:

                cliente_actual = r["cliente"]

                self.texto.insert("end", f'{r["nombre"]}\n\n'
)

                self.texto.insert(
                    "end",
                    "-"*28 + "\n"
                )

            self.texto.insert(
                "end",
                f'{r["inicio"]} - {r["fin"]}\n'
            )

            self.texto.insert(
                "end",
                f'{r["actividad"]}\n\n'
            )

            total += r["duracion"]

        horas = total // 60

        minutos = total % 60

        self.lbl_total.configure(

            text=f"Total: {horas:02d}:{minutos:02d}"

        )