
from sistema import Sistema
from entidades import Cliente

from servicios import Sala
from servicios import Equipo
from servicios import Asesoria

import logging


sistema = Sistema()


def ejecutar_prueba(numero, descripcion, funcion, debe_fallar=False):

    print(f"\nPRUEBA {numero}: {descripcion}")

    try:

        funcion()

    except Exception as error:

        logging.exception(
            "Error en prueba %s: %s",
            numero,
            descripcion
        )

        if debe_fallar:
            print("CORRECTO: Error controlado:", error)
        else:
            print("ERROR: La prueba no pudo completarse:", error)

    else:

        if debe_fallar:
            print("ERROR: Se esperaba una excepción")
        else:
            print("CORRECTO: Operación realizada")

    finally:

        print("Prueba finalizada")


def ejecutar_pruebas():

    print("\n====================================")
    print("       PRUEBAS SOFTWARE FJ")
    print("====================================")

    # PRUEBA 1
    ejecutar_prueba(
        1,
        "Registrar cliente válido",
        lambda: sistema.registrar_cliente(
            Cliente(
                "1001",
                "Carlos Perez",
                "carlos@gmail.com",
                "3001234567"
            )
        )
    )

    # PRUEBA 2
    ejecutar_prueba(
        2,
        "Registrar cliente sin nombre",
        lambda: Cliente(
            "1002",
            "",
            "ana@gmail.com",
            "3001234567"
        ),
        True
    )

    # PRUEBA 3
    ejecutar_prueba(
        3,
        "Registrar correo inválido",
        lambda: Cliente(
            "1003",
            "Ana Lopez",
            "correo incorrecto",
            "3001234567"
        ),
        True
    )

    # PRUEBA 4
    ejecutar_prueba(
        4,
        "Registrar sala",
        lambda: sistema.registrar_servicio(
            Sala(
                "S001",
                "Sala Principal",
                50000,
                20
            )
        )
    )

    # PRUEBA 5
    ejecutar_prueba(
        5,
        "Registrar equipo",
        lambda: sistema.registrar_servicio(
            Equipo(
                "E001",
                "Computador",
                10000,
                5
            )
        )
    )

    # PRUEBA 6
    ejecutar_prueba(
        6,
        "Registrar asesoría",
        lambda: sistema.registrar_servicio(
            Asesoria(
                "A001",
                "Asesoria de software",
                80000,
                "Programacion Python"
            )
        )
    )

    # PRUEBA 7
    ejecutar_prueba(
        7,
        "Crear reserva válida",
        lambda: sistema.crear_reserva(
            "R001",
            "1001",
            "S001",
            2
        )
    )

    # PRUEBA 8
    ejecutar_prueba(
        8,
        "Crear reserva con cliente inexistente",
        lambda: sistema.crear_reserva(
            "R002",
            "9999",
            "S001",
            2
        ),
        True
    )

    # PRUEBA 9
    ejecutar_prueba(
        9,
        "Confirmar reserva",
        lambda: sistema.confirmar_reserva("R001")
    )

    # PRUEBA 10
    ejecutar_prueba(
        10,
        "Cancelar reserva confirmada",
        lambda: sistema.cancelar_reserva("R001"),
        True
    )

    # PRUEBA 11
    ejecutar_prueba(
        11,
        "Crear reserva con duración negativa",
        lambda: sistema.crear_reserva(
            "R003",
            "1001",
            "S001",
            -2
        ),
        True
    )

    # PRUEBA 12
    ejecutar_prueba(
        12,
        "Registrar servicio duplicado",
        lambda: sistema.registrar_servicio(
            Sala(
                "S001",
                "Sala Duplicada",
                60000,
                30
            )
        ),
        True
    )

    # PRUEBA 13
    ejecutar_prueba(
        13,
        "Calcular costo con impuesto y descuento",
        lambda: print(
            "Total:",
            sistema.buscar_servicio("S001").calcular_total(
                2,
                19,
                10
            )
        )
    )

    # RESULTADOS
    print("\n====================================")
    print("       RESUMEN DE PRUEBAS")
    print("====================================")

    print("Clientes registrados:", len(sistema.clientes))
    print("Servicios registrados:", len(sistema.servicios))
    print("Reservas registradas:", len(sistema.reservas))

    print("\nConsulte logs/software_fj.log")

    print("\nPRUEBAS FINALIZADAS")


if __name__ == "__main__":

    ejecutar_pruebas()



