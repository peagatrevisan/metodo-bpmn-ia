import csv, random
from datetime import date, timedelta
random.seed(42)
DOCS = ["Requerimento","RG/CPF","Matrícula do imóvel","Planta baixa","Planta de situação",
        "Cortes e fachadas","ART/RRT","Memorial descritivo","IPTU quitado","Certidão negativa",
        "Licença ambiental prévia","Laudo de sondagem","Procuração","Comprovante de taxa"]
TIPOS = ["Residencial unifamiliar","Residencial multifamiliar","Comercial","Ampliação","Reforma"]
linhas = []
for i in range(1, 451):
    entrada = date(2026, 10, 1) + timedelta(days=random.randint(0, 30))
    canal = "Balcão" if random.random() < 0.20 else "Digital"
    devolvido = random.random() < 0.38
    devol = random.choices([1, 2, 3], [0.55, 0.30, 0.15])[0] if devolvido else 0
    faltantes = random.sample(DOCS, random.randint(1, 3)) if devolvido else []
    ambiental = random.random() < 0.25
    prazo = max(12, round(random.gauss(42, 6) + 9 * devol + (18 if ambiental else 0)))
    contatos = max(0, round(random.gauss(2 * prazo / 52, 0.8)))
    linhas.append({
        "id_pedido": f"ALV-2026-{i:04d}",
        "data_entrada": entrada.isoformat(),
        "canal": canal,
        "tipo_obra": random.choice(TIPOS),
        "area_m2": random.randint(40, 900),
        "docs_enviados_de_14": 14 - len(faltantes),
        "docs_faltantes": "; ".join(faltantes),
        "devolucoes": devol,
        "parecer_ambiental": "Sim" if ambiental else "Não",
        "dias_ate_decisao": prazo,
        "contatos_status": contatos,
    })
with open("pedidos_alvara_sinteticos.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=linhas[0].keys()); w.writeheader(); w.writerows(linhas)
n = len(linhas)
print("pedidos", n)
print("% devolvidos", round(sum(l["devolucoes"] > 0 for l in linhas) / n * 100, 1))
dv = [l["devolucoes"] for l in linhas if l["devolucoes"] > 0]
print("devoluções por devolvido", round(sum(dv) / len(dv), 2))
print("% ambiental", round(sum(l["parecer_ambiental"] == "Sim" for l in linhas) / n * 100, 1))
print("% balcão", round(sum(l["canal"] == "Balcão" for l in linhas) / n * 100, 1))
print("prazo médio", round(sum(l["dias_ate_decisao"] for l in linhas) / n, 1))
print("contatos", sum(l["contatos_status"] for l in linhas))
