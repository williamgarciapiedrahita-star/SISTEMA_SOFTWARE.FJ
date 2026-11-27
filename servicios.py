
from abc import ABC, abstractmethod


class Servicio(ABC):

    def __init__(self, codigo, nombre, precio_base):

        if not codigo:
            raise ValueError("El código es obligatorio")

        if not nombre.strip():
            raise ValueError("El nombre es obligatorio")

        if precio_base <= 0:
            raise ValueError("El precio debe ser mayor que cero")

        self.codigo = codigo
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, duracion):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass

    @abstractmethod
    def validar_parametros(self):
        pass

    def calcular_total(self, duracion, impuesto=0, descuento=0):

        if impuesto < 0 or descuento < 0:
            raise ValueError("Impuesto o descuento inválido")

        if descuento > 100:
            raise ValueError("El descuento no puede superar el 100%")

        subtotal = self.calcular_costo(duracion)

        total = subtotal + (subtotal * impuesto / 100)

        total = total - (subtotal * descuento / 100)

        if total < 0:
            raise ValueError("El total no puede ser negativo")

        return total




    
from servicios import Servicio


class Sala(Servicio):

    def __init__(self, codigo, nombre, precio_base, capacidad):

        super().__init__(codigo, nombre, precio_base)

        self.capacidad = capacidad

        self.validar_parametros()

    def validar_parametros(self):

        if self.capacidad <= 0:
            raise ValueError("La capacidad debe ser mayor que cero")

    def calcular_costo(self, duracion):

        if duracion <= 0:
            raise ValueError("Duración inválida")

        return self.precio_base * duracion

    def describir_servicio(self):

        return (
            f"Sala: {self.nombre} | "
            f"Capacidad: {self.capacidad} personas"
        )






from servicios import Servicio


class Equipo(Servicio):

    def __init__(self, codigo, nombre, precio_base, cantidad):

        super().__init__(codigo, nombre, precio_base)

        self.cantidad = cantidad

        self.validar_parametros()

    def validar_parametros(self):

        if self.cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero")

    def calcular_costo(self, duracion):

        if duracion <= 0:
            raise ValueError("Duración inválida")

        return self.precio_base * duracion * self.cantidad

    def describir_servicio(self):

        return (
            f"Equipo: {self.nombre} | "
            f"Cantidad: {self.cantidad}"
        )






from servicios import Servicio


class Asesoria(Servicio):

    def __init__(self, codigo, nombre, precio_base, especialidad):

        super().__init__(codigo, nombre, precio_base)

        self.especialidad = especialidad

        self.validar_parametros()

    def validar_parametros(self):

        if not self.especialidad or not self.especialidad.strip():
            raise ValueError("La especialidad es obligatoria")

    def calcular_costo(self, duracion):

        if duracion <= 0:
            raise ValueError("Duración inválida")

        return self.precio_base * duracion

    def describir_servicio(self):

        return (
            f"Asesoría: {self.nombre} | "
            f"Especialidad: {self.especialidad}"
        )








