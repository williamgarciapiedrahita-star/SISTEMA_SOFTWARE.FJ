
from sistema import Sistema

from entidades import Cliente

from servicios import Sala
from servicios import Equipo
from servicios import Asesoria

import logging


sistema = Sistema()


def mostrar_menu():

    print("\n====================================")
    print("          SOFTWARE FJ")
    print("   SISTEMA DE GESTION EMPRESARIAL")
    print("====================================")

    print("1. Registrar cliente")
    print("2. Mostrar clientes")
    print("3. Registrar sala")
    print("4. Registrar equipo")
    print("5. Registrar asesoria")
    print("6. Mostrar servicios")
    print("7. Crear reserva")
    print("8. Mostrar reservas")
    print("9. Confirmar reserva")
    print("10. Cancelar reserva")
    print("0. Salir")

    print("====================================")


def menu():

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opcion: ")

        try:

            if opcion == "1":

                print("\nREGISTRO DE CLIENTE")

                identificacion = input("Identificacion: ")
                nombre = input("Nombre: ")
                correo = input("Correo: ")
                telefono = input("Telefono: ")

                cliente = Cliente(
                    identificacion,
                    nombre,
                    correo,
                    telefono
                )

                sistema.registrar_cliente(cliente)

            elif opcion == "2":

                sistema.mostrar_clientes()

            elif opcion == "3":

                print("\nREGISTRO DE SALA")

                codigo = input("Codigo: ")
                nombre = input("Nombre: ")
                precio = float(input("Precio por hora: "))
                capacidad = int(input("Capacidad: "))

                sala = Sala(
                    codigo,
                    nombre,
                    precio,
                    capacidad
                )

                sistema.registrar_servicio(sala)

            elif opcion == "4":

                print("\nREGISTRO DE EQUIPO")

                codigo = input("Codigo: ")
                nombre = input("Nombre: ")
                precio = float(input("Precio por hora: "))
                cantidad = int(input("Cantidad: "))

                equipo = Equipo(
                    codigo,
                    nombre,
                    precio,
                    cantidad
                )

                sistema.registrar_servicio(equipo)

            elif opcion == "5":

                print("\nREGISTRO DE ASESORIA")

                codigo = input("Codigo: ")
                nombre = input("Nombre: ")
                precio = float(input("Precio por hora: "))
                especialidad = input("Especialidad: ")

                asesoria = Asesoria(
                    codigo,
                    nombre,
                    precio,
                    especialidad
                )

                sistema.registrar_servicio(asesoria)

            elif opcion == "6":

                sistema.mostrar_servicios()

            elif opcion == "7":

                print("\nCREAR RESERVA")

                codigo = input("Codigo de reserva: ")
                identificacion = input(
                    "Identificacion del cliente: "
                )
                codigo_servicio = input("Codigo del servicio: ")
                duracion = float(input("Duracion en horas: "))

                reserva = sistema.crear_reserva(
                    codigo,
                    identificacion,
                    codigo_servicio,
                    duracion
                )

                print("Reserva creada correctamente")
                print("Costo:", reserva.procesar())

            elif opcion == "8":

                sistema.mostrar_reservas()

            elif opcion == "9":

                codigo = input("Codigo de reserva: ")

                sistema.confirmar_reserva(codigo)

                print("Reserva confirmada correctamente")

            elif opcion == "10":

                codigo = input("Codigo de reserva: ")

                sistema.cancelar_reserva(codigo)

                print("Reserva cancelada correctamente")

            elif opcion == "0":

                print("Gracias por utilizar Software FJ")
                break

            else:

                print("Opcion incorrecta")

        except Exception as error:

            logging.exception("Error en el menu principal")

            print("\nERROR CONTROLADO:")
            print(error)

        else:

            print("\nOperacion ejecutada correctamente")

        finally:

            print("\nRegresando al menu principal...")


if __name__ == "__main__":

    menu()

