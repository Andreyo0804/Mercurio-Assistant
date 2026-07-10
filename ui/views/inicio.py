import customtkinter as ctk


class InicioView(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.master = master

        self.crear()

    def crear(self):

        titulo = ctk.CTkLabel(
            self,
            text="Mercurio Assistant",
            font=("Segoe UI", 30, "bold")
        )

        titulo.pack(pady=30)

        boton = ctk.CTkButton(
            self,
            text="📝 Registro Diario",
            width=280,
            height=45,
            command=self.master.mostrar_registro
        )

        boton.pack(pady=30)