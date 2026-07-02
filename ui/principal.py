import customtkinter as ctk
import json
import os


class VentanaPrincipal(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.cargar_configuracion()

        self.title(f"Mercurio Assistant {self.version}")
        self.geometry("1200x700")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.crear_menu()
        self.crear_inicio()

    def cargar_configuracion(self):

        with open("config.json", "r", encoding="utf8") as f:
            config = json.load(f)

        self.version = config["version"]
        self.consultor = config["consultor"]

    def crear_menu(self):

        self.menu = ctk.CTkFrame(self, width=250)

        self.menu.grid(row=0, column=0, sticky="ns")

        titulo = ctk.CTkLabel(
            self.menu,
            text="Mercurio Assistant",
            font=("Segoe UI", 24, "bold")
        )

        titulo.pack(pady=(30, 5))

        subtitulo = ctk.CTkLabel(
            self.menu,
            text=self.version
        )

        subtitulo.pack(pady=(0, 25))

        botones = [

            "📋 Registro Actividades",

            "📄 Cobros",

            "🗄 SQL",

            "📊 Reportes",

            "⚙ Configuración"

        ]

        for texto in botones:

            boton = ctk.CTkButton(
                self.menu,
                text=texto,
                width=200
            )

            boton.pack(pady=10)

    def crear_inicio(self):

        self.panel = ctk.CTkFrame(self)

        self.panel.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        bienvenida = ctk.CTkLabel(

            self.panel,

            text=f"Bienvenido\n\n{self.consultor}",

            font=("Segoe UI", 28, "bold")

        )

        bienvenida.pack(pady=60)

        texto = ctk.CTkLabel(

            self.panel,

            text="""
Mercurio Assistant

Centro de automatización de procesos

ENEL
JEP
Google Sheets
SQL
Cobros
Informativas
""",

            justify="center",

            font=("Segoe UI",18)

        )

        texto.pack()