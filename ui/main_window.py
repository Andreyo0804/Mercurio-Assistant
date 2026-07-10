import customtkinter as ctk

from ui.views.inicio import InicioView
from ui.views.registro import RegistroView


class MainWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Mercurio Assistant")

        self.geometry("1200x700")

        self.frame_actual = None

        self.mostrar_inicio()

    def limpiar(self):

        if self.frame_actual:

            self.frame_actual.destroy()

    def mostrar_inicio(self):

        self.limpiar()

        self.frame_actual = InicioView(self)

        self.frame_actual.pack(fill="both", expand=True)

    def mostrar_registro(self):

        self.limpiar()

        self.frame_actual = RegistroView(self)

        self.frame_actual.pack(fill="both", expand=True)