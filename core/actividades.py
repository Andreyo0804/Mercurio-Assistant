import json
from pathlib import Path

from models.actividad import Actividad


class ActividadesService:
    """
    Servicio encargado de cargar todas las actividades desde el archivo JSON.
    """

    def __init__(self):

        raiz = Path(__file__).resolve().parent.parent

        self.archivo = raiz / "config" / "actividades.json"

        self._actividad_fija = ""

        self._clientes = []

        self._categorias = []

        self._actividades = []

        self.cargar()

    # ------------------------------------------------------

    def cargar(self):

        if not self.archivo.exists():

            raise FileNotFoundError(

                f"No existe el archivo\n{self.archivo}"

            )

        with open(self.archivo, encoding="utf-8") as f:

            datos = json.load(f)

        self._actividad_fija = datos["actividad_fija"]

        self._clientes = datos["clientes"]

        self._categorias = datos["categorias"]

        self._actividades = [

            Actividad.from_dict(a)

            for a in datos["actividades"]

            if a.get("activo", True)

        ]

        # Respeta el orden del JSON

        self._actividades.sort(

            key=lambda x: x.id

        )

    # ------------------------------------------------------

    @property
    def actividad_fija(self):

        return self._actividad_fija

    @property
    def clientes(self):

        return self._clientes

    @property
    def categorias(self):

        return self._categorias

    @property
    def actividades(self):

        return self._actividades

    # ------------------------------------------------------

    def obtener_cliente(self, nombre):

        """
        Puede recibir:

            ENEL

            JEP

            JURISDICCIÓN ESPECIAL PARA LA PAZ (JEP CONTI)

        """

        cliente_id = nombre

        for cliente in self._clientes:

            if (
                cliente["nombre"] == nombre
                or cliente["id"] == nombre
            ):

                cliente_id = cliente["id"]

                break

        return [

            actividad

            for actividad in self._actividades

            if actividad.cliente == cliente_id

        ]

    # ------------------------------------------------------

    def obtener_categoria(self, categoria):

        return [

            actividad

            for actividad in self._actividades

            if actividad.categoria == categoria

        ]

    # ------------------------------------------------------

    def obtener_por_id(self, id_actividad):

        for actividad in self._actividades:

            if actividad.id == id_actividad:

                return actividad

        return None

    # ------------------------------------------------------

    def buscar(self, texto):

        texto = texto.lower()

        return [

            actividad

            for actividad in self._actividades

            if texto in actividad.nombre.lower()

            or texto in actividad.descripcion.lower()

        ]

    # ------------------------------------------------------

    def resumen(self):

        print()

        print("=" * 70)

        print("ACTIVIDADES")

        print("=" * 70)

        print()

        for cliente in self._clientes:

            print(cliente["nombre"])

            actividades = self.obtener_cliente(

                cliente["id"]

            )

            for actividad in actividades:

                print(

                    f"   {actividad.id:02d} "

                    f"{actividad.nombre:<40}"

                    f"{actividad.duracion_base} min"

                )

            print()

    # ------------------------------------------------------

    def __len__(self):

        return len(self._actividades)