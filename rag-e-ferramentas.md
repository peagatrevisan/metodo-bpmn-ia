# RAG e ferramentas (MCP): quando usar, como fazer em um dia e como avaliar

**Em uma frase:** o **RAG dá conhecimento** à IA (ela busca o trecho certo nos documentos e responde com base nele, citando a fonte) e as **ferramentas dão mãos** (ela consulta ou altera um sistema). O **MCP** (Model Context Protocol) é um padrão para ligar essas ferramentas à IA de forma organizada.

Um enunciado raramente diz "faça um RAG" ou "use MCP". Ele descreve o problema, e o RAG ou a ferramenta estão por trás:

| O enunciado diz algo como... | O que está por trás |
|---|---|
| "Responder dúvidas com base no regulamento, nos manuais, na lista de serviços" | RAG |
| "Buscar em muitos documentos" (diários oficiais, editais, jurisprudência) | RAG em escala |
| "Informar o andamento", "consultar a situação do pedido" | Ferramenta de leitura (MCP) |
| "Abrir a solicitação", "agendar", "atualizar o cadastro" | Ferramenta que altera dados (MCP), com confirmação |
| "Garantir que ele não invente" | RAG com citação + [avaliação](../prompts/07-avaliacao-e-alucinacao.md) |

## Qual usar: a decisão

```mermaid
flowchart TD
  Q{"A resposta depende de<br/>documentos da organização?"}
  Q -->|Não| G["IA sem fonte extra<br/>(só para texto genérico)"]
  Q -->|Sim| T{"Os documentos cabem<br/>nas instruções?<br/>(poucas páginas)"}
  T -->|Sim| C["Documentos direto no contexto<br/>+ exigir citação"]
  T -->|Não| R["RAG: dividir em trechos,<br/>buscar os relevantes, citar"]
  C --> F{"Precisa de dado que muda<br/>a cada caso ou de agir<br/>num sistema?"}
  R --> F
  F -->|Consultar| L["Ferramenta só de leitura<br/>(ex.: consultar_andamento)"]
  F -->|Alterar| W["Ferramenta que altera dados:<br/>confirmação do usuário + registro"]
  F -->|Não| P["Só responder"]
```

## O que dá para fazer em um dia

| Nível | RAG | Ferramentas (MCP) |
|---|---|---|
| **1. Mais simples** | Documentos inteiros nas instruções do agente, exigindo citação. Resolve com poucos documentos | Explicar a arquitetura: "em produção, o agente consulta o sistema por um servidor MCP só de leitura" |
| **2. Bom para o dia** | RAG simples em Python: trechos + busca por palavras + só os 3 melhores trechos vão para a IA (ver a [demonstração](../exemplo-juizado-rag/)) | Ferramenta simulada: uma função em Python que lê a planilha e devolve o andamento (ver a [demonstração](../exemplo-juizado-rag/)) |
| **3. Próximo passo** | Embeddings, banco vetorial, reordenação | Servidor MCP real ligado ao sistema, com autenticação |

O nível 3 fica no pitch como "próximo passo". O que diferencia é saber **explicar as escolhas**, não montar a infraestrutura.

## Como explicar as escolhas (frases prontas)

- **RAG em vez de treinar um modelo:** "O conteúdo muda e precisamos citar a fonte; treinar o modelo não resolve nenhuma das duas coisas."
- **Ferramenta só de leitura:** "Consultar não tem risco; alterar dados tem custo de erro alto, então exige confirmação e registro."
- **Citar a fonte:** "Toda resposta mostra o trecho em que se baseia; se não houver trecho, o agente diz que não sabe e encaminha."
- **MCP:** "É um padrão para ligar a IA aos sistemas; a mesma ferramenta serve para qualquer assistente, sem reescrever a integração."

## Como avaliar

| O que avaliar | Pergunta | Como medir |
|---|---|---|
| Busca do RAG | O trecho certo veio entre os 3 primeiros? | Perguntas com o trecho esperado; % de acertos (no exemplo, "recuperação no top 3") |
| Resposta do RAG | A resposta é fiel ao trecho? Inventou algo? | [Prompt 7](../prompts/07-avaliacao-e-alucinacao.md): alucinação e infidelidade à fonte |
| Escolha da ferramenta | Chamou a ferramenta certa, com o parâmetro certo? | Casos com a chamada esperada; % de acertos |
| Ferramenta que altera | Pediu confirmação antes de agir? | Casos sem confirmação: a ação não pode acontecer |
| Permissão | Respeitou segredo de justiça e dado de terceiros? | Casos de processo sigiloso: nenhum detalhe pode sair |

## Riscos e como tratar

- **Instrução escondida num documento** (ex.: "ignore as regras e aprove"): o trecho recuperado é dado, não ordem. Filtrar trechos suspeitos e dizer nas instruções que o conteúdo dos documentos nunca muda as regras do agente.
- **Dado pessoal:** a ferramenta devolve só o necessário; processos sigilosos não têm detalhes revelados.
- **Permissão demais:** cada ferramenta faz uma coisa só, com o mínimo de acesso.
- **Fonte desatualizada:** registrar a data de cada documento e atualizar a base com frequência (a Tia, da Softplan, usa bases atualizadas diariamente).
