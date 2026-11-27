


from abc import ABC, abstractmethod


class Entidad(ABC):

    def __init__(self, identificacion):

        if not identificacion:
            raise ValueError("La identificación es obligatoria")

        self._identificacion = identificacion

    @property
    def identificacion(self):
        return self._identificacion

    @abstractmethod
    def mostrar_informacion(self):
        pass





from entidades import Entidad


class Cliente(Entidad):

    def __init__(self, identificacion, nombre, correo, telefono):

        super().__init__(identificacion)

        if not nombre or not nombre.strip():
            raise ValueError("El nombre es obligatorio")

        if "@" not in correo or "." not in correo:
            raise ValueError("El correo no es válido")

        if not telefono.isdigit():
            raise ValueError("El teléfono debe contener números")

        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    @property
    def nombre(self):
        return self.__nombre

    @property
    def correo(self):
        return self.__correo

    @property
    def telefono(self):
        return self.__telefono

    def mostrar_informacion(self):

        return (
            f"Identificación: {self.identificacion} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo} | "
            f"Teléfono: {self.telefono}"
        )


    