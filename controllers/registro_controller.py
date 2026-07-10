from datetime import datetime

from core.actividades import ActividadesService
from core.horarios import HorarioService


class RegistroController:

    def __init__(self):

        self.actividades_service = ActividadesService()

        self.actividades = self.actividades_service.actividades

        self.actividad_fija = self.actividades_service.actividad_fija

        self.enel_inicio = "08:00"
        self.jep_inicio = "14:00"

        self.consultor = "GIOVANNI ANDRES POSADA MORALES"

    # ======================================================
    # CONFIGURACIÓN
    # ======================================================

    def establecer_consultor(self, nombre):

        self.consultor = nombre

    def establecer_horario_enel(self, hora):

        self.enel_inicio = hora

    def establecer_horario_jep(self, hora):

        self.jep_inicio = hora

    # ======================================================
    # ACTIVIDADES
    # ======================================================

    def obtener_actividades(self):

        return self.actividades

    def actividades_enel(self):

        return [
            a
            for a in self.actividades
            if a.cliente == "ENEL"
        ]

    def actividades_jep(self):

        return [
            a
            for a in self.actividades
            if "JEP" in a.cliente
        ]

    def buscar(self, texto):

        return self.actividades_service.buscar(texto)

    # ======================================================
    # PREPARAR ACTIVIDAD
    # ======================================================

    def preparar(
        self,
        actividad,
        duracion=None,
        cantidad=1
    ):

        if actividad.es_imac:

            actividad.calcular_duracion(cantidad)

        elif duracion is not None:

            actividad.cambiar_duracion(duracion)

        else:

            actividad.restaurar_duracion()

        return actividad

    # ======================================================
    # GENERAR HORARIOS
    # ======================================================

    def calcular_horarios(self, lista):

        enel = [
            x
            for x in lista
            if x.cliente == "ENEL"
        ]

        jep = [
            x
            for x in lista
            if "JEP" in x.cliente
        ]

        horarios = []

        if enel:

            horarios.extend(

                HorarioService.calcular(
                    self.enel_inicio,
                    enel
                )

            )

        if jep:

            horarios.extend(

                HorarioService.calcular(
                    self.jep_inicio,
                    jep
                )

            )

        return horarios

    # ======================================================
    # CONSTRUIR FILA
    # ======================================================

    def construir_fila(
        self,
        actividad,
        fecha,
        inicio,
        fin
    ):

        return [

            self.consultor,

            actividad.cliente,

            self.actividad_fija,

            actividad.descripcion,

            fecha,

            inicio,

            fin

        ]
    # ======================================================
    # GENERAR REGISTRO DE UN DÍA
    # ======================================================

    def generar_registro(self, fecha, actividades):

        horarios = self.calcular_horarios(actividades)

        filas = []

        for h in horarios:

            filas.append(

                self.construir_fila(

                    h["actividad"],

                    fecha,

                    h["inicio"],

                    h["fin"]

                )

            )

        return filas

    # ======================================================
    # VARIOS DÍAS
    # ======================================================

    def generar_varios_dias(

        self,

        fechas,

        actividades

    ):

        todas = []

        for fecha in fechas:

            filas = self.generar_registro(

                fecha,

                actividades

            )

            todas.extend(filas)

        return todas

    # ======================================================
    # FECHAS
    # ======================================================

    @staticmethod
    def hoy():

        return datetime.now().strftime("%d/%m/%Y")

    @staticmethod
    def convertir_fecha(fecha):

        if isinstance(fecha, datetime):

            return fecha.strftime("%d/%m/%Y")

        return fecha

    # ======================================================
    # TOTALES
    # ======================================================

    def minutos_totales(self, actividades):

        return sum(

            a.duracion_real

            for a in actividades

        )

    def horas_totales(self, actividades):

        minutos = self.minutos_totales(

            actividades

        )

        horas = minutos // 60

        minutos = minutos % 60

        return f"{horas:02d}:{minutos:02d}"

    # ======================================================
    # RESUMEN
    # ======================================================

    def resumen(self, actividades):

        print()

        print("=" * 60)

        print("RESUMEN")

        print("=" * 60)

        print()

        for a in actividades:

            print(

                f"{a.cliente:40}"

                f"{a.nombre:35}"

                f"{a.duracion_real:3} min"

            )

        print()

        print(

            "TOTAL:",

            self.horas_totales(

                actividades

            )

        )

        print()

    # ======================================================
    # PREPARAR IMAC
    # ======================================================

    def preparar_imac(

        self,

        actividad,

        usuarios

    ):

        actividad.calcular_duracion(

            usuarios

        )

        return actividad

    # ======================================================
    # PREPARAR NORMAL
    # ======================================================

    def preparar_normal(

        self,

        actividad,

        minutos

    ):

        actividad.cambiar_duracion(

            minutos

        )

        return actividad
    
    # ======================================================
    # VALIDACIONES
    # ======================================================

    def validar_actividad(self, actividad):

        if actividad is None:
            return False

        if not actividad.activo:
            return False

        return True

    def validar_lista(self, actividades):

        if len(actividades) == 0:
            raise Exception(
                "No hay actividades seleccionadas."
            )

        for actividad in actividades:

            if not self.validar_actividad(actividad):
                raise Exception(
                    f"La actividad '{actividad.nombre}' no es válida."
                )

        return True

    # ======================================================
    # ORDENAR
    # ======================================================

    def ordenar(self, actividades):

        return sorted(

            actividades,

            key=lambda x: (

                x.cliente,

                x.id

            )

        )

    # ======================================================
    # AGRUPAR
    # ======================================================

    def separar_clientes(self, actividades):

        enel = []

        jep = []

        for actividad in actividades:

            if actividad.cliente == "ENEL":

                enel.append(actividad)

            else:

                jep.append(actividad)

        return enel, jep

    # ======================================================
    # GENERAR PREVIA
    # ======================================================

    def vista_previa(self, actividades):

        horarios = self.calcular_horarios(

            actividades

        )

        previa = []

        for item in horarios:

            previa.append(

                {

                    "cliente": item["actividad"].cliente,

                    "actividad": item["actividad"].nombre,

                    "descripcion": item["actividad"].descripcion,

                    "inicio": item["inicio"],

                    "fin": item["fin"],

                    "duracion": item["actividad"].duracion_real

                }

            )

        return previa

    # ======================================================
    # PREPARAR GOOGLE SHEETS
    # ======================================================

    def preparar_google(

        self,

        fecha,

        actividades

    ):

        fecha = self.convertir_fecha(

            fecha

        )

        horarios = self.calcular_horarios(

            actividades

        )

        filas = []

        for item in horarios:

            actividad = item["actividad"]

            fila = [

                self.consultor,

                actividad.cliente,

                self.actividad_fija,

                actividad.descripcion,

                fecha,

                item["inicio"],

                item["fin"]

            ]

            filas.append(fila)

        return filas

    # ======================================================
    # PREPARAR VARIOS DÍAS
    # ======================================================

    def preparar_google_varios_dias(

        self,

        fechas,

        actividades

    ):

        todas = []

        for fecha in fechas:

            filas = self.preparar_google(

                fecha,

                actividades

            )

            todas.extend(filas)

        return todas

    # ======================================================
    # LIMPIAR
    # ======================================================

    def limpiar(self):

        for actividad in self.actividades:

            actividad.restaurar_duracion()
    # ======================================================
    # CONSULTAS
    # ======================================================

    def obtener_por_id(self, id_actividad):

        return self.actividades_service.obtener_por_id(
            id_actividad
        )

    def obtener_cliente(self, cliente):

        return self.actividades_service.obtener_cliente(
            cliente
        )

    # ======================================================
    # ESTADÍSTICAS
    # ======================================================

    def total_enel(self, actividades):

        return sum(
            a.duracion_real
            for a in actividades
            if a.cliente == "ENEL"
        )

    def total_jep(self, actividades):

        return sum(
            a.duracion_real
            for a in actividades
            if "JEP" in a.cliente
        )

    def porcentaje_enel(self, actividades):

        total = self.minutos_totales(actividades)

        if total == 0:
            return 0

        return round(
            self.total_enel(actividades) * 100 / total,
            1
        )

    def porcentaje_jep(self, actividades):

        total = self.minutos_totales(actividades)

        if total == 0:
            return 0

        return round(
            self.total_jep(actividades) * 100 / total,
            1
        )

    # ======================================================
    # EXPORTAR
    # ======================================================

    def exportar(self, fecha, actividades):

        filas = self.preparar_google(
            fecha,
            actividades
        )

        return {
            "fecha": fecha,
            "consultor": self.consultor,
            "actividad": self.actividad_fija,
            "filas": filas
        }

    # ======================================================
    # DEPURACIÓN
    # ======================================================

    def imprimir(self, actividades):

        print()

        print("=" * 80)

        print("ACTIVIDADES")

        print("=" * 80)

        for actividad in actividades:

            print(
                f"{actividad.cliente:45}"
                f"{actividad.nombre:35}"
                f"{actividad.duracion_real:4} min"
            )

        print()

        print("-" * 80)

        print(
            "TOTAL:",
            self.horas_totales(
                actividades
            )
        )

        print(
            "ENEL:",
            self.total_enel(
                actividades
            ),
            "min"
        )

        print(
            "JEP:",
            self.total_jep(
                actividades
            ),
            "min"
        )

        print("-" * 80)

        print()

    # ======================================================
    # RESET
    # ======================================================

    def reiniciar(self):

        self.limpiar()

        self.enel_inicio = "08:00"

        self.jep_inicio = "14:00"

    # ======================================================
    # INFORMACIÓN
    # ======================================================

    @property
    def clientes(self):

        return self.actividades_service.clientes

    @property
    def categorias(self):

        return self.actividades_service.categorias

    @property
    def cantidad_actividades(self):

        return len(self.actividades)

    def __len__(self):

        return len(self.actividades)

    def __str__(self):

        return (
            f"RegistroController("
            f"{len(self.actividades)} actividades)"
        )