import customtkinter as ctk


class ActividadCard(ctk.CTkFrame):

    def __init__(
        self,
        master,
        actividad,
        on_duplicate=None,
        on_delete=None,
        on_change=None,
        es_copia=False
    ):

        super().__init__(master)

        self.actividad = actividad
        self.on_duplicate = on_duplicate
        self.on_delete = on_delete
        self.on_change = on_change
        self.es_copia = es_copia

        self.seleccionada = ctk.BooleanVar(value=False)

        self.crear()

    # ===================================================

    def crear(self):

        self.checkbox = ctk.CTkCheckBox(
            self,
            text=self.actividad.nombre,
            variable=self.seleccionada,
            command=self.notificar_cambio,
            font=("Segoe UI", 15, "bold")
        )

        self.checkbox.pack(
            anchor="w",
            padx=10,
            pady=(8, 2)
        )

        self.lbl_desc = ctk.CTkLabel(
            self,
            text=self.actividad.descripcion,
            justify="left",
            wraplength=650
        )

        self.lbl_desc.pack(
            anchor="w",
            padx=28
        )

        fila = ctk.CTkFrame(self)

        fila.pack(
            fill="x",
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            fila,
            text="Duración"
        ).pack(side="left")

        self.entry_duracion = ctk.CTkEntry(
            fila,
            width=60
        )

        self.entry_duracion.insert(
            0,
            str(self.actividad.duracion_base)
        )

        self.entry_duracion.pack(
            side="left",
            padx=5
        )

        self.entry_duracion.bind(
            "<KeyRelease>",
            lambda e: self.notificar_cambio()
        )

        if self.actividad.es_imac:

            ctk.CTkLabel(
                fila,
                text="Usuarios"
            ).pack(
                side="left",
                padx=(20, 5)
            )

            self.entry_usuarios = ctk.CTkEntry(
                fila,
                width=60
            )

            self.entry_usuarios.insert(
                0,
                "1"
            )

            self.entry_usuarios.pack(side="left")

            self.entry_usuarios.bind(
                "<KeyRelease>",
                lambda e: self.notificar_cambio()
            )

        botones = ctk.CTkFrame(self)

        botones.pack(
            fill="x",
            padx=15,
            pady=(0, 10)
        )

        ctk.CTkButton(
            botones,
            text="📄 Duplicar",
            width=120,
            command=lambda: self.on_duplicate(self)
        ).pack(side="left")

        if self.es_copia:

            ctk.CTkButton(
                botones,
                text="🗑 Eliminar",
                width=120,
                fg_color="#C0392B",
                hover_color="#922B21",
                command=lambda: self.on_delete(self)
            ).pack(
                side="left",
                padx=10
            )

    # ===================================================

    def notificar_cambio(self):

        if self.on_change:
            self.on_change()

    # ===================================================

    def esta_seleccionada(self):

        return self.seleccionada.get()

    # ===================================================

    def obtener_duracion(self):

        try:
            minutos = int(self.entry_duracion.get())
        except:
            minutos = self.actividad.duracion_base

        if self.actividad.es_imac:

            try:
                usuarios = int(self.entry_usuarios.get())
            except:
                usuarios = 1

            minutos *= usuarios

        return minutos