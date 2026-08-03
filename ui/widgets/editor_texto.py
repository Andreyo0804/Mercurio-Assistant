import customtkinter as ctk


class EditorTexto(ctk.CTkToplevel):

    def __init__(self, master, texto, callback):

        super().__init__(master)

        self.callback = callback

        self.title("Editar actividad")

        self.geometry("650x350")

        self.grab_set()

        self.resizable(False, False)

        ctk.CTkLabel(
            self,
            text="Descripción de la actividad",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(15, 10))

        self.txt = ctk.CTkTextbox(
            self,
            width=600,
            height=180
        )

        self.txt.pack(
            padx=20,
            pady=10,
            fill="both",
            expand=True
        )

        self.txt.insert("1.0", texto)

        ctk.CTkButton(
            self,
            text="Guardar",
            command=self.guardar
        ).pack(
            pady=15
        )

    # ----------------------------------------------------

    def guardar(self):

        self.callback(

            self.txt.get(
                "1.0",
                "end-1c"
            )

        )

        self.destroy()