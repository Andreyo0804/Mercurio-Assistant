from dataclasses import dataclass


@dataclass
class Actividad:
    """
    Modelo que representa una actividad del sistema.
    """

    id: int
    cliente: str
    categoria: str
    nombre: str
    descripcion: str
    duracion: int
    tipo: str = "normal"
    orden: int = 0
    activo: bool = True

    def __post_init__(self):
        """
        Al crear la actividad se inicializan valores de trabajo.
        """

        # Duración definida en el JSON
        self.duracion_base = self.duracion

        # Duración que realmente se registrará
        self.duracion_real = self.duracion

        # Cantidad de usuarios (solo IMAC)
        self.cantidad = 1

    @property
    def es_imac(self) -> bool:
        """
        Retorna True si la actividad depende de cantidad de usuarios.
        """
        return self.tipo == "por_usuario"

    def calcular_duracion(self, cantidad: int = 1):
        """
        Calcula la duración real.

        Para actividades normales solo conserva la duración.

        Para IMAC multiplica por la cantidad de usuarios.
        """

        self.cantidad = cantidad

        if self.es_imac:
            self.duracion_real = self.duracion_base * cantidad
        else:
            self.duracion_real = self.duracion_base

        return self.duracion_real

    def cambiar_duracion(self, minutos: int):
        """
        Permite modificar manualmente la duración de una actividad.
        """

        self.duracion_real = minutos

    def restaurar_duracion(self):
        """
        Restaura la duración original.
        """

        self.duracion_real = self.duracion_base
        self.cantidad = 1

    def to_dict(self):

        return {
            "id": self.id,
            "cliente": self.cliente,
            "categoria": self.categoria,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "duracion": self.duracion_base,
            "duracion_real": self.duracion_real,
            "cantidad": self.cantidad,
            "tipo": self.tipo,
            "orden": self.orden,
            "activo": self.activo
        }

    @classmethod
    def from_dict(cls, datos):

        return cls(
            id=datos["id"],
            cliente=datos["cliente"],
            categoria=datos["categoria"],
            nombre=datos["nombre"],
            descripcion=datos["descripcion"],
            duracion=datos["duracion"],
            tipo=datos.get("tipo", "normal"),
            orden=datos.get("orden", 0),
            activo=datos.get("activo", True)
        )

    def __str__(self):

        return (
            f"[{self.cliente}] "
            f"{self.nombre} "
            f"({self.duracion_real} min)"
        )

    def __repr__(self):

        return self.__str__()