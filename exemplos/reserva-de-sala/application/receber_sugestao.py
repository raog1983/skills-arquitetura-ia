from application.agendar import Agenda, agendar
from domain.reserva import Reserva


def receber_sugestao(ficha: dict, agenda: Agenda) -> tuple[str, ...]:
    campos = ("sala", "inicio", "fim")
    if set(ficha) - set(campos):
        raise ValueError("campo fora do contrato de sugestão")
    faltantes = tuple(campo for campo in campos if ficha.get(campo) is None)
    if faltantes:
        return faltantes
    sala, inicio, fim = (ficha[campo] for campo in campos)
    if not isinstance(sala, str) or type(inicio) is not int or type(fim) is not int:
        raise ValueError("tipos inválidos")
    agendar(Reserva(sala, inicio, fim), agenda)
    return ()
