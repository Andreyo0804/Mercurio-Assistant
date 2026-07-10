from dataclasses import dataclass, field
from datetime import date


@dataclass
class RegistroDia:

    fecha: date

    actividades: list = field(default_factory=list)

    def agregar(self, cliente, actividad, duracion):

        self.actividades.append({

            "cliente": cliente,

            "actividad": actividad,

            "duracion": duracion

        })

    def limpiar(self):

        self.actividades.clear()