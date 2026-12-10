# Método BPMN + IA para resolver problemas de processo

Um roteiro de prompts para resolver problemas de processo com IA, em pouco tempo, partindo do processo (AS-IS e TO-BE), com dados reais ou sintéticos, e chegando a um protótipo testado e a um pitch com números.

O método foi pensado para desafios de serviço público e de operação, como prazos que estouram, filas, retrabalho e cidadão sem informação, mas os prompts são genéricos e servem para qualquer enunciado.

## Princípio: a IA calcula, você decide

A IA gera contas, perguntas e opções; **você confere e decide**. As contas principais são refeitas à mão, toda suposição fica escrita como premissa e cada decisão é registrada, para o caminho até a solução ficar visível.

## O fluxo

```mermaid
flowchart TB
  S(["Desafio entregue"]) --> G14["G14: checar entrega exigida<br/>(pitch, repositório, vídeo)"]
  G14 --> M["Meta-prompt:<br/>leitura do desafio, insights, Ishikawa"]
  M --> G1{"G1: vieram dados?"}
  G1 -->|Sim| G2{"G2: dado pessoal?"}
  G2 -->|Sim| AN["Remover ou pseudonimizar<br/>antes da IA"]
  G2 -->|Não| G3{"G3: grandes ou<br/>várias planilhas?"}
  AN --> G3
  G3 -->|Sim| AM["Esquema + amostra + código;<br/>mapa das chaves entre planilhas"]
  G3 -->|Não| P0A["Prompt 0A: diagnóstico"]
  AM --> P0A
  G1 -->|Não| P0B["Prompt 0B: dados sintéticos"]
  P0A --> G4{"G4: enunciado bate<br/>com os dados?"}
  G4 -->|Não| D4["Decidir qual número vale<br/>e registrar"]
  G4 -->|Sim| P1
  D4 --> P1
  P0B --> P1["Prompt 1: entender<br/>(capacidade, causa raiz, frase-problema)"]
  P1 --> G5{"G5: números fecham?"}
  G5 -->|Não| D5["Adotar premissa explícita<br/>e registrar"]
  G5 -->|Sim| G6
  D5 --> G6{"G6: é um processo?"}
  G6 -->|Sim| P2["Prompt 2: AS-IS + gargalos"]
  G6 -->|Não| P2B["Jornada do usuário /<br/>árvore do problema"]
  P2 --> G7{"G7: solução imposta?"}
  P2B --> G7
  G7 -->|Sim| P3B["Escopo, qualidade e riscos<br/>da solução pedida"]
  G7 -->|Não| P3["Prompt 3: minhas ideias + IA<br/>matriz impacto × esforço"]
  P3 --> ESC["Escolher a opção<br/>pelo critério"]
  P3B --> TB
  ESC --> TB["TO-BE: REGRA, IA ou PESSOA<br/>(G8: erro caro → pessoa)<br/>(G9: canal equivalente)"]
  TB --> G15{"G15: a solução<br/>é um agente?"}
  G15 -->|Sim| P6["Prompt 6: agente de IA<br/>(fontes, limites, passagem para pessoa)"]
  G15 -->|Não| P4["Prompt 4: IA da solução + testes"]
  P6 --> P4
  P4 --> G11{"G11: zero erro crítico?"}
  G11 -->|Não| AJ["Ajustar critérios/exemplos;<br/>na dúvida, pessoa"]
  AJ --> P4
  G11 -->|Sim| G16{"G16: pede avaliar a IA<br/>ou alucinação?"}
  G16 -->|Sim| P7["Prompt 7: avaliação<br/>e alucinação"]
  G16 -->|Não| P5["Prompt 5: antes × depois,<br/>painel e pitch"]
  P7 --> P5
  P5 --> G13{"G13: atingiu a meta?"}
  G13 -->|Sim| F(["Pitch"])
  G13 -->|Não| NX["Mostrar quanto falta<br/>+ próximo passo"]
  NX --> F
  T{{"G12: falta menos de 1h?<br/>Congelar escopo"}}
  G10{{"G10: sem mmdc/Python?<br/>HTML no navegador"}}
  classDef gw fill:#FFF3D6,stroke:#B7791F,color:#000;
  classDef decisao fill:#E3F1E3,stroke:#2E7D32,stroke-width:2px,color:#000;
  classDef prompt fill:#E3ECFA,stroke:#1F4E9A,color:#000;
  class G1,G2,G3,G4,G5,G6,G7,G11,G13,G15,G16 gw;
  class D4,D5,ESC decisao;
  class M,P0A,P0B,P1,P2,P3,P4,P5,P6,P7 prompt;
```

