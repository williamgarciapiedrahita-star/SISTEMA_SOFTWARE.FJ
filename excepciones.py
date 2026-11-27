
"""
Excepciones personalizadas del sistema Software FJ.
"""




class ErrorSoftwareFJ(Exception):
    """Excepción general del sistema."""
    pass


class ClienteInvalidoError(ErrorSoftwareFJ):
    pass


class ServicioNoDisponibleError(ErrorSoftwareFJ):
    pass


class ReservaInvalidaError(ErrorSoftwareFJ):
    pass


class ReservaNoEncontradaError(ErrorSoftwareFJ):
    pass


class OperacionNoPermitidaError(ErrorSoftwareFJ):
    pass
