from dataclasses import dataclass


@dataclass
class Registro:

    cliente: str

    actividad: str

    descripcion: str

    duracion: int

    hora_inicio: str = ""

    hora_fin: str = ""