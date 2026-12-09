"""Desenha diagramas BPMN 2.0 legíveis (pool, raias, eventos, tarefas, gateways)
em HTML/SVG, para exportar em PDF A4 paisagem com um navegador headless.

Uso: monte um dicionário `spec` (ver exemplo-alvaras/bpmn_alvaras.py) e chame
    gerar_html(spec, "saida.html")
Depois: google-chrome --headless --no-pdf-header-footer --print-to-pdf=saida.pdf saida.html
"""
from html import escape

W = 1080                 # largura útil do diagrama (px)
X0 = 56                  # início das raias (depois das faixas de pool e raia)
LANE_LABEL = 28
TASK_W, TASK_H = 112, 50
GW = 22                  # meia-diagonal do gateway
EV = 12                  # raio dos eventos

CORES = {
    "linha": "#2b2b2b", "texto": "#1a1a1a", "texto2": "#5a5a5a",
    "raia": "#f7f9fc", "raia_borda": "#9aa7b8", "pool": "#1f3a5f",
    "tarefa": "#ffffff", "destaque": "#fff4e0", "destaque_borda": "#d68a1c",
    "problema": "#c62828", "ganho": "#2e7d32",
    "inicio": "#2e7d32", "fim": "#2e7d32", "fim_ruim": "#c62828",
    "gw": "#fff8d6", "gw_borda": "#8a6d00",
    "regra": "#2e7d32", "ia": "#1f4e9a", "pessoa": "#b7791f",
}
BADGE = {"regra": "REGRA", "ia": "IA", "pessoa": "PESSOA"}


def _linhas(txt):
    return txt.split("\n")


def _texto(x, y, txt, size=10.5, anchor="middle", cor=None, peso="normal", italico=False):
    ls = _linhas(txt)
    y0 = y - (len(ls) - 1) * size * 0.6
    ital = ' font-style="italic"' if italico else ""
    out = [f'<text x="{x:.1f}" y="{y0:.1f}" font-size="{size}" text-anchor="{anchor}" '
           f'fill="{cor or CORES["texto"]}" font-weight="{peso}"{ital}>']
    for i, l in enumerate(ls):
        out.append(f'<tspan x="{x:.1f}" dy="{0 if i == 0 else size * 1.2:.1f}">{escape(l)}</tspan>')
    out.append("</text>")
    return "".join(out)


def _marcador(x, y, n, cor):
    return (f'<circle cx="{x}" cy="{y}" r="8" fill="{cor}"/>'
            f'<text x="{x}" y="{y + 3.6}" font-size="10" font-weight="bold" text-anchor="middle" fill="#fff">{n}</text>')


