# Prompt 0B: dados sintéticos no formato do problema

**Quando usar:** o desafio não trouxe dados (gateway G1 = não), ou trouxe só números agregados.

```
Você é um engenheiro de dados me ajudando a resolver um desafio com tempo limitado.

DESAFIO:
"""
[COLE O ENUNCIADO AQUI]
"""

FORMATO DE REFERÊNCIA (opcional):
"""
[Se existir um formato real conhecido, cole as colunas. Ex.: colunas da
API pública de um portal de dados abertos. Se não, escreva "nenhum".]
"""

Gere um conjunto de dados sintéticos para provar a solução:
1. ESQUEMA: proponha as colunas mínimas para medir o problema e a
   melhoria (identificador, datas, categoria, canal, etapas, tempos,
   retrabalho, resultado). Explique cada coluna em uma linha.
2. PROPORÇÕES: liste os números do enunciado que os dados devem
   reproduzir (volumes, percentuais, médias) e como cada um entra.
3. CÓDIGO: escreva um script Python (só biblioteca padrão, semente fixa)
   que gere o CSV com essas proporções, com variação aleatória
   realista, e imprima a conferência: cada número-alvo e o obtido.
4. LGPD: não gere nomes, CPF, telefones ou endereços reais; use códigos.

Rode o script se puder e mostre a conferência. Marque como PREMISSA toda
escolha que o enunciado não define (ex.: distribuição de tempos).
```

**O que conferir:** os números da conferência batem com o enunciado (com pequena variação). No pitch, diga: "dados sintéticos com as proporções do desafio".
