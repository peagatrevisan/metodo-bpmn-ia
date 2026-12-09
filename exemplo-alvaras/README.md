# Exemplo: Alvarás de Vale Azul (caso fictício)

Um desafio fictício resolvido com o método, para mostrar o que cada passo entrega.

**O desafio:** uma prefeitura fictícia recebe 450 pedidos de alvará de construção por mês. O prazo legal é de 30 dias, mas a média é de 52. 38% dos pedidos voltam por documentação incompleta, 25% esperam parecer da Secretaria de Meio Ambiente (cerca de 18 dias), há 900 contatos por mês do tipo "como está meu alvará?" e 20% dos requerentes usam o balcão. A decisão sobre o alvará é do analista, por lei.

| Passo | Arquivo |
|---|---|
| 0. Dados sintéticos | [`gerar_dados.py`](gerar_dados.py) → [`pedidos_alvara_sinteticos.csv`](pedidos_alvara_sinteticos.csv) |
| 2. AS-IS em BPMN 2.0 | [`bpmn_alvaras.py`](bpmn_alvaras.py) → [`BPMN_AS-IS_Alvaras.pdf`](BPMN_AS-IS_Alvaras.pdf) |
| 3. TO-BE em BPMN 2.0 (regra, IA, pessoa) | [`bpmn_alvaras.py`](bpmn_alvaras.py) → [`BPMN_TO-BE_Alvaras.pdf`](BPMN_TO-BE_Alvaras.pdf) |
| 5. Antes × depois | [`calcular_antes_depois.py`](calcular_antes_depois.py) + [`gerar_html.py`](gerar_html.py) → [`painel_antes_depois.html`](painel_antes_depois.html) e [`Painel_Antes_Depois_Alvaras.pdf`](Painel_Antes_Depois_Alvaras.pdf) |

**Resultado (dados sintéticos, com premissas escritas no painel):** o prazo médio cai de 51,4 para cerca de 32 dias, e os decididos em até 30 dias sobem de 2% para 48%. O balcão melhora tanto quanto o digital. A meta de 30 dias não é atingida, e o painel mostra o próximo passo para chegar lá.

## Como reproduzir

```bash
python3 gerar_dados.py            # gera o CSV e imprime a conferência
python3 calcular_antes_depois.py  # calcula os indicadores (kpis.json)
python3 gerar_html.py             # gera o painel em HTML
python3 bpmn_alvaras.py          # gera os BPMN AS-IS e TO-BE em PDF (precisa de Chrome/Chromium)
```
