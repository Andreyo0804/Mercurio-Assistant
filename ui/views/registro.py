import customtkinter as ctk

from services.horario_service import HorarioService

from ui.widgets.editor_texto import EditorTexto

from datetime import datetime, timedelta

from tkinter import messagebox

from tkcalendar import DateEntry

from controllers.registro_controller import RegistroController
from services.google_service import GoogleService

from ui.widgets.actividad_card import ActividadCard
from ui.widgets.resumen_panel import ResumenPanel


class RegistroView(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.master = master

        self.controller = RegistroController()

        self.cards = []

        self.registros_dia = []

        self.consultor = "GIOVANNI ANDRÉS POSADA MORALES"

        self.actividad_fija = "OPERACIONES TÉCNICAS - BASE DE DATOS"

        self.google = GoogleService(
            "credenciales.json",
            "https://docs.google.com/spreadsheets/d/1C-JfntgYTdyHGzLvuafiQXkqVOX3sYKcUqUDtH5hU_c"
        )

        self.crear_interfaz()

        self.cargar_clientes()

    # ======================================================

    def crear_interfaz(self):

        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        barra = ctk.CTkFrame(self)

        barra.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=10,
            pady=10
        )

        ctk.CTkLabel(
            barra,
            text="Fecha"
        ).pack(side="left", padx=(10,5))

        self.fecha = DateEntry(
            barra,
            date_pattern="dd/MM/yyyy",
            width=12
        )

        self.fecha.pack(side="left", padx=(0,20))

        ctk.CTkLabel(
            barra,
            text="Cliente"
        ).pack(side="left", padx=10)

        self.combo_cliente = ctk.CTkComboBox(
            barra,
            width=320,
            command=self.cambiar_cliente
        )

        self.combo_cliente.pack(side="left")

        self.btn_agregar = ctk.CTkButton(
            barra,
            text="➕ Agregar al resumen",
            command=self.agregar_al_resumen
        )

        self.btn_agregar.pack(side="left", padx=20)

        ctk.CTkButton(
            barra,
            text="← Inicio",
            width=120,
            command=self.master.mostrar_inicio
        ).pack(side="right", padx=10)

        self.frame_cards = ctk.CTkScrollableFrame(self)

        self.frame_cards.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=(10,5),
            pady=10
        )

        self.panel_resumen = ResumenPanel(self)

        self.panel_resumen.btn_editar.configure(
        command=self.editar_seleccionada
    )

        self.panel_resumen.btn_eliminar.configure(
            command=self.eliminar_seleccionada
        )   

        self.panel_resumen.btn_registrar.configure(
            command=self.registrar_google
        )

        self.panel_resumen.grid(
            row=1,
            column=1,
            sticky="nsew",
            padx=(5,10),
            pady=10
        )
    # ======================================================
    # ======================================================

    def cargar_clientes(self):

        clientes = [
            c["nombre"]
            for c in self.controller.clientes
        ]

        self.combo_cliente.configure(values=clientes)

        if clientes:
            self.combo_cliente.set(clientes[0])
            self.cambiar_cliente(clientes[0])

    # ======================================================

    def limpiar_cards(self):

        for card in self.cards:
            card.destroy()

        self.cards.clear()

    # ======================================================

    def cambiar_cliente(self, cliente):

        self.limpiar_cards()

        actividades = self.controller.obtener_cliente(cliente)

        for actividad in actividades:

            card = ActividadCard(
                self.frame_cards,
                actividad,
                on_duplicate=self.duplicar_card,
                on_delete=self.eliminar_card,
                on_change=None,
                es_copia=False
            )

            card.pack(
                fill="x",
                padx=8,
                pady=6
            )

            self.cards.append(card)

    # ======================================================

    def duplicar_card(self, card):

        indice = self.cards.index(card)

        nueva = ActividadCard(
            self.frame_cards,
            card.actividad,
            on_duplicate=self.duplicar_card,
            on_delete=self.eliminar_card,
            on_change=None,
            es_copia=True
        )

        self.cards.insert(indice + 1, nueva)

        # Redibujar todas respetando el nuevo orden
        for c in self.cards:
            c.pack_forget()

        for c in self.cards:
            c.pack(
                fill="x",
                padx=8,
                pady=6
            )

    # ======================================================

    def eliminar_card(self, card):

        if card not in self.cards:
            return

        self.cards.remove(card)

        card.destroy()

        for c in self.cards:
            c.pack_forget()

        for c in self.cards:
            c.pack(
                fill="x",
                padx=8,
                pady=6
            )
    # ======================================================

    def agregar_al_resumen(self):

        cliente = self.combo_cliente.get()

        datos = next(
            c for c in self.controller.clientes
            if c["nombre"] == cliente
        )

        hora = datetime.strptime(
            datos["hora_inicio"],
            "%H:%M"
        )

        # Continuar desde la última actividad del mismo cliente
        registros_cliente = [
            r for r in self.registros_dia
            if r["cliente"] == cliente
        ]

        if registros_cliente:

            hora = datetime.strptime(
                registros_cliente[-1]["fin"],
                "%H:%M"
            )

        for card in self.cards:

            if not card.esta_seleccionada():
                continue

            minutos = card.obtener_duracion()

            inicio = hora

            fin = inicio + timedelta(
                minutes=minutos
            )

            registro = {

                "cliente": cliente,

                # Nombre corto para mostrar en pantalla
                "nombre": card.actividad.nombre,

                # Descripción larga para Google Sheets
                "actividad": card.actividad.descripcion,

                "inicio": inicio.strftime("%H:%M"),

                "fin": fin.strftime("%H:%M"),

                "duracion": minutos

            }

            self.registros_dia.append(registro)

            self.panel_resumen.agregar(registro)

            hora = fin

            # Desmarcar la actividad
            card.seleccionada.set(False)

    # ======================================================

    def eliminar_ultima(self):

        if not self.registros_dia:
            return

        # Eliminar la última actividad
        self.registros_dia.pop()

        # Actualizar el resumen
        self.panel_resumen.registros = self.registros_dia.copy()
        self.panel_resumen.refrescar()

    # ======================================================
    # ======================================================

    def editar_ultima(self):

        if not self.registros_dia:
            return

        registro = self.registros_dia[-1]

        def guardar(texto):

            registro["actividad"] = texto

            self.panel_resumen.refrescar()

        EditorTexto(
            self,
            registro["actividad"],
            guardar
        )

        # ======================================================

    def eliminar_seleccionada(self):

        indice = self.panel_resumen.indice_seleccionado()

        if indice is None:
            return

        if indice < 0 or indice >= len(self.registros_dia):
            return

        # Eliminar el registro seleccionado
        self.registros_dia.pop(indice)

        # Obtener el cliente (por ahora solo hay uno, pero queda preparado)
        cliente = self.combo_cliente.get()

        datos_cliente = next(
            c for c in self.controller.clientes
            if c["nombre"] == cliente
        )

        # Recalcular los horarios
        self.registros_dia = HorarioService.calcular(
            self.registros_dia,
            datos_cliente["hora_inicio"]
        )

        # Actualizar el resumen
        self.panel_resumen.registros = self.registros_dia.copy()
        self.panel_resumen.refrescar()

        # ======================================================

    def editar_seleccionada(self):

        indice = self.panel_resumen.indice_seleccionado()

        if indice is None:
            return

        if indice < 0:
            return

        if indice >= len(self.registros_dia):
            return

        registro = self.registros_dia[indice]

        def guardar(texto):

            registro["actividad"] = texto

            self.panel_resumen.refrescar()

        EditorTexto(
            self,
            registro["actividad"],
            guardar
        )

    # REGISTRAR EN GOOGLE SHEETS
    # ======================================================

    def registrar_google(self):

        if not self.registros_dia:

            messagebox.showwarning(
                "Mercurio Assistant",
                "No hay actividades para registrar."
            )
            return

        filas = []

        fecha = self.fecha.get_date().strftime("%d/%m/%Y")

        for r in self.registros_dia:

            filas.append([
                self.consultor,
                r["cliente"],
                self.actividad_fija,
                r["actividad"],      # descripción larga
                fecha,
                r["inicio"],
                r["fin"]
            ])

        try:

            cantidad = self.google.registrar(filas)

            messagebox.showinfo(
                "Registro exitoso",
                f"Se registraron {cantidad} actividades."
            )

            # Limpiar datos del día
            self.registros_dia.clear()

            # Limpiar panel de resumen
            self.panel_resumen.limpiar()

            # Desmarcar todas las actividades
            for card in self.cards:
                card.seleccionada.set(False)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )
    