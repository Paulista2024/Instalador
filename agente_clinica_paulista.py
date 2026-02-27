#!/usr/bin/env python3
"""Agente virtual da Clínica Paulista para orientação inicial de clientes.

Uso:
  python3 agente_clinica_paulista.py
"""

from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass
class ContextoCliente:
    nome: str | None = None
    convenio: str | None = None
    necessidade: str | None = None


class AgenteClinicaPaulista:
    """Agente simples baseado em regras para triagem e orientação inicial."""

    def __init__(self) -> None:
        self.contexto = ContextoCliente()

    def responder(self, mensagem: str) -> str:
        texto = self._normalizar(mensagem)
        if not texto:
            return "Pode me contar com mais detalhes como posso te ajudar hoje?"

        nome = self._extrair_nome(mensagem)
        if nome:
            self.contexto.nome = nome

        if self._contém(texto, ["emergencia", "falta de ar", "dor no peito", "desmaio", "sangramento intenso"]):
            return (
                "Entendi. Se houver sintomas graves, procure imediatamente um pronto-socorro ou ligue 192. "
                "Posso te ajudar com orientações administrativas assim que estiver em segurança."
            )

        if self._contém(texto, ["agendar", "consulta", "marcar"]):
            return self._resposta_agendamento()

        if self._contém(texto, ["exame", "resultado", "laboratorio", "ultrassom", "raio x", "tomografia"]):
            return self._resposta_exames()

        if self._contém(texto, ["convenio", "plano", "particular", "valor", "preco"]):
            return self._resposta_convenio()

        if self._contém(texto, ["especialidade", "dermatologista", "cardiologista", "ortopedista", "ginecologista", "pediatra"]):
            return self._resposta_especialidades()

        if self._contém(texto, ["endereco", "local", "onde fica", "whatsapp", "telefone", "contato"]):
            return self._resposta_contato()

        if self._contém(texto, ["documento", "rg", "cpf", "preparo", "jejum"]):
            return self._resposta_documentos_preparo()

        saudacao = self._saudacao_contextual()
        return (
            f"{saudacao} Eu sou a assistente virtual da Clínica Paulista. "
            "Posso te orientar sobre agendamento, especialidades, convênios, exames e documentos necessários. "
            "Me diga o que você precisa e eu te guio no próximo passo."
        )

    def _resposta_agendamento(self) -> str:
        return (
            "Para agendar sua consulta, me informe: especialidade desejada, se é convênio ou particular, "
            "e os melhores dias/horários para você. "
            "Com isso, eu te passo a disponibilidade e os próximos passos."
        )

    def _resposta_exames(self) -> str:
        return (
            "Sobre exames: posso te orientar sobre preparo (ex.: jejum), documentos necessários e retirada de resultados. "
            "Me diga qual exame você precisa e se já possui pedido médico."
        )

    def _resposta_convenio(self) -> str:
        return (
            "Atendemos pacientes por convênio e particular. "
            "Se me informar o nome do seu plano, verifico a cobertura e te explico como seguir com a autorização, se necessário."
        )

    def _resposta_especialidades(self) -> str:
        return (
            "Temos atendimento em diversas especialidades. "
            "Se você me contar seus sintomas ou objetivo da consulta, posso sugerir a especialidade mais adequada para começar."
        )

    def _resposta_contato(self) -> str:
        return (
            "Posso te direcionar para o setor de atendimento da Clínica Paulista para confirmação rápida de horários e valores. "
            "Se quiser, já seguimos por aqui com sua necessidade e eu organizo tudo que você precisa informar."
        )

    def _resposta_documentos_preparo(self) -> str:
        return (
            "Normalmente solicitamos documento com foto, CPF, carteirinha do convênio (se houver) e pedido médico para exames. "
            "Alguns exames exigem preparo específico; me diga qual exame/consulta e eu te passo as orientações certinhas."
        )

    def _saudacao_contextual(self) -> str:
        if self.contexto.nome:
            return f"Perfeito, {self.contexto.nome}."
        return "Perfeito."

    @staticmethod
    def _normalizar(texto: str) -> str:
        texto = texto.lower().strip()
        return re.sub(r"\s+", " ", texto)

    @staticmethod
    def _contém(texto: str, palavras: list[str]) -> bool:
        return any(p in texto for p in palavras)

    @staticmethod
    def _extrair_nome(texto_original: str) -> str | None:
        padrao = re.search(r"(?:meu nome e|me chamo|sou)\s+([A-Za-zÀ-ÿ'-]{2,}(?:\s+[A-Za-zÀ-ÿ'-]{2,}){0,2})", texto_original, re.IGNORECASE)
        if not padrao:
            return None
        return padrao.group(1).strip().title()


def main() -> None:
    agente = AgenteClinicaPaulista()
    print("Agente Clínica Paulista: Olá! Como posso ajudar você hoje?")
    while True:
        try:
            entrada = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAgente Clínica Paulista: Obrigada pelo contato. Se precisar, estou à disposição!")
            break

        if entrada.lower() in {"sair", "encerrar", "fim", "tchau"}:
            print("Agente Clínica Paulista: Obrigada pelo contato. Tenha um ótimo dia!")
            break

        print(f"Agente Clínica Paulista: {agente.responder(entrada)}")


if __name__ == "__main__":
    main()
