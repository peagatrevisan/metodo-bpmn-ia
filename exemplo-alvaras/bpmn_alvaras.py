"""Gera o AS-IS e o TO-BE de Vale Azul em BPMN 2.0 (HTML) e exporta PDF.
Uso: python3 bpmn_alvaras.py  (precisa de google-chrome ou chromium para o PDF)
"""
import os, shutil, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ferramentas"))
from bpmn_svg import gerar_html

RAIAS = ["Requerente", "Plataforma", "Analista", "Meio Ambiente"]

as_is = {
    "titulo": "AS-IS: alvará de construção (hoje)",
    "subtitulo": "Prefeitura de Vale Azul (caso fictício) · 450 pedidos/mês · prazo legal de 30 dias",
    "autor": "Método BPMN + IA",
    "pool": "Processo atual",
    "altura_raia": 128,
    "raias": RAIAS,
    "linhas_por_raia": {"Analista": 2},
    "nos": [
        {"id": "ini", "tipo": "inicio", "raia": "Requerente", "x": 22, "rotulo": "Precisa de\nalvará"},
        {"id": "envia", "tipo": "tarefa", "raia": "Requerente", "x": 120, "rotulo": "Envia pedido\n+ 14 PDFs"},
        {"id": "corrige", "tipo": "tarefa", "raia": "Requerente", "x": 470, "rotulo": "Corrige e\nreenvia"},
        {"id": "liga", "tipo": "tarefa", "raia": "Requerente", "x": 820, "destaque": True, "problema": 3,
         "rotulo": "Liga ou manda e-mail:\n\"como está meu\nalvará?\""},
        {"id": "fila", "tipo": "tarefa", "raia": "Plataforma", "x": 120, "problema": 1,
         "rotulo": "Pedido entra na\nfila sem\nconferência"},
        {"id": "espera", "tipo": "timer", "raia": "Plataforma", "x": 260, "problema": True,
         "rotulo": "Espera na fila\n(dias)"},
        {"id": "abre", "tipo": "tarefa", "raia": "Analista", "x": 360, "linha": 0, "problema": 4,
         "rotulo": "Abre o pedido\ne confere os\n14 documentos"},
        {"id": "gw1", "tipo": "gateway", "raia": "Analista", "x": 470, "linha": 0, "rotulo": "Documentação\ncompleta?",
         "rotulo_pos": "b"},
        {"id": "gw2", "tipo": "gateway", "raia": "Analista", "x": 600, "linha": 0,
         "rotulo": "Precisa de parecer\nambiental?", "rotulo_pos": "b"},
        {"id": "decide", "tipo": "tarefa", "raia": "Analista", "x": 770, "linha": 0, "rotulo": "Analisa e decide"},
        {"id": "fim", "tipo": "fim", "raia": "Analista", "x": 930, "linha": 0, "problema": 5,
         "rotulo": "Alvará emitido\nou negado\n(média: 52 dias)"},
        {"id": "parecer", "tipo": "tarefa", "raia": "Meio Ambiente", "x": 600, "problema": 2, "destaque": True,
         "rotulo": "Emite parecer\n(~18 dias)"},
        {"id": "nota", "tipo": "nota", "raia": "Meio Ambiente", "x": 300,
         "rotulo": "O parecer só é pedido depois da análise:\na espera soma ao prazo, em sequência."},
    ],
    "arestas": [
        {"de": "ini", "para": "envia"},
        {"de": "envia", "para": "fila", "sai": "b", "entra": "c"},
        {"de": "fila", "para": "espera"},
        {"de": "espera", "para": "abre", "sai": "d", "entra": "e"},
        {"de": "abre", "para": "gw1"},
        {"de": "gw1", "para": "corrige", "sai": "c", "entra": "b", "rotulo": "Não: 38%\ndevolve", "rotulo_off": (32, 0)},
        {"de": "corrige", "para": "espera", "sai": "e", "entra": "c", "via": [(260, None)]},
        {"de": "gw1", "para": "gw2", "rotulo": "Sim"},
        {"de": "gw2", "para": "parecer", "sai": "b", "entra": "c", "rotulo": "Sim: 25%", "rotulo_off": (28, 12)},
        {"de": "parecer", "para": "decide", "sai": "d", "entra": "b", "via": [(770, None)]},
        {"de": "gw2", "para": "decide", "rotulo": "Não"},
        {"de": "decide", "para": "fim"},
    ],
    "titulo_lista": "Problemas do AS-IS",
    "tipo_lista": "problemas",
    "lista": [
        "Pedido entra sem conferência: 38% voltam por documentação incompleta, gerando ~274 reanálises por mês.",
        "Parecer ambiental pedido só depois da análise: ~18 dias a mais, em sequência, para 25% dos pedidos.",
        "Sem status visível: 900 contatos por mês do tipo \"como está meu alvará?\".",
        "Capacidade de 378 análises/mês contra ~724 de demanda com retrabalho: a fila cresce.",
        "Prazo médio de 52 dias, contra 30 do prazo legal.",
    ],
}

