# Prompt 2: o processo atual (AS-IS) com gargalos

**Antes de rodar:** escreva, em tópicos, como você entende que o processo acontece hoje e cole no prompt. Se o problema não for um fluxo de etapas (gateway G6 = não), use a variante no fim.

```
Com base no desafio e na análise anterior (capacidade, causa raiz e
frase-problema), desenhe o processo ATUAL (AS-IS).

ETAPAS COMO EU ENTENDO HOJE:
"""
[COLE AQUI]
"""

1. ETAPAS: em ordem, com quem executa (raia), entradas e saídas.
2. GARGALOS: marque as etapas onde se perde tempo ou há retrabalho, com o
   número do desafio que comprova cada um (G1, G2, G3...).
3. DIAGRAMA BPMN 2.0, legível, em uma página A4 paisagem: escreva um
   script Python que gere um HTML com SVG contendo: faixa de título no
   topo (título, subtítulo e "Notação BPMN 2.0"); um pool com raias
   horizontais (uma por ator, nome na vertical à esquerda); evento de
   início (círculo verde) e de fim (círculo de borda grossa); tarefas em
   retângulos arredondados; gateways em losango com X e a pergunta ao
   lado; evento de espera (relógio) onde houver fila; setas ortogonais com
   rótulos (Sim/Não e percentuais); marcadores numerados em vermelho nos
   gargalos; e, abaixo do diagrama, a lista numerada dos problemas.
   Se existir o arquivo ferramentas/bpmn_svg.py, use-o.
4. ARQUIVO: exporte asis.pdf com o navegador headless (google-chrome
   --headless --print-to-pdf). Sem navegador headless, entregue o
   asis.html para eu salvar em PDF com Ctrl+P. Sem internet nem Python,
   entregue o diagrama como lista de etapas e setas em texto.

Regras: só etapas citadas no desafio ou na minha descrição, ou necessárias para
o fluxo fazer sentido; marque PREMISSA em qualquer etapa suposta; não
proponha melhorias ainda.
```

**O que conferir:** cada etapa está na raia certa? O laço de retrabalho volta para o lugar certo (normalmente para a fila)? Compare com o enunciado e corrija o que estiver errado ou faltando.

## Variante: quando o problema não é um processo

```
O problema deste desafio não é um fluxo de etapas. Em vez de BPMN, faça:
1. JORNADA DO USUÁRIO: as etapas que a pessoa atendida vive, o que ela
   faz, sente e onde trava, em tabela.
2. ÁRVORE DO PROBLEMA: o problema central, as causas (com o número que
   comprova cada uma) e os efeitos.
3. Marque os 3 pontos de maior dor, com o número que comprova.
```
