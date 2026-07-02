import json
import customtkinter as ctk

from ui.views.inicio import VistaInicio


class VentanaPrincipal(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.cargar_configuracion()

        self.title(f"Mercurio Assistant {self.version}")
        self.geometry("1200x700")
        self.minsize(1100, 650)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.crear_menu()
        self.crear_panel()

        self.mostrar_inicio()

    # =====================================================
    # CONFIGURACIÓN
    # =====================================================

    def cargar_configuracion(self):

        with open("config.json", "r", encoding="utf8") as archivo:
            config = json.load(archivo)

        self.version = config["version"]
        self.consultor = config["consultor"]

    # =====================================================
    # MENÚ
    # =====================================================

    def crear_menu(self):

        self.menu = ctk.CTkFrame(self, width=220)

        self.menu.grid(row=0, column=0, sticky="ns")

        titulo = ctk.CTkLabel(
            self.menu,
            text="Mercurio Assistant",
            font=("Segoe UI", 24, "bold")
        )

        titulo.pack(pady=(30, 5))

        version = ctk.CTkLabel(
            self.menu,
            text=self.version
        )

        version.pack(pady=(0, 25))

        botones = [

            ("📋 Registro Actividades", self.mostrar_registro),

            ("📄 Cobros", self.no_disponible),

            ("🗄 SQL", self.no_disponible),

            ("📊 Reportes", self.no_disponible),

            ("⚙ Configuración", self.no_disponible)

        ]

        for texto, comando in botones:

            boton = ctk.CTkButton(

                self.menu,

                text=texto,

                width=190,

                command=comando

            )

            boton.pack(pady=10)

    # =====================================================
    # PANEL PRINCIPAL
    # =====================================================

    def crear_panel(self):

        self.panel = ctk.CTkFrame(self)

        self.panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=20
        )

    # =====================================================
    # UTILIDADES
    # =====================================================

    def limpiar_panel(self):

        for widget in self.panel.winfo_children():

            widget.destroy()

    # =====================================================
    # VISTAS
    # =====================================================

    def mostrar_inicio(self):

        self.limpiar_panel()

        VistaInicio(
            self.panel,
            self.consultor
        )

    def mostrar_registro(self):

        self.limpiar_panel()

        titulo = ctk.CTkLabel(

            self.panel,

            text="📋 Registro Diario de Actividades",

            font=("Segoe UI", 28, "bold")

        )

        titulo.pack(pady=40)

        texto = ctk.CTkLabel(

            self.panel,

            text="""

Este será el primer módulo funcional.

Aquí aparecerán automáticamente las actividades
leídas desde actividades.json.

""",

            font=("Segoe UI",18)

        )

        texto.pack()

    def no_disponible(self):

        self.limpiar_panel()

        titulo = ctk.CTkLabel(

            self.panel,

            text="🚧 Módulo en desarrollo",

            font=("Segoe UI",28,"bold")

        )

        titulo.pack(expand=True)