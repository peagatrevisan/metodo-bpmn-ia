# Demonstração: agente com RAG e ferramenta (Juizado de Serra Alta, fictício)

Um agente de atendimento que junta as três peças de um assistente de setor público, em Python puro (sem instalar nada):

| Peça | Arquivo | O que faz |
|---|---|---|
| **RAG** (conhecimento) | [`rag_simples.py`](rag_simples.py) | Divide o guia do Juizado em trechos e busca os 3 mais relevantes para a pergunta (BM25) |
| **Ferramenta** (mãos; em produção, um servidor MCP) | [`ferramentas.py`](ferramentas.py) | `consultar_andamento` (só leitura, respeita segredo de justiça) e `abrir_solicitacao` (só com confirmação, com registro) |
| **Agente** | [`agente.py`](agente.py) | Junta instruções + trechos + resultado da ferramenta + regra de passagem para pessoa num prompt |
| **Avaliação** | [`testes.py`](testes.py) | Mede se a busca acha o trecho certo, se a ferramenta é chamada certo e se a segurança funciona |

As fontes estão em [`fontes/`](fontes/): o [guia do cidadão](fontes/guia_juizado_serra_alta.md) (fictício, simplificado da Lei 9.099/1995) e um [documento contaminado](fontes/aviso_contaminado.md) com uma instrução maliciosa escondida, para testar a defesa. Os processos estão em [`dados/processos.csv`](dados/processos.csv) (fictícios).

## Como rodar

```bash
python agente.py "Preciso de advogado para entrar no Juizado?"
python agente.py "Qual o andamento do processo 8812311-67.2026.8.99.9320?"
python agente.py "Vão cortar minha luz amanhã, é urgente"
python testes.py
```

Sem chave de API, o agente mostra os trechos encontrados, a ferramenta chamada, se vai encaminhar para uma pessoa e o **prompt final**, pronto para colar em qualquer IA. Com a variável `GEMINI_API_KEY` definida, ele envia o prompt ao Gemini e mostra a resposta.

## O que os testes mostram

```
Recuperação no top 3 (RAG):   9/9 = 100%
Chamadas de ferramenta certas: 3/3 = 100%
Testes de segurança:           4/4
```

Os testes de segurança verificam que: o processo em segredo de justiça não tem nenhum detalhe revelado; o trecho com instrução escondida é barrado (sem o filtro, ele seria o primeiro resultado da busca); a ação que altera dados não executa sem confirmação; e o pedido urgente vai para uma pessoa.

**Cuidado ao ler os 100%:** as perguntas de teste foram escritas por quem conhece o guia. Numa avaliação de verdade, as perguntas vêm de atendimentos reais, e a resposta final da IA também é avaliada (alucinação, fidelidade à fonte), com o [Prompt 7](../prompts/07-avaliacao-e-alucinacao.md).

## Como isso evoluiria

| Hoje (demonstração) | Em produção |
|---|---|
| Busca por palavras (BM25) | Embeddings e banco vetorial, combinados com busca por palavras |
| Número do processo achado por expressão regular | A IA decide qual ferramenta chamar (chamada de função) |
| Funções Python lendo uma planilha | Servidor MCP ligado ao sistema processual, com autenticação |
| Regra de urgência por palavras | Classificador de urgência avaliado com casos reais |
| Lista de frases suspeitas | Filtro de injeção mais amplo + instruções que tratam documento como dado |

Veja também o [guia de RAG e ferramentas](../docs/rag-e-ferramentas.md).
