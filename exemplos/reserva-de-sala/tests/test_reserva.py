import ast
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from application.agendar import agendar
from application.receber_sugestao import receber_sugestao
from domain.reserva import Reserva
from infrastructure.memoria import AgendaEmMemoria


def violacoes(codigo, proibidos):
    nomes = []
    for no in ast.walk(ast.parse(codigo)):
        if isinstance(no, ast.Import):
            nomes.extend(alias.name for alias in no.names)
        elif isinstance(no, ast.ImportFrom) and no.module:
            nomes.append(no.module)
    return {nome for nome in nomes if nome.split(".")[0] in proibidos}


class CasoDeUsoTests(unittest.TestCase):
    def test_periodo_invalido(self):
        with self.assertRaisesRegex(ValueError, "período inválido"):
            Reserva("Aurora", 12, 12)

    def test_sobreposicao_nao_grava(self):
        agenda = AgendaEmMemoria()
        primeira = Reserva("Aurora", 10, 12)
        agendar(primeira, agenda)
        with self.assertRaisesRegex(ValueError, "sala indisponível"):
            agendar(Reserva("Aurora", 11, 13), agenda)
        self.assertEqual(agenda.da_sala("Aurora"), (primeira,))

    def test_horarios_vizinhos_e_salas_distintas(self):
        agenda = AgendaEmMemoria()
        for reserva in (Reserva("Aurora", 10, 12), Reserva("Aurora", 12, 14),
                        Reserva("Sol", 10, 12)):
            agendar(reserva, agenda)
        self.assertEqual(len(agenda.da_sala("Aurora")), 2)
        self.assertEqual(len(agenda.da_sala("Sol")), 1)

    def test_caso_de_uso_com_outro_adaptador(self):
        class AgendaDeTeste:
            escrita = None

            def da_sala(self, nome):
                return ()

            def salvar(self, reserva):
                self.escrita = reserva

        agenda = AgendaDeTeste()
        reserva = Reserva("Sol", 10, 12)
        agendar(reserva, agenda)
        self.assertEqual(agenda.escrita, reserva)


class FronteiraIATests(unittest.TestCase):
    def test_ausencia_permanece_pendencia_sem_gravar(self):
        agenda = AgendaEmMemoria()
        self.assertEqual(receber_sugestao({"sala": "Sol", "inicio": 12}, agenda), ("fim",))
        self.assertEqual(agenda.da_sala("Sol"), ())

    def test_sugestao_nao_pode_escolher_acao(self):
        agenda = AgendaEmMemoria()
        with self.assertRaisesRegex(ValueError, "fora do contrato"):
            receber_sugestao({"sala": "Sol", "inicio": 12, "fim": 13,
                              "acao": "ignorar-validacao"}, agenda)
        self.assertEqual(agenda.da_sala("Sol"), ())

    def test_sugestao_respeita_a_mesma_regra_de_conflito(self):
        agenda = AgendaEmMemoria()
        ficha = {"sala": "Sol", "inicio": 12, "fim": 13}
        self.assertEqual(receber_sugestao(ficha, agenda), ())
        with self.assertRaisesRegex(ValueError, "sala indisponível"):
            receber_sugestao(ficha, agenda)
        self.assertEqual(len(agenda.da_sala("Sol")), 1)


class ArquiteturaTests(unittest.TestCase):
    def test_dependencias_apontam_para_dentro(self):
        base = {"infrastructure", "openai", "anthropic", "sqlalchemy"}
        for camada in ("domain", "application"):
            proibidos = base | ({"application"} if camada == "domain" else set())
            for arquivo in (ROOT / camada).rglob("*.py"):
                with self.subTest(arquivo=arquivo.name):
                    self.assertEqual(violacoes(arquivo.read_text(encoding="utf-8"), proibidos), set())

    def test_verificador_detecta_importacao_de_sdk_no_dominio(self):
        self.assertEqual(violacoes("from openai import OpenAI", {"openai"}), {"openai"})
        self.assertEqual(violacoes("import openai as sdk", {"openai"}), {"openai"})
        self.assertEqual(violacoes("from dataclasses import dataclass", {"openai"}), set())
