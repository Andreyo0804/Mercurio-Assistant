from datetime import datetime, timedelta


class HorarioService:

    @staticmethod
    def calcular(registros, hora_inicio):

        hora = datetime.strptime(hora_inicio, "%H:%M")

        resultado = []

        for registro in registros:

            inicio = hora

            fin = inicio + timedelta(minutes=registro["duracion"])

            copia = registro.copy()

            copia["inicio"] = inicio.strftime("%H:%M")

            copia["fin"] = fin.strftime("%H:%M")

            resultado.append(copia)

            hora = fin

        return resultado