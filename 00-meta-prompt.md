# Meta-prompt: gera os prompts do dia a partir do desafio

Use no começo do desafio. A IA lê o desafio e devolve os prompts dos passos já preenchidos. **Revise cada um antes de usar** (30 segundos): a IA pode esquecer um dado ou inventar uma restrição. Se o resultado vier confuso, use os prompts fixos desta pasta.

```
Você é especialista em engenharia de prompts e em análise de processos.
Vou resolver um desafio de processo com tempo limitado. A IA vai me
APOIAR: gerar contas, opções e rascunhos para eu conferir. As decisões
são minhas.

DESAFIO:
"""
[COLE O ENUNCIADO COMPLETO AQUI]
"""

DADOS RECEBIDOS:
"""
[COLE AQUI: nomes dos arquivos e as colunas de cada um, ou escreva
"nenhum dado foi fornecido"]
"""

ENTREGA EXIGIDA: [ex.: pitch de 5 min; repositório; vídeo; "não informado"]
TEMPO TOTAL: [ex.: 8h às 19h, sprints ao longo do dia]
FERRAMENTAS NO COMPUTADOR: [ex.: Python, navegador, internet; "não sei"]

PRIMEIRO, faça a LEITURA DO DESAFIO (o texto pode ser longo e vir com
várias planilhas):
- RESUMO em 5 linhas: quem pede, quem sofre, qual a dor, a meta, as
  restrições.
- INSIGHTS: de 5 a 8 achados não explícitos (padrões, contradições entre
  textos e planilhas, públicos mais afetados, onde está o maior volume ou
  custo), cada um com o dado que o sustenta.
- O QUE O DESAFIO PROVAVELMENTE AVALIA: critérios implícitos no texto.
- ISHIKAWA (6M): perguntas por categoria (Método, Máquina/sistema, Mão de
  obra, Material/informação, Medida, Meio/regras), marcando quais os
  dados já respondem e quais ficam como hipótese.
- Se vieram várias planilhas: como elas se relacionam (chaves em comum)
  e qual responde a qual pergunta.

DEPOIS, responda em 7 linhas:
a) O desafio trouxe dados? (decide entre o Prompt 0A e o 0B)
b) Há dado pessoal nos dados? (se sim, o 0A começa removendo)
c) O problema é um fluxo de etapas? (se não, o Passo 2 usa jornada do
   usuário em vez de BPMN)
d) O desafio já impõe uma solução? (se sim, o Passo 3 foca em escopo e
   qualidade, não em ideação)
e) Qual etapa tem erro caro ou irreversível? (ali, a pessoa decide)
f) Que tipo de desafio é: processo, dados, agente de IA, avaliação de IA,
   governança ou experiência do cidadão? Pode ser mais de um.
g) O desafio pede um agente ou pede para testar a IA (alucinação,
   confiabilidade)? Se sim, inclua os prompts 6 e/ou 7.

Depois, crie os prompts abaixo, já preenchidos com os dados deste desafio:

0. DADOS: diagnóstico dos dados recebidos (qualidade, colunas, dado
   pessoal, números que batem ou não com o enunciado) OU geração de dados
   sintéticos no formato do problema, com as proporções do enunciado.
1. ENTENDER: conta de capacidade (com retrabalho), consistência dos
   números (se não fecharem, propor a premissa mais razoável), causa raiz
   (5 porquês + causas independentes) e frase-problema.
2. PROCESSO ATUAL: AS-IS em BPMN 2.0 legível (pool com raias
   horizontais, eventos, tarefas, gateways com X, setas ortogonais,
   gargalos com marcadores numerados e lista de problemas abaixo), numa
   página A4 paisagem, gerado em HTML/SVG e exportado em PDF. Se não for
   processo, jornada do usuário.
3. SOLUÇÃO: minhas ideias [deixar campo para colar] + ideias da IA,
   comparadas por gargalo, impacto, esforço hoje e restrições; solução
   mínima; TO-BE no mesmo formato BPMN, com selo REGRA, IA ou PESSOA em
   cada tarefa pelo custo do erro e lista de ganhos abaixo.
4. PROTÓTIPO: o prompt da IA da solução, casos de teste com resposta
   conhecida (incluindo um caso fora do escopo, um com dado pessoal e uma
   tentativa de prompt injection) e a métrica de erro crítico.
5. NÚMEROS E PITCH: antes x depois calculado sobre os dados, com
   premissas escritas; painel em HTML; roteiro de pitch no tempo exigido.
6. AGENTE DE IA (se aplicável): objetivo e público, casos de uso com
   volume, fontes com citação, ações (só leitura x alteram dados),
   limites, gatilhos de passagem para pessoa, segurança e LGPD, as
   instruções completas do agente e o fluxo da conversa em BPMN.
7. AVALIAÇÃO E ALUCINAÇÃO (se aplicável): 20 a 30 perguntas com gabarito
   (respondíveis, parciais, sem resposta na fonte, ambíguas, com dado
   pessoal, adversariais), execução 3 vezes, classificação dos erros
   (alucinação, infidelidade, citação falsa, fora do escopo, recusa
   indevida, vazamento, injeção, inconsistência), métricas, critérios de
   liberação e monitoramento.

Estrutura de cada prompt: PAPEL, CONTEXTO, TAREFA, CRITÉRIOS, FORMATO DE
SAÍDA, RESTRIÇÕES. Em todos: use só os dados fornecidos; marque como
PREMISSA tudo que supor; não invente números; mostre as contas.

Entregue a leitura do desafio, as 7 respostas (a-g) e os prompts
numerados, prontos para copiar.
```
