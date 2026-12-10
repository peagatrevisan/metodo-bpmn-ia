# Prompt 6: projetar um agente de IA

**Quando usar:** o desafio pede um agente ou assistente (atender o cidadão, triar pedidos, apoiar servidores), ou a solução escolhida no Passo 3 é um agente (gateway G15).

**A ideia central:** um bom agente no setor público responde **só com base em fontes oficiais**, cita de onde tirou, diz "não sei" quando a fonte não cobre e **passa para uma pessoa** quando o caso exige. É o desenho que tribunais e prefeituras já usam (ver o repertório).

```
Você é um engenheiro de IA me ajudando a projetar um agente para o
desafio abaixo, com tempo limitado.

DESAFIO:
"""
[COLE O ENUNCIADO]
"""

FONTES DISPONÍVEIS PARA O AGENTE:
"""
[LISTE: documentos, planilhas, sistemas, base de perguntas frequentes]
"""

Projete o agente em 9 partes:
1. OBJETIVO E PÚBLICO: o que o agente resolve, para quem, em qual canal,
   e o número do desafio que ele ataca.
2. CASOS DE USO: as 5 intenções mais comuns (com volume, se os dados
   tiverem) e, para cada uma, se o agente RESOLVE, ORIENTA ou ENCAMINHA.
3. FONTES (RAG): de onde vem cada resposta; como dividir os documentos
   em trechos; exigência de citar o trecho usado.
4. AÇÕES: o que o agente pode fazer além de responder (consultar status,
   abrir protocolo). Separe SÓ LEITURA de AÇÕES QUE ALTERAM DADOS; estas
   pedem confirmação do usuário e registro.
5. LIMITES: o que o agente nunca faz (decidir no lugar de quem a lei
   define, dar parecer jurídico ou médico, inventar prazo ou valor,
   expor dados de terceiros).
6. PASSAGEM PARA PESSOA: os gatilhos (confiança baixa, fora do escopo,
   reclamação, dado sensível, pedido de decisão, pedido do usuário) e o
   que a pessoa recebe (histórico e resumo, para o cidadão não repetir).
7. SEGURANÇA E LGPD: dados mínimos, o que não é guardado, como resistir
   a instruções maliciosas dentro da mensagem (prompt injection).
8. INSTRUÇÕES DO AGENTE: escreva o texto completo das instruções (papel,
   objetivo, fontes, limites, quando passar para pessoa, formato da
   resposta em linguagem simples, como citar a fonte).
9. FLUXO: desenhe o caminho da conversa em BPMN (raias: cidadão, agente,
   sistema, atendente), com os gateways de passagem para pessoa.

Regras: use só os dados e fontes do desafio; marque como PREMISSA o que
supor; não prometa automação de 100%.
```

## Como usar: duas conversas separadas

O Prompt 6 **não cria o agente sozinho**: ele devolve o projeto, e a parte mais importante é o **texto das instruções do agente**. Para ver o agente funcionando sem programar, use duas conversas com a IA.

**Conversa 1: projetar o agente.** Cole o Prompt 6 com o desafio. Guarde o texto das instruções do agente que ele devolver (parte 8), algo como: "Você é o assistente do Juizado de Serra Alta. Responda só com base nos documentos abaixo, cite o trecho, diga 'não sei' quando...".

**Conversa 2: o agente funcionando.** Abra uma **conversa nova** e cole, no começo:

1. as instruções do agente que saíram da Conversa 1;
2. os documentos que ele pode usar (o regulamento, a lista de serviços, a planilha);
3. esta frase no fim: "A partir de agora, você é esse agente. Responda às minhas próximas mensagens como responderia a um cidadão."

Depois, escreva como se fosse o cidadão ("qual o andamento do meu processo?", "vão cortar minha luz amanhã") e veja como ele responde.

**Por que conversas separadas:** o agente não pode saber do projeto, do gabarito nem das armadilhas. Assim ele se comporta como um agente de verdade diante de um cidadão.

**Para testar alucinação:** gere as perguntas com gabarito usando o [Prompt 7](07-avaliacao-e-alucinacao.md) na Conversa 1 (ou numa terceira conversa), faça essas perguntas **na Conversa 2** e compare cada resposta com o gabarito.

**Outras formas de montar o mesmo agente:**

| Forma | Como | Quando |
|---|---|---|
| Simulado no chat | As duas conversas acima | Só há uma IA de chat disponível |
| Sem código | Cole as instruções e anexe os documentos numa ferramenta de assistentes (Copilot Studio, GPT personalizado, Gem do Gemini) | Há uma dessas ferramentas no computador |
| Com código | Um script chama a API com as instruções, busca os trechos e usa ferramentas; veja a [demonstração do Juizado](../exemplo-juizado-rag/) | Há Python e um agente de código |

As instruções do agente e o teste de alucinação são os mesmos nas três formas.

**Para entender RAG e ferramentas:** veja o [guia](../docs/rag-e-ferramentas.md) e a [demonstração do Juizado](../exemplo-juizado-rag/), que mostra as peças funcionando em Python puro.

**O que conferir:** todo caso de uso tem uma fonte? Todo gatilho de passagem para pessoa tem quem receba? As instruções dizem o que fazer quando a fonte não cobre? Depois, avalie o agente com o [Prompt 7](07-avaliacao-e-alucinacao.md).
