import customtkinter as ctk


class RegistroCard(ctk.CTkFrame):

    def __init__(
        self,
        master,
        registro,
        on_delete=None
    ):

        super().__init__(master)

        self.registro = registro
        self.on_delete = on_delete

        self.crear()

    # =====================================================

    def crear(self):

        # Horario

        lbl_hora = ctk.CTkLabel(

            self,

            text=f'{self.registro["inicio"]} - {self.registro["fin"]}',

            font=("Segoe UI", 15, "bold")

        )

        lbl_hora.pack(anchor="w", padx=10, pady=(8, 0))

        # Actividad

        lbl_actividad = ctk.CTkLabel(

            self,

            text=self.registro["actividad"],

            justify="left",

            wraplength=260

        )

        lbl_actividad.pack(anchor="w", padx=10)

        # Duración

        lbl_duracion = ctk.CTkLabel(

            self,

            text=f'{self.registro["duracion"]} minutos'

        )

        lbl_duracion.pack(anchor="w", padx=10)

        # Botones

        botones = ctk.CTkFrame(

            self,

            fg_color="transparent"

        )

        botones.pack(

            fill="x",

            padx=8,

            pady=8

        )

        ctk.CTkButton(

            botones,

            text="🗑 Eliminar",

            width=110,

            fg_color="#C0392B",

            hover_color="#922B21",

            command=self.eliminar

        ).pack(side="right")

    # =====================================================

    def eliminar(self):

        if self.on_delete:

            self.on_delete(self)