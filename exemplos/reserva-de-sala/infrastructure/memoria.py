from domain.reserva import Reserva


class AgendaEmMemoria:
    def __init__(self):
        self._reservas: list[Reserva] = []

    def da_sala(self, nome: str) -> tuple[Reserva, ...]:
        return tuple(r for r in self._reservas if r.sala == nome)

    def salvar(self, reserva: Reserva) -> None:
        self._reservas.append(reserva)
