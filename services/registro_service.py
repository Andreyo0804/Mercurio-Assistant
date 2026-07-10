from services.horario_service import HorarioService


class RegistroService:

    def preparar(self, registros, clientes):

        resultado = []

        for cliente in clientes:

            nombre = cliente["nombre"]

            registros_cliente = [

                r for r in registros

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