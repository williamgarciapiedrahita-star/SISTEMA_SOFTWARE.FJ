
from excepciones import (
    ReservaInvalidaError,
    OperacionNoPermitidaError
)


class Reserva:

    def __init__(self, codigo, cliente, servicio, duracion):

        if not codigo:
            raise ReservaInvalidaError(
                "El código de reserva es obligatorio"
            )

        if cliente is None:
            raise ReservaInvalidaError(
                "Debe seleccionar un cliente"
            )

        if servicio is None:
            raise ReservaInvalidaError(
                "Debe seleccionar un servicio"
            )

        if duracion <= 0:
            raise ReservaInvalidaError(
                "La duración debe ser mayor que cero"
            )

        self.codigo = codigo
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):

        if self.estado != "Pendiente":
            raise OperacionNoPermitidaError(
                "Solamente se pueden confirmar reservas pendientes"
            )

        self.estado = "Confirmada"

    def cancelar(self):

        if self.estado != "Pendiente":
            raise OperacionNoPermitidaError(
                "Solamente se pueden cancelar reservas pendientes"
            )

        self.estado = "Cancelada"

    def procesar(self):

        try:

            costo = self.servicio.calcular_costo(
                self.duracion
            )

            return costo

        except Exception as error:

            raise ReservaInvalidaError(
                "No fue posible procesar la reserva"
            ) from error

    def mostrar_reserva(self):

        return (
            f"Reserva: {self.codigo}\n"
            f"Cliente: {self.cliente.nombre}\n"
            f"Servicio: {self.servicio.nombre}\n"
            f"Duración: {self.duracion} horas\n"
            f"Estado: {self.estado}\n"
            f"Costo: ${self.procesar():,.2f}"
        )