to_be = {
    "titulo": "TO-BE: conferência na entrada, parecer em paralelo e status automático",
    "subtitulo": "Prefeitura de Vale Azul (caso fictício) · sem sistema novo · decisão do analista, por lei",
    "autor": "Método BPMN + IA",
    "pool": "Processo proposto",
    "altura_raia": 128,
    "raias": ["Requerente", "Plataforma atual", "Analista", "Meio Ambiente"],
    "linhas_por_raia": {"Plataforma atual": 2},
    "legenda": True,
    "nos": [
        {"id": "ini", "tipo": "inicio", "raia": "Requerente", "x": 18, "rotulo": "Precisa de\nalvará"},
        {"id": "envia", "tipo": "tarefa", "raia": "Requerente", "x": 100, "ganho": 5,
         "rotulo": "Envia pedido\n(site ou balcão,\ncom atendente)"},
        {"id": "corrige", "tipo": "tarefa", "raia": "Requerente", "x": 470,
         "rotulo": "Corrige na hora\no que faltou"},
        {"id": "status", "tipo": "tarefa", "raia": "Requerente", "x": 860, "ganho": 3,
         "rotulo": "Recebe o status\na cada etapa"},
        {"id": "regra14", "tipo": "tarefa", "classe": "regra", "raia": "Plataforma atual", "x": 200, "linha": 0,
         "ganho": 1, "rotulo": "Confere se os\n14 itens vieram"},
        {"id": "iapdf", "tipo": "tarefa", "classe": "ia", "raia": "Plataforma atual", "x": 345, "linha": 0,
         "rotulo": "Confere se cada\nPDF é o certo\ne legível"},
        {"id": "gwp", "tipo": "gateway", "raia": "Plataforma atual", "x": 470, "linha": 0, "rotulo": "Pendências?",
         "rotulo_pos": "b"},
        {"id": "amb", "tipo": "tarefa", "classe": "regra", "raia": "Plataforma atual", "x": 600, "linha": 0,
         "ganho": 2, "rotulo": "Critério ambiental?\nPede o parecer\njá na entrada"},
        {"id": "fila", "tipo": "tarefa", "classe": "regra", "raia": "Plataforma atual", "x": 740, "linha": 0,
         "rotulo": "Pedido completo\nentra na fila"},
        {"id": "notif", "tipo": "tarefa", "classe": "regra", "raia": "Plataforma atual", "x": 860, "linha": 1,
         "rotulo": "Notifica o\nrequerente a\ncada etapa"},
        {"id": "resumo", "tipo": "tarefa", "classe": "ia", "raia": "Analista", "x": 740,
         "rotulo": "Resume o pedido\ncom pontos de\natenção"},
        {"id": "decide", "tipo": "tarefa", "classe": "pessoa", "raia": "Analista", "x": 860, "ganho": 4,
         "rotulo": "Analisa e decide\n(confere resumo\ne documentos)"},
        {"id": "fim", "tipo": "fim", "raia": "Analista", "x": 960, "ganho": 6, "rotulo": "Alvará emitido\nou negado"},
        {"id": "parecer", "tipo": "tarefa", "classe": "pessoa", "raia": "Meio Ambiente", "x": 600,
         "rotulo": "Parecer em paralelo\n(~18 dias, junto\ncom a fila)"},
        {"id": "nota", "tipo": "nota", "raia": "Meio Ambiente", "x": 300,
         "rotulo": "Na dúvida, a IA marca \"revisão humana\".\nA IA nunca aprova nem nega o alvará."},
    ],
    "arestas": [
        {"de": "ini", "para": "envia"},
        {"de": "envia", "para": "regra14", "sai": "b", "entra": "e"},
        {"de": "regra14", "para": "iapdf"},
        {"de": "iapdf", "para": "gwp"},
        {"de": "gwp", "para": "corrige", "sai": "c", "entra": "b", "rotulo": "Sim", "rotulo_off": (14, 0)},
        {"de": "corrige", "para": "regra14", "sai": "e", "entra": "c", "via": [(200, None)]},
        {"de": "gwp", "para": "amb", "rotulo": "Não"},
        {"de": "amb", "para": "fila"},
        {"de": "amb", "para": "parecer", "sai": "b", "entra": "c", "rotulo": "25% dos\npedidos", "rotulo_off": (30, 0)},
        {"de": "fila", "para": "resumo", "sai": "b", "entra": "c"},
        {"de": "resumo", "para": "decide"},
        {"de": "parecer", "para": "decide", "sai": "d", "entra": "b", "via": [(860, None)]},
        {"de": "decide", "para": "fim"},
        {"de": "decide", "para": "notif", "sai": "c", "entra": "b", "tracejado": True},
        {"de": "notif", "para": "status", "sai": "c", "entra": "b", "tracejado": True},
    ],
    "titulo_lista": "Ganhos do TO-BE",
    "tipo_lista": "ganhos",
    "lista": [
        "O erro de documentação aparece na hora do envio, não dias depois: devolução de 38% para ~10% (premissa), ~200 análises liberadas por mês.",
        "O parecer ambiental corre junto com a fila: até 18 dias a menos para 25% dos pedidos.",
        "O requerente recebe o status a cada etapa: menos contatos de \"como está meu alvará?\".",
        "A decisão continua com o analista, agora apoiada por um resumo da IA.",
        "O balcão usa a mesma conferência, com o atendente: mesmo prazo para quem não usa o digital.",
        "Prazo médio estimado em ~32 dias (dados sintéticos), perto da meta de 30.",
    ],
}


def exportar(spec, nome):
    gerar_html(spec, nome + ".html")
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if chrome:
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={nome}.pdf", nome + ".html"], capture_output=True)
        print("gerado:", nome + ".pdf")
    else:
        print("sem navegador headless: abra", nome + ".html", "e salve em PDF com Ctrl+P")


if __name__ == "__main__":
    exportar(as_is, "BPMN_AS-IS_Alvaras")
    exportar(to_be, "BPMN_TO-BE_Alvaras")