class Diagrama:
    def __init__(self, spec):
        self.spec = spec
        self.raias = spec["raias"]
        self.alt_raia = spec.get("altura_raia", 112)
        self.topo = 0
        self.pos = {}
        for n in spec["nos"]:
            i = self.raias.index(n["raia"])
            linha = n.get("linha", 0)
            nlinhas = spec.get("linhas_por_raia", {}).get(n["raia"], 1)
            topo = self.topo + i * self.alt_raia
            if nlinhas == 1:
                y = topo + self.alt_raia / 2
            else:
                y = topo + self.alt_raia * (0.3 if linha == 0 else 0.74)
            self.pos[n["id"]] = (X0 + LANE_LABEL + n["x"], y, n)

    def caixa(self, nid):
        x, y, n = self.pos[nid]
        t = n["tipo"]
        if t in ("tarefa",):
            return x - TASK_W / 2, y - TASK_H / 2, x + TASK_W / 2, y + TASK_H / 2
        if t == "gateway":
            return x - GW, y - GW, x + GW, y + GW
        r = EV + 2
        return x - r, y - r, x + r, y + r

    def ancora(self, nid, lado):
        x0, y0, x1, y1 = self.caixa(nid)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        return {"e": (x0, cy), "d": (x1, cy), "c": (cx, y0), "b": (cx, y1)}[lado]

    def no_svg(self, nid):
        x, y, n = self.pos[nid]
        t, s = n["tipo"], []
        rot = n.get("rotulo", "")
        if t == "inicio":
            s.append(f'<circle cx="{x}" cy="{y}" r="{EV}" fill="#e8f5e9" stroke="{CORES["inicio"]}" stroke-width="2"/>')
            s.append(_texto(x, y + EV + 12, rot, 9))
        elif t in ("fim", "fim_ruim"):
            cor = CORES[t]
            s.append(f'<circle cx="{x}" cy="{y}" r="{EV}" fill="#fff" stroke="{cor}" stroke-width="4"/>')
            s.append(_texto(x, y + EV + 13, rot, 9, cor=cor, peso="bold"))
        elif t == "timer":
            cor = CORES["problema"] if n.get("problema") else CORES["linha"]
            s.append(f'<circle cx="{x}" cy="{y}" r="{EV}" fill="#fff" stroke="{cor}" stroke-width="1.6"/>')
            s.append(f'<circle cx="{x}" cy="{y}" r="{EV - 3}" fill="#fff" stroke="{cor}" stroke-width="1"/>')
            s.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 6}" stroke="{cor}" stroke-width="1.4"/>'
                     f'<line x1="{x}" y1="{y}" x2="{x + 4}" y2="{y + 2}" stroke="{cor}" stroke-width="1.4"/>')
            s.append(_texto(x, y + EV + 12, rot, 9, cor=cor, peso="bold"))
        elif t == "gateway":
            s.append(f'<polygon points="{x},{y - GW} {x + GW},{y} {x},{y + GW} {x - GW},{y}" '
                     f'fill="{CORES["gw"]}" stroke="{CORES["gw_borda"]}" stroke-width="1.4"/>')
            s.append(f'<path d="M{x - 7},{y - 7} L{x + 7},{y + 7} M{x + 7},{y - 7} L{x - 7},{y + 7}" '
                     f'stroke="{CORES["linha"]}" stroke-width="2.2"/>')
            pos_rot = n.get("rotulo_pos", "c")
            if pos_rot == "c":
                s.append(_texto(x, y - GW - 8, rot, 9, peso="bold", cor="#5c4700"))
            else:
                s.append(_texto(x, y + GW + 14, rot, 9, peso="bold", cor="#5c4700"))
        elif t == "tarefa":
            tipo = n.get("classe")
            fill = CORES["destaque"] if n.get("destaque") else CORES["tarefa"]
            borda = CORES[tipo] if tipo else (CORES["destaque_borda"] if n.get("destaque") else CORES["linha"])
            s.append(f'<rect x="{x - TASK_W / 2}" y="{y - TASK_H / 2}" width="{TASK_W}" height="{TASK_H}" rx="8" '
                     f'fill="{fill}" stroke="{borda}" stroke-width="{1.8 if tipo else 1.2}"/>')
            if tipo:
                lb = BADGE[tipo]
                w = 7 + 6.2 * len(lb)
                s.append(f'<rect x="{x - TASK_W / 2 + 4}" y="{y - TASK_H / 2 - 7}" width="{w}" height="13" rx="3" fill="{CORES[tipo]}"/>'
                         f'<text x="{x - TASK_W / 2 + 4 + w / 2}" y="{y - TASK_H / 2 + 3}" font-size="8.5" '
                         f'font-weight="bold" text-anchor="middle" fill="#fff">{lb}</text>')
            s.append(_texto(x, y + 3.5, rot, 9.6))
        elif t == "nota":
            w = n.get("largura", 260)
            s.append(f'<path d="M{x + 8},{y - 18} L{x},{y - 18} L{x},{y + 18} L{x + 8},{y + 18}" fill="none" '
                     f'stroke="{CORES["texto2"]}" stroke-width="1"/>')
            s.append(_texto(x + 8, y - 4, rot, 8.8, anchor="start", cor=CORES["texto2"]))
        if n.get("problema") and t != "timer":
            x0, y0, x1, y1 = self.caixa(nid)
            s.append(_marcador(x1 - 4, y0 - 4, n["problema"], CORES["problema"]))
        if n.get("ganho"):
            x0, y0, x1, y1 = self.caixa(nid)
            s.append(_marcador(x1 - 4, y0 - 4, n["ganho"], CORES["ganho"]))
        return "".join(s)

    def aresta_svg(self, a):
        o, d = a["de"], a["para"]
        sai, entra = a.get("sai"), a.get("entra")
        ox, oy, _ = self.pos[o]
        dx, dy, _ = self.pos[d]
        if not sai:
            sai = "d" if abs(oy - dy) < 2 or dx - ox > 60 else ("b" if dy > oy else "c")
        if not entra:
            if abs(oy - dy) < 2:
                entra = "e" if dx > ox else "d"
            elif abs(dx - ox) < 4:
                entra = "c" if dy > oy else "b"
            else:
                entra = "e" if dx > ox else ("c" if dy > oy else "b")
        p0 = self.ancora(o, sai)
        p1 = self.ancora(d, entra)
        pts = [p0]
        for vx, vy in a.get("via", []):
            pts.append((X0 + LANE_LABEL + vx if vx is not None else pts[-1][0],
                        vy if vy is not None else pts[-1][1]))
        if not a.get("via"):
            if sai in ("d", "e") and entra in ("e", "d") and abs(p0[1] - p1[1]) > 1:
                mx = (p0[0] + p1[0]) / 2
                pts += [(mx, p0[1]), (mx, p1[1])]
            elif sai in ("b", "c") and entra in ("e", "d"):
                pts += [(p0[0], p1[1])]
            elif sai in ("d", "e") and entra in ("c", "b"):
                pts += [(p1[0], p0[1])]
        else:
            last = pts[-1]
            if entra in ("c", "b") and abs(last[0] - p1[0]) > 1:
                pts.append((p1[0], last[1]))
            elif entra in ("e", "d") and abs(last[1] - p1[1]) > 1:
                pts.append((last[0], p1[1]))
        pts.append(p1)
        tracejado = ' stroke-dasharray="5 4"' if a.get("tracejado") else ""
        d_attr = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        s = [f'<path d="{d_attr}" fill="none" stroke="{CORES["linha"]}" stroke-width="1.3"{tracejado} marker-end="url(#seta)"/>']
        if a.get("rotulo"):
            ax, ay = pts[0]
            bx, by = pts[1]
            lx, ly = (ax + bx) / 2, (ay + by) / 2
            off = a.get("rotulo_off", (0, -5))
            s.append(_texto(lx + off[0], ly + off[1], a["rotulo"], 9, peso="bold"))
        return "".join(s)

    def svg(self):
        alt = self.alt_raia * len(self.raias)
        s = [f'<svg viewBox="0 0 {W} {alt + 2}" width="100%" xmlns="http://www.w3.org/2000/svg" '
             f'font-family="DejaVu Sans, Arial, sans-serif">',
             '<defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{CORES["linha"]}"/></marker></defs>']
        s.append(f'<rect x="1" y="1" width="{W - 2}" height="{alt}" fill="#fff" stroke="{CORES["linha"]}" stroke-width="1.2"/>')
        s.append(f'<rect x="1" y="1" width="{X0 - 30}" height="{alt}" fill="{CORES["pool"]}"/>')
        s.append(f'<text transform="translate({X0 / 2 - 10},{alt / 2}) rotate(-90)" font-size="11" font-weight="bold" '
                 f'fill="#fff" text-anchor="middle">{escape(self.spec["pool"])}</text>')
        for i, r in enumerate(self.raias):
            y = i * self.alt_raia + 1
            s.append(f'<rect x="{X0 - 29}" y="{y}" width="{W - X0 + 28}" height="{self.alt_raia}" fill="{CORES["raia"] if i % 2 == 0 else "#fff"}" '
                     f'stroke="{CORES["raia_borda"]}" stroke-width="0.8"/>')
            s.append(f'<rect x="{X0 - 29}" y="{y}" width="{LANE_LABEL + 1}" height="{self.alt_raia}" fill="#e4e9f1" stroke="{CORES["raia_borda"]}" stroke-width="0.8"/>')
            s.append(f'<text transform="translate({X0 - 12},{y + self.alt_raia / 2}) rotate(-90)" font-size="9.5" font-weight="bold" '
                     f'fill="{CORES["pool"]}" text-anchor="middle">{escape(r)}</text>')
        for a in self.spec["arestas"]:
            s.append(self.aresta_svg(a))
        for n in self.spec["nos"]:
            s.append(self.no_svg(n["id"]))
        s.append("</svg>")
        return "".join(s)


