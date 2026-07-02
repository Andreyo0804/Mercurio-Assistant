import customtkinter as ctk

from ui.principal import VentanaPrincipal

# Apariencia
ctk.set_appearance_mode("dark")      # dark | light | system
ctk.set_default_color_theme("blue")

if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()