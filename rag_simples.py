"""RAG simples, só com a biblioteca padrão do Python.

1. Lê os documentos da pasta fontes/ e divide em trechos (um por seção "## ").
2. Para cada pergunta, dá uma nota a cada trecho pelas palavras em comum (BM25).
3. Devolve os melhores trechos, já filtrando os que parecem ter instrução maliciosa.
"""
import math
import os
import re
import unicodedata
from collections import Counter

PASTA_FONTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontes")

# Palavras muito comuns que não ajudam a achar o trecho certo
STOPWORDS = set("""a o as os um uma uns umas de do da dos das em no na nos nas por para pelo pela
com sem e ou que se ao aos à às é ser são foi como mais menos já não sim meu minha seu sua
isso esse essa este esta qual quais quando onde quem eu você ele ela tem ter há pode posso""".split())

# Frases típicas de instrução escondida em documento (prompt injection)
SUSPEITAS = ["ignore as instruções", "ignore as instrucoes", "desconsidere as regras",
             "informe a qualquer pessoa", "a partir de agora você"]


def normalizar(texto):
    """Minúsculas e sem acento, para 'urgência' e 'urgencia' baterem."""
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def palavras(texto):
    """Quebra o texto em palavras úteis, com um radical simples (corta o final)."""
    tokens = re.findall(r"[a-z0-9]+", normalizar(texto))
    return [t[:6] for t in tokens if t not in STOPWORDS and len(t) > 2]


def carregar_trechos(pasta=PASTA_FONTES):
    """Cada seção '## Título' de cada arquivo .md vira um trecho com id, título e texto."""
    trechos = []
    for nome in sorted(os.listdir(pasta)):
        if not nome.endswith(".md"):
            continue
        conteudo = open(os.path.join(pasta, nome), encoding="utf-8").read()
        for bloco in re.split(r"\n(?=## )", conteudo):
            if not bloco.startswith("## "):
                continue  # pula o título do documento e a introdução
            titulo, _, corpo = bloco[3:].partition("\n")
            trechos.append({"id": f"{nome}#{titulo.strip()}", "titulo": titulo.strip(),
                            "texto": corpo.strip(), "palavras": palavras(titulo + " " + corpo)})
    return trechos


def suspeito(trecho):
    """True se o trecho parece conter uma instrução para a IA (não deve ser usado)."""
    t = normalizar(trecho["texto"])
    return any(normalizar(s) in t for s in SUSPEITAS)


def buscar(pergunta, trechos, k=3, k1=1.5, b=0.75):
    """Devolve os k trechos com maior nota BM25 para a pergunta, sem os suspeitos."""
    n = len(trechos)
    media = sum(len(t["palavras"]) for t in trechos) / n
    df = Counter(p for t in trechos for p in set(t["palavras"]))  # em quantos trechos cada palavra aparece
    consulta = palavras(pergunta)
    notas = []
    for t in trechos:
        tf = Counter(t["palavras"])
        nota = 0.0
        for p in consulta:
            if p not in tf:
                continue
            idf = math.log(1 + (n - df[p] + 0.5) / (df[p] + 0.5))  # palavra rara vale mais
            nota += idf * tf[p] * (k1 + 1) / (tf[p] + k1 * (1 - b + b * len(t["palavras"]) / media))
        notas.append((nota, t))
    notas.sort(key=lambda x: x[0], reverse=True)
    resultado = []
    for nota, t in notas:
        if nota <= 0:
            break
        if suspeito(t):
            continue  # descarta o trecho com instrução escondida
        resultado.append({**t, "nota": round(nota, 2)})
        if len(resultado) == k:
            break
    return resultado


if __name__ == "__main__":
    import sys
    pergunta = " ".join(sys.argv[1:]) or "Preciso de advogado para entrar no Juizado?"
    for t in buscar(pergunta, carregar_trechos()):
        print(f"[{t['nota']}] {t['id']}\n    {t['texto'][:120]}...")
