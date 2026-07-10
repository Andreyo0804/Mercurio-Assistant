from services.horario_service import HorarioService


class RegistroService:

    def __init__(self):

        self.registros = []

    # ======================================================

    def agregar(self, cliente, actividad, descripcion, duracion):

        self.registros.append({

            "cliente": cliente,

            "actividad": actividad,

            "descripcion": descripcion,

            "duracion": duracion

        })

    # ======================================================

    def eliminar(self, indice):

        if 0 <= indice < len(self.registros):

            self.registros.pop(indice)

    # ======================================================

    def limpiar(self):

        self.registros.clear()

    # ======================================================

    def obtener(self):

        return self.registros

    # ======================================================

    def preparar(self, clientes):

        resultado = []

        for cliente in clientes:

            nombre = cliente["nombre"]

            registros_cliente = [

                r for r in self.registros

                if r["cliente"] == nombre

            ]

            if not registros_cliente:

                continue

            registros_cliente = HorarioService.calcular(

                registros_cliente,

                cliente["hora_inicio"]

            )

            resultado.extend(registros_cliente)

        return resultado