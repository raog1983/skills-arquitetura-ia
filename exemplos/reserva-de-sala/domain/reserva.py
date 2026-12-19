from dataclasses import dataclass


@dataclass(frozen=True)
class Reserva:
    sala: str
    inicio: int
    fim: int

    def __post_init__(self):
        if not self.sala.strip():
            raise ValueError("sala obrigatória")
        if self.fim <= self.inicio:
            raise ValueError("período inválido")

    def sobrepoe(self, outra: "Reserva") -> bool:
        return (
            self.sala == outra.sala
            and self.inicio < outra.fim
            and outra.inicio < self.fim
        )
