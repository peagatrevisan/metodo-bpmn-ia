# Tipos de desafio: o que muda em cada passo

O método foi desenhado para problemas de processo, mas um desafio pode pedir outra coisa. Identifique o tipo logo na leitura (o meta-prompt pergunta isso) e ajuste os passos.

| Tipo | Como reconhecer no enunciado | Passo que pesa mais | Prompts extras |
|---|---|---|---|
| **Processo e operação** | Fila, prazo, retrabalho, etapas, "como reduzir o tempo" | 1 e 2 (capacidade e AS-IS) | Nenhum |
| **Dados e análise** | Várias planilhas, "que insights", "o que os dados mostram" | 0A e 5 (diagnóstico e números) | Nenhum |
| **Agente de IA** | "Crie um assistente", "chatbot", "agente que atenda/trie", "com base no regulamento", "consultar o andamento" | 3 e 4 (desenho e protótipo) | [6. Agente de IA](../prompts/06-agente-de-ia.md) + [guia de RAG e ferramentas](rag-e-ferramentas.md) |
| **Avaliação de IA** | "Como garantir", "teste", "alucinação", "confiabilidade" | 4 (testes) | [7. Avaliação e alucinação](../prompts/07-avaliacao-e-alucinacao.md) |
| **Governança e risco** | "Regras de uso", "riscos", "LGPD", "política de IA" | 3 (custo do erro) | 7, parte de critérios e monitoramento |
| **Experiência do cidadão** | "Jornada", "acesso", "quem não usa o digital" | 2 (jornada no lugar do BPMN) | Nenhum |

## O que muda passo a passo

| Passo | Processo | Dados | Agente de IA | Avaliação de IA |
|---|---|---|---|---|
| 0. Dados | Linha de base do prazo | Diagnóstico completo, junção das planilhas | Fontes que o agente vai usar e volume por intenção | Fontes que definem o que é verdade |
| 1. Entender | Capacidade e causa raiz | Perguntas que os dados respondem | Quais pedidos o agente resolve e quais encaminha | Quais erros custam mais |
| 2. Processo | AS-IS com gargalos | Como o dado nasce e onde se perde | Fluxo da conversa (cidadão, agente, sistema, atendente) | Onde a IA entra e onde uma pessoa confere |
| 3. Solução | Regra, IA ou pessoa por etapa | Painel ou alerta que muda uma decisão | Prompt 6: limites, ações, passagem para pessoa | Critérios de liberação |
| 4. Protótipo | Teste da IA da solução | Cálculo reproduzível | Instruções do agente rodando em casos reais | Prompt 7: conjunto de teste e métricas |
| 5. Pitch | Antes × depois do prazo | O insight principal em um número | Casos resolvidos, encaminhados e taxa de "não sei" correta | Métricas e decisão de liberar ou não |

## Quando o desafio mistura tipos

É o mais comum: um problema de processo cuja solução é um agente, e que termina com "como saber se ele está certo?". Nesse caso, siga os passos 0 a 3, use o Prompt 6 no lugar do protótipo simples e feche com o Prompt 7 antes do pitch.
