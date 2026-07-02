import customtkinter as ctk


class VistaInicio(ctk.CTkFrame):

    def __init__(self, master, consultor):

        super().__init__(master)

        self.pack(fill="both", expand=True)

        titulo = ctk.CTkLabel(
            self,
            text="Bienvenido",
            font=("Segoe UI", 30, "bold")
        )

        titulo.pack(pady=(40,20))

        nombre = ctk.CTkLabel(
            self,
            text=consultor,
            font=("Segoe UI",26,"bold")
        )

        nombre.pack(pady=20)

        estado = ctk.CTkTextbox(
            self,
            width=700,
            height=250
        )

        estado.pack(pady=30)

        estado.insert("0.0",
"""
Mercurio Assistant

✔ Proyecto iniciado

Versión: 1.0.0-alpha

Estado:

✔ Google Sheets funcionando

✔ Arquitectura creada

✔ Interfaz iniciada

Próximo módulo:

Registro Diario de Actividades
""")

        estado.configure(state="disabled")