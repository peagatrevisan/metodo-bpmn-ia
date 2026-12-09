import json
d = json.load(open("kpis.json")); k = d["k"]; c = d["canais"]
f1 = lambda x: f"{x:.1f}".replace(".", ",")
f0 = lambda x: f"{x:.0f}"
tiles = [
 ("Prazo médio até a decisão", f1(k["prazo_antes"])+" dias", f1(k["prazo_depois"])+" dias", "meta legal: 30 dias"),
 ("Pedidos devolvidos", f0(k["devol_antes"])+"%", f0(k["devol_depois"])+"%", "conferência na entrada"),
 ("Reanálises no mês", f0(k["reanal_antes"]), f0(k["reanal_depois"]), "capacidade liberada para a fila"),
 ("Decididos em até 30 dias", f0(k["ate30_antes"])+"%", f0(k["ate30_depois"])+"%", "dos 450 pedidos do mês"),
 ("Contatos \"como está meu alvará?\"", f0(k["contatos_antes"]), f0(k["contatos_depois"]), "premissa: −50% com status automático"),
]
tiles_html = "".join(f'''<div class="tile"><div class="tl">{t}</div><div class="tv"><span class="antes">{a}</span><span class="seta">→</span><span class="depois">{b}</span></div><div class="tn">{n}</div></div>''' for t,a,b,n in tiles)
# grouped horizontal bars: prazo por canal
W, X0, XMAX = 640, 150, 60
sx = lambda v: X0 + (W - X0 - 30) * v / XMAX
bars = ""; y = 20
for nome in ["Digital", "Balcão"]:
    v = c[nome]
    bars += f'<text x="{X0-12}" y="{y+22}" text-anchor="end" class="lab">{nome} ({v["n"]})</text>'
    for i,(serie,cls) in enumerate([("antes","s1"),("depois","s2")]):
        val = v[serie]; yy = y + i*20
        bars += f'<g class="bar"><rect x="{X0}" y="{yy}" width="{sx(val)-X0:.1f}" height="16" rx="4" class="{cls}"/><title>{nome}, {serie}: {f1(val)} dias</title><text x="{sx(val)+6:.1f}" y="{yy+12}" class="val">{f1(val)}</text></g>'
    y += 60
x30 = sx(30)
ticks = "".join(f'<line x1="{sx(t):.1f}" x2="{sx(t):.1f}" y1="12" y2="{y-6}" class="grid"/><text x="{sx(t):.1f}" y="{y+8}" text-anchor="middle" class="tick">{t}</text>' for t in range(0, 61, 10))
svg = f'''<svg viewBox="0 0 {W} {y+20}" role="img" aria-label="Prazo médio por canal, antes e depois">{ticks}<line x1="{x30:.1f}" x2="{x30:.1f}" y1="8" y2="{y-6}" class="meta"/><text x="{x30+4:.1f}" y="10" class="metal">prazo legal: 30 dias</text>{bars}</svg>'''
html = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Alvarás de Vale Azul: antes × depois</title>
<style>
:root{{--surface:#fff;--text:#191919;--text2:#666;--s1:#257de0;--s2:#f47230;--grid:#e6e6e6;--card:#f6f7f9}}
@media (prefers-color-scheme:dark){{:root{{--surface:#191919;--text:#efefef;--text2:#9c9c9c;--s1:#338ced;--s2:#e76624;--grid:#333;--card:#222}}}}
body{{margin:0;background:var(--surface);color:var(--text);font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
main{{max-width:960px;margin:0 auto;padding:28px 24px}}
h1{{font-size:22px;margin:0 0 4px}} .sub{{color:var(--text2);margin:0 0 20px}}
.tag{{display:inline-block;font-size:12px;padding:2px 8px;border-radius:10px;background:var(--card);color:var(--text2);margin-left:6px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:24px}}
.tile{{background:var(--card);border-radius:10px;padding:12px 14px}}
.tl{{color:var(--text2);font-size:12.5px}} .tv{{font-size:18px;font-weight:600;margin:6px 0 2px}}
.antes{{color:var(--text2);font-weight:500}} .seta{{color:var(--text2);margin:0 6px;font-weight:400}} .tn{{color:var(--text2);font-size:12px}}
h2{{font-size:16px;margin:8px 0 6px}}
.legend{{display:flex;gap:16px;color:var(--text2);font-size:12.5px;margin-bottom:4px}} .sw{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-2px}}
svg{{width:100%;max-width:640px;display:block}} .s1{{fill:var(--s1)}} .s2{{fill:var(--s2)}}
.grid{{stroke:var(--grid);stroke-width:1}} .tick,.val,.lab,.metal{{fill:var(--text2);font-size:12px}} .lab{{fill:var(--text)}}
.meta{{stroke:var(--text);stroke-dasharray:4 3;stroke-width:1.5}} .bar:hover rect{{opacity:.8}}
.premissas{{background:var(--card);border-radius:10px;padding:12px 16px;margin-top:20px;color:var(--text2);font-size:13px}} .premissas b{{color:var(--text)}}
ul{{margin:6px 0 0;padding-left:18px}}
</style></head><body><main>
<h1>Alvarás de Vale Azul: antes × depois <span class="tag">dados sintéticos</span></h1>
<p class="sub">Conferência na entrada (regra + IA), parecer ambiental em paralelo e status automático. 450 pedidos de um mês.</p>
<div class="tiles">{tiles_html}</div>
<h2>Prazo médio até a decisão, por canal (dias)</h2>
<div class="legend"><span><span class="sw" style="background:var(--s1)"></span>Antes</span><span><span class="sw" style="background:var(--s2)"></span>Depois</span></div>
{svg}
<p class="sub" style="margin-top:6px">Quem usa o balcão melhora tanto quanto quem usa o digital: a solução não cria uma fila de segunda classe.</p>
<div class="premissas"><b>Premissas</b><ul>
<li>Devolução cai de 38% para cerca de 10% com a conferência na entrada.</li>
<li>O tempo de fila cai na proporção da demanda de análise ({f0(k["reanal_antes"])} → {f0(k["reanal_depois"])} reanálises; fator {str(round(d["fator"],2)).replace(".",",")}).</li>
<li>O parecer ambiental (~18 dias) corre em paralelo e fica sobreposto ao tempo de fila.</li>
<li>Status automático reduz pela metade os contatos de acompanhamento.</li>
<li><b>Resultado:</b> o prazo cai para cerca de {f0(k["prazo_depois"])} dias, perto da meta de 30. Para ficar abaixo dela, o próximo passo é usar o resumo da IA para acelerar a análise ou reduzir ainda mais as devoluções.</li>
</ul></div>
</main></body></html>'''
open("painel_antes_depois.html","w",encoding="utf-8").write(html)