[Abrir o fluxo em PDF](fluxo/fluxo-metodo.pdf) · [Fonte em Mermaid](fluxo/fluxo-metodo.mmd) · [Todos os gateways explicados](docs/gateways.md)

## Como usar em 5 minutos

1. **Rode o [meta-prompt](prompts/00-meta-prompt.md)** com o enunciado. Ele faz a leitura do desafio (resumo, insights e perguntas do Ishikawa) e gera os prompts dos passos já preenchidos.
2. **Veja o tipo de desafio** (processo, dados, agente de IA, avaliação de IA): o [mapa de tipos](docs/tipos-de-desafio.md) diz o que muda em cada passo.
3. **Revise os prompts gerados** (30 segundos cada). Se algo vier confuso, use os prompts fixos abaixo.
4. **Siga os passos,** registrando cada decisão e premissa.

## Os prompts

| Passo | Prompt | Entrega |
|---|---|---|
| Meta | [00-meta-prompt](prompts/00-meta-prompt.md) | Leitura do desafio + prompts preenchidos |
| 0A | [Diagnóstico dos dados](prompts/0A-diagnostico-dos-dados.md) | Qualidade, dado pessoal, linha de base, mapa das planilhas |
| 0B | [Dados sintéticos](prompts/0B-dados-sinteticos.md) | CSV no formato do problema, com as proporções do enunciado |
| 1 | [Entender](prompts/01-entender.md) | Insights, Ishikawa, capacidade, causa raiz, frase-problema |
| 2 | [Processo atual](prompts/02-processo-atual.md) | AS-IS em BPMN 2.0 (A4, raias, gargalos numerados), em PDF |
| 3 | [Solução e TO-BE](prompts/03-solucao-to-be.md) | Opções por gargalo; TO-BE em BPMN 2.0 com selo de regra, IA ou pessoa |
| 4 | [Protótipo e testes](prompts/04-prototipo-e-testes.md) | Instruções da IA da solução + casos de teste |
| 5 | [Números e pitch](prompts/05-numeros-e-pitch.md) | Antes × depois, painel HTML, roteiro de pitch |
| 6 | [Agente de IA](prompts/06-agente-de-ia.md) | Se o desafio pedir um agente: fontes, limites, passagem para pessoa, instruções, e [como testar o agente em duas conversas](prompts/06-agente-de-ia.md#como-usar-duas-conversas-separadas) |
| 7 | [Avaliação e alucinação](prompts/07-avaliacao-e-alucinacao.md) | Se o desafio pedir garantias: conjunto de teste, métricas, critérios de liberação |

Todos os prompts seguem a mesma estrutura: papel, contexto, tarefa, critérios, formato de saída e restrições (usar só os dados, marcar premissas, não inventar números).

**Prefere escrever com as suas palavras?** Veja [prompt em linguagem natural](docs/prompt-em-linguagem-natural.md): as 6 partes que todo prompt precisa ter e os passos do método escritos de forma natural.

## Exemplos

[Alvarás de Vale Azul](exemplo-alvaras/): um caso fictício resolvido com o método, com dados sintéticos, BPMN AS-IS e TO-BE e painel antes × depois.

[Agente do Juizado de Serra Alta](exemplo-juizado-rag/): um agente de atendimento em Python puro com RAG (busca em documentos), ferramenta de consulta (o papel do MCP), passagem para pessoa e testes de busca, ferramenta e segurança. Ver também o [guia de RAG e ferramentas](docs/rag-e-ferramentas.md).

## Estrutura

```
prompts/          meta-prompt e prompts dos passos 0 a 7
ferramentas/      gerador de BPMN 2.0 em HTML/SVG -> PDF
docs/             gateways, tipos de desafio, RAG e ferramentas, prompts em linguagem natural
fluxo/            fluxo do método (Mermaid + PDF)
exemplo-alvaras/  caso fictício resolvido de ponta a ponta
exemplo-juizado-rag/  agente com RAG, ferramenta e testes
```

## Ferramentas

[`ferramentas/bpmn_svg.py`](ferramentas/bpmn_svg.py) desenha BPMN 2.0 legível (pool, raias, eventos, tarefas, gateways, marcadores numerados) em HTML/SVG, numa página A4 paisagem; o Chrome ou o Chromium em modo headless exporta em PDF. Só usa a biblioteca padrão do Python. Sem navegador headless, o HTML abre em qualquer navegador e é salvo em PDF com Ctrl+P. O fluxo do método usa Mermaid, que o GitHub desenha direto na página.

## Licença

[MIT](LICENSE)
