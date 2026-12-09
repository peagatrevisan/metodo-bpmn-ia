import csv, random, json
random.seed(7)
rows = list(csv.DictReader(open("pedidos_alvara_sinteticos.csv", encoding="utf-8")))
N = len(rows)
DEV_DEPOIS = 0.10
fator = (N + N*DEV_DEPOIS*1.6) / (N + N*0.38*1.6)   # fila menor com menos reanálises
res = []
for r in rows:
    dev = int(r["devolucoes"]); amb = r["parecer_ambiental"] == "Sim"; prazo = int(r["dias_ate_decisao"])
    base = prazo - 9*dev - (18 if amb else 0)
    dev2 = dev if (dev and random.random() < DEV_DEPOIS/0.38) else 0
    prazo2 = max(10, round(base*fator + 9*dev2))           # parecer em paralelo: sobreposto à fila
    res.append(dict(canal=r["canal"], dev=dev, dev2=dev2, p=prazo, p2=prazo2, c=int(r["contatos_status"])))
def m(xs): return sum(xs)/len(xs)
k = {
 "prazo_antes": m([x["p"] for x in res]), "prazo_depois": m([x["p2"] for x in res]),
 "devol_antes": 100*m([x["dev"]>0 for x in res]), "devol_depois": 100*m([x["dev2"]>0 for x in res]),
 "reanal_antes": sum(x["dev"] for x in res), "reanal_depois": sum(x["dev2"] for x in res),
 "ate30_antes": 100*m([x["p"]<=30 for x in res]), "ate30_depois": 100*m([x["p2"]<=30 for x in res]),
 "contatos_antes": sum(x["c"] for x in res), "contatos_depois": round(sum(x["c"] for x in res)*0.5),
}
canais = {}
for c in ["Digital","Balcão"]:
    sub = [x for x in res if x["canal"]==c]
    canais[c] = {"n": len(sub), "antes": m([x["p"] for x in sub]), "depois": m([x["p2"] for x in sub])}
print(json.dumps(k, indent=1)); print(canais); print("fator", fator)
json.dump({"k":k,"canais":canais,"fator":fator}, open("kpis.json","w"))
