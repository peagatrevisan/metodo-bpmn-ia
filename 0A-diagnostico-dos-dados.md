# Prompt 0A: diagnóstico dos dados recebidos

**Quando usar:** o desafio trouxe planilha, CSV, API ou documentos (gateway G1 = sim).
**Antes de colar:** se houver dado pessoal, remova as colunas ou troque por códigos (G2). Se o arquivo for grande, cole só as colunas e umas 20 linhas e peça código para o resto (G3).

```
Você é um analista de dados me ajudando a resolver um desafio com tempo limitado.

DESAFIO:
"""
[COLE O ENUNCIADO AQUI]
"""

DADOS:
"""
[COLE AS COLUNAS E UMA AMOSTRA, OU INDIQUE O CAMINHO DO ARQUIVO SE VOCÊ
PUDER LER ARQUIVOS]
"""

Faça um diagnóstico em 6 partes:
1. INVENTÁRIO: arquivos, linhas, colunas, tipo de cada coluna e o que
   cada uma parece significar (dicionário de dados). Se forem várias
   planilhas: como se relacionam (chaves em comum, como juntar), quais
   linhas ficam sem par na junção e qual planilha responde a qual
   pergunta do desafio.
2. QUALIDADE: vazios, duplicados, datas impossíveis, valores fora do
   esperado. Para cada problema: quantas linhas e o que sugere fazer.
3. DADO PESSOAL: liste colunas com dado pessoal ou sensível (LGPD) e
   como tratar (remover, pseudonimizar, generalizar).
4. CONFERÊNCIA COM O ENUNCIADO: calcule os números que o enunciado cita
   e diga se batem com os dados. Se não baterem, mostre a diferença.
5. LINHA DE BASE: os indicadores do "antes" (os que o desafio quer
   melhorar), calculados sobre os dados.
6. DECISÕES EM ABERTO: no máximo 3 decisões que eu preciso
   tomar sobre os dados (ex.: qual número vale, o que fazer com vazios).

Se você puder executar código, faça as contas em Python e mostre o
código. Se não puder, mostre as contas passo a passo.

Regras: não invente valores; marque PREMISSA no que supor; não repita
dados pessoais na resposta.
```

**O que conferir:** refaça no papel o indicador principal da linha de base (1 minuto). Decida as questões da parte 6 e registre cada uma como premissa.
