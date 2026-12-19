from typing import Protocol

from domain.reserva import Reserva


class Agenda(Protocol):
    def da_sala(self, nome: str) -> tuple[Reserva, ...]: ...
    def salvar(self, reserva: Reserva) -> None: ...


def agendar(reserva: Reserva, agenda: Agenda) -> None:
    if any(reserva.sobrepoe(anterior) for anterior in agenda.da_sala(reserva.sala)):
        raise ValueError("sala indisponível")
    agenda.salvar(reserva)
