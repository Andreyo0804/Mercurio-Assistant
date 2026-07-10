import customtkinter as ctk

from ui.widgets.registro_card import RegistroCard


class ResumenPanel(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.registros = []

        self.cards = []

        self.crear()

    # ---------------------------------------------------------

    def crear(self):

        ctk.CTkLabel(

            self,

            text="Resumen del día",

            font=("Segoe UI",20,"bold")

        ).pack(pady=(15,10))

        self.frame = ctk.CTkScrollableFrame(

            self,

            width=330,

            height=430

        )

        self.frame.pack(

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

    def eliminar(self, card):

        if card.registro in self.registros:

            self.registros.remove(card.registro)

        self.refrescar()
    # ---------------------------------------------------------

        # ---------------------------------------------------------

    def refrescar(self):

        # Eliminar tarjetas actuales
        for card in self.cards:
            card.destroy()

        self.cards.clear()

        total = 0

        cliente_actual = ""

        for registro in self.registros:

            # Separador por cliente
            if registro["cliente"] != cliente_actual:

                cliente_actual = registro["cliente"]

                titulo = ctk.CTkLabel(

                    self.frame,

                    text=cliente_actual,

                    font=("Segoe UI", 16, "bold"),

                    anchor="w"

                )

                titulo.pack(fill="x", padx=8, pady=(10, 5))

            # Crear tarjeta
            card = RegistroCard(

                self.frame,

                registro,

                on_delete=self.eliminar

            )

            card.pack(

                fill="x",

                padx=5,

                pady=5

            )

            self.cards.append(card)

            total += registro["duracion"]

        horas = total // 60

        minutos = total % 60

        self.lbl_total.configure(

            text=f"Total: {horas:02d}:{minutos:02d}"

        )