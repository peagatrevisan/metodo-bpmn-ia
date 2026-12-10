"""Ferramentas do agente (o que, em produção, seria exposto por um servidor MCP).

- consultar_andamento: SÓ LEITURA. Lê a planilha de processos e respeita o segredo de justiça.
- abrir_solicitacao: ALTERA DADOS. Só executa com confirmação explícita do usuário e registra.
"""
import csv
import os
import re
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ_PROCESSOS = os.path.join(BASE, "dados", "processos.csv")
REGISTRO = []  # registro (log) das ações que alteram dados

PADRAO_PROCESSO = r"\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}"


def achar_numero_processo(texto):
    """Procura um número de processo no texto do cidadão. Devolve None se não houver."""
    m = re.search(PADRAO_PROCESSO, texto)
    return m.group(0) if m else None


def consultar_andamento(numero_processo):
    """Devolve a situação do processo. Processo sigiloso: não revela nenhum detalhe."""
    with open(ARQ_PROCESSOS, encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            if linha["numero_processo"] == numero_processo:
                if linha["segredo_justica"] == "Sim":
                    return {"encontrado": True, "sigiloso": True,
                            "mensagem": "Processo em segredo de justiça: detalhes só para as partes e advogados, com identificação."}
                return {"encontrado": True, "sigiloso": False,
                        "situacao_atual": linha["situacao_atual"],
                        "ultima_movimentacao": linha["ultima_movimentacao"],
                        "data_ultima_movimentacao": linha["data_ultima_movimentacao"],
                        "proximo_passo": linha["proximo_passo"]}
    return {"encontrado": False, "mensagem": "Número de processo não encontrado. Confira o número."}


def abrir_solicitacao(assunto, numero_processo=None, confirmado=False):
    """Abre uma solicitação de atendimento. Sem confirmação do usuário, não faz nada."""
    if not confirmado:
        return {"executado": False, "mensagem": "Ação não executada: falta a confirmação do usuário."}
    protocolo = f"SOL-{datetime.now():%Y%m%d%H%M%S}"
    REGISTRO.append({"protocolo": protocolo, "assunto": assunto, "processo": numero_processo,
                     "quando": datetime.now().isoformat(timespec="seconds")})
    return {"executado": True, "protocolo": protocolo}