def gerar_html(spec, caminho):
    d = Diagrama(spec)
    itens = spec.get("lista", [])
    cor_lista = CORES["problema"] if spec.get("tipo_lista") == "problemas" else CORES["ganho"]
    lis = "".join(
        f'<li><span class="n" style="background:{cor_lista}">{i}</span>{escape(t)}</li>'
        for i, t in enumerate(itens, 1))
    legenda = ""
    if spec.get("legenda"):
        legenda = ('<div class="leg"><span><b style="background:#2e7d32">REGRA</b> automático, sempre igual</span>'
                   '<span><b style="background:#1f4e9a">IA</b> sugere, confere, resume</span>'
                   '<span><b style="background:#b7791f">PESSOA</b> decide</span></div>')
    html = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>{escape(spec["titulo"])}</title>
<style>
@page {{ size: A4 landscape; margin: 0; }}
body {{ margin: 0; font-family: "DejaVu Sans", Arial, sans-serif; color: #1a1a1a; }}
.cab {{ background: {CORES["pool"]}; color: #fff; padding: 12px 22px 10px; display: flex; justify-content: space-between; align-items: flex-end; }}
.cab h1 {{ margin: 0; font-size: 19px; }} .cab .s {{ font-size: 10.5px; opacity: .85; margin-top: 3px; }}
.cab .r {{ text-align: right; font-size: 10px; opacity: .85; }}
.corpo {{ padding: 12px 18px 0; }}
.leg {{ display: flex; gap: 18px; font-size: 10px; color: #444; margin: 0 0 6px 4px; }}
.leg b {{ color: #fff; font-size: 8.5px; padding: 1px 5px; border-radius: 3px; margin-right: 4px; }}
h2 {{ font-size: 13px; color: {cor_lista}; margin: 10px 4px 6px; }}
ol {{ list-style: none; padding: 0 4px; margin: 0; columns: 2; column-gap: 28px; font-size: 10.2px; }}
li {{ break-inside: avoid; margin: 0 0 6px; display: flex; gap: 7px; align-items: flex-start; }}
.n {{ flex: none; width: 16px; height: 16px; border-radius: 50%; color: #fff; font-weight: bold; font-size: 9.5px;
      display: inline-flex; align-items: center; justify-content: center; }}
</style></head><body>
<div class="cab"><div><h1>{escape(spec["titulo"])}</h1><div class="s">{escape(spec.get("subtitulo", ""))}</div></div>
<div class="r">Notação BPMN 2.0<br>{escape(spec.get("autor", ""))}</div></div>
<div class="corpo">{legenda}{d.svg()}
<h2>{escape(spec.get("titulo_lista", ""))}</h2><ol>{lis}</ol></div>
</body></html>'''
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html)
