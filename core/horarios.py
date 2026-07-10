from datetime import datetime, timedelta


class HorarioService:

    FORMATO = "%H:%M"

    @staticmethod
    def convertir(hora: str) -> datetime:
        """
        Convierte '08:30' -> datetime
        """
        return datetime.strptime(hora, HorarioService.FORMATO)

    @staticmethod
    def texto(hora: datetime) -> str:
        """
        Convierte datetime -> '08:30'
        """
        return hora.strftime(HorarioService.FORMATO)

    @staticmethod
    def sumar(hora: datetime, minutos: int) -> datetime:
        """
        Suma minutos a una hora.
        """
        return hora + timedelta(minutes=minutos)

    @staticmethod
    def calcular(hora_inicio: str, actividades: list):
        """
        Calcula automáticamente los horarios.

        actividades debe contener objetos Actividad con el atributo:
            duracion_real
        """

        resultado = []

        hora_actual = HorarioService.convertir(hora_inicio)

        for actividad in actividades:

            inicio = hora_actual

            fin = HorarioService.sumar(
                inicio,
                actividad.duracion_real
            )

            resultado.append(
                {
                    "actividad": actividad,
                    "inicio": HorarioService.texto(inicio),
                    "fin": HorarioService.texto(fin)
                }
            )

            hora_actual = fin

        return resultado

    @staticmethod
    def minutos(inicio: str, fin: str):

        h1 = HorarioService.convertir(inicio)

        h2 = HorarioService.convertir(fin)

        return int(
            (h2 - h1).total_seconds() / 60
        )

    @staticmethod
    def validar(hora_inicio: str, hora_fin: str):

        return (
            HorarioService.convertir(hora_inicio)
            <
            HorarioService.convertir(hora_fin)
        )

    @staticmethod
    def hora_final(hora_inicio: str, minutos: int):

        h = HorarioService.convertir(hora_inicio)

        h = HorarioService.sumar(h, minutos)

        return HorarioService.texto(h)

    @staticmethod
    def total(actividades):

        return sum(
            a.duracion_real
            for a in actividades
        )