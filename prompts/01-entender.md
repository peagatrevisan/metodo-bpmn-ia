# Prompt 1: entender o problema

**Antes de rodar:** escreva as suas hipóteses sobre a causa e cole no prompt. A IA confirma ou contesta com os números; não substitui o seu raciocínio.

```
Você é um analista de processos me ajudando a resolver um desafio com tempo limitado.

DESAFIO:
"""
[COLE O ENUNCIADO AQUI]
"""

LINHA DE BASE (do Prompt 0A ou 0B, se houver):
"""
[COLE OS NÚMEROS DO "ANTES"]
"""

MINHAS HIPÓTESES:
"""
[ESCREVA O QUE VOCÊ ACHA QUE É A CAUSA]
"""

Faça, nesta ordem, sem propor solução ainda:
0. LEITURA DO DESAFIO (o enunciado pode ser longo e vir com várias
   planilhas e textos):
   a) RESUMO em 5 linhas: quem pede, quem sofre, qual a dor, qual a meta,
      quais as restrições.
   b) INSIGHTS: de 5 a 8 achados que não estão escritos de forma
      explícita (padrões nos números, contradições entre textos e
      planilhas, públicos mais afetados, onde está o maior volume ou custo),
      cada um com o dado que o sustenta.
   c) O QUE O DESAFIO PROVAVELMENTE AVALIA: critérios implícitos no texto
      (ex.: inclusão, LGPD, decisão humana, prazo legal).
   d) ISHIKAWA (6M): para cada categoria (Método/processo; Máquina/
      sistema; Mão de obra/pessoas; Material/informação de entrada;
      Medida/indicadores; Meio/contexto e regras), liste as perguntas que
      precisam ser respondidas para achar a causa. Marque quais os dados
      já respondem (com o número) e quais ficam como hipótese.
   e) PERGUNTAS EM ABERTO: no máximo 3 perguntas para eu responder antes
      de seguir.
1. CONTA DE CAPACIDADE: compare a demanda (incluindo retrabalho,
   devoluções e reentradas) com a capacidade disponível. Mostre cada
   conta passo a passo.
2. CONSISTÊNCIA: diga se os números fecham. Se não fecharem, proponha a
   premissa mais razoável para eu adotar, com uma frase de
   justificativa.
3. CAUSA RAIZ: aplique os 5 porquês. Diga quais das minhas hipóteses os
   números sustentam e quais não. Liste também as causas independentes
   (ex.: esperas por terceiros, falta de informação ao usuário).
4. FRASE-PROBLEMA: uma frase com o problema, o número atual, a meta e a
   restrição principal.

Regras: use só os dados fornecidos; marque como PREMISSA tudo que supor;
não invente números.
```

**Como usar a leitura (parte 0):** use os insights e as perguntas do Ishikawa como roteiro: responda cada pergunta com os dados antes de seguir, e o que não tiver resposta vira premissa escrita.

**O que conferir:** refaça a conta principal no papel. Confira se a frase-problema resume o desafio antes de seguir.
