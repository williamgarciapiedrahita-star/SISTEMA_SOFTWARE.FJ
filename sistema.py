
import logging
import os

from excepciones import (
    ClienteInvalidoError,
    ServicioNoDisponibleError,
    ReservaNoEncontradaError
)

from reservas import Reserva


# Crear la carpeta de registros si no existe
os.makedirs("logs", exist_ok=True)


# Configuración del archivo de errores y eventos
logging.basicConfig(
    filename="logs/software_fj.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


class Sistema:

    def __init__(self):

        self.clientes = []
        self.servicios = []
        self.reservas = []

    # REGISTRAR CLIENTE
    def registrar_cliente(self, cliente):

        if cliente is None:
            raise ClienteInvalidoError("Cliente inválido")

        for existente in self.clientes:

            if existente.identificacion == cliente.identificacion:
                raise ClienteInvalidoError(
                    "El cliente ya está registrado"
                )

        self.clientes.append(cliente)

        logging.info(
            "Cliente registrado: %s",
            cliente.identificacion
        )

    # REGISTRAR SERVICIO
    def registrar_servicio(self, servicio):

        if servicio is None:
            raise ServicioNoDisponibleError(
                "El servicio no es válido"
            )

        for existente in self.servicios:

            if existente.codigo == servicio.codigo:
                raise ServicioNoDisponibleError(
                    "El código del servicio ya existe"
                )

        self.servicios.append(servicio)

        logging.info(
            "Servicio registrado: %s",
            servicio.codigo
        )

    # BUSCAR CLIENTE
    def buscar_cliente(self, identificacion):

        for cliente in self.clientes:

            if cliente.identificacion == identificacion:
                return cliente

        return None

    # BUSCAR SERVICIO
    def buscar_servicio(self, codigo):

        for servicio in self.servicios:

            if servicio.codigo == codigo:
                return servicio

        return None

    # BUSCAR RESERVA
    def buscar_reserva(self, codigo):

        for reserva in self.reservas:

            if reserva.codigo == codigo:
                return reserva

        return None

    # CREAR RESERVA
    def crear_reserva(
        self,
        codigo,
        id_cliente,
        codigo_servicio,
        duracion
    ):

        if self.buscar_reserva(codigo) is not None:
            raise ValueError("El código de reserva ya existe")

        cliente = self.buscar_cliente(id_cliente)

        servicio = self.buscar_servicio(codigo_servicio)

        if cliente is None:
            raise ClienteInvalidoError(
                "El cliente no existe"
            )

        if servicio is None:
            raise ServicioNoDisponibleError(
                "El servicio no existe"
            )

        reserva = Reserva(
            codigo,
            cliente,
            servicio,
            duracion
        )

        self.reservas.append(reserva)

        logging.info(
            "Reserva creada: %s",
            reserva.codigo
        )

        return reserva

    # CONFIRMAR RESERVA
    def confirmar_reserva(self, codigo):

        reserva = self.buscar_reserva(codigo)

        if reserva is None:
            raise ReservaNoEncontradaError(
                "No se encontró la reserva"
            )

        reserva.confirmar()

        logging.info(
            "Reserva confirmada: %s",
            codigo
        )

    # CANCELAR RESERVA
    def cancelar_reserva(self, codigo):

        reserva = self.buscar_reserva(codigo)

        if reserva is None:
            raise ReservaNoEncontradaError(
                "No se encontró la reserva"
            )

        reserva.cancelar()

        logging.info(
            "Reserva cancelada: %s",
            codigo
        )

    # MOSTRAR CLIENTES
    def mostrar_clientes(self):

        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    # MOSTRAR SERVICIOS
    def mostrar_servicios(self):

        for servicio in self.servicios:
            print(servicio.describir_servicio())

    # MOSTRAR RESERVAS
    def mostrar_reservas(self):

        for reserva in self.reservas:
            print(reserva.mostrar_reserva())
            print("-------------------------")

