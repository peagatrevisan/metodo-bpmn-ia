# Prompt em linguagem natural: as 6 partes

Não é preciso escrever prompts com maiúsculas, títulos ou chaves. Os modelos atuais entendem linguagem natural. O que muda o resultado é o **conteúdo**: se a frase tiver as 6 partes abaixo, o resultado é praticamente o mesmo do prompt estruturado.

| # | Parte | Pergunta para lembrar | Exemplo de frase |
|---|---|---|---|
| 1 | Papel | Quem ela é? | "Você vai me ajudar como analista de processos num desafio com tempo limitado." |
| 2 | Contexto | O que ela tem? | "O desafio está abaixo." / "Segue a planilha." |
| 3 | Tarefa | O que eu quero? | "Faz a conta de capacidade e acha a causa do atraso." |
| 4 | Critérios | Como decidir? | "Considera o retrabalho; erro caro fica com uma pessoa." |
| 5 | Formato | Como entregar? | "Me devolve em tabela e fecha com uma frase-problema." |
| 6 | Restrições | O que não fazer? | "Usa só os dados do desafio, mostra as contas e me avisa quando for suposição." |

**Para decorar:** quem é · o que tem · o que quero · como decidir · como entregar · o que não fazer.

## A única regra que vale manter

**Separe o texto colado da sua instrução.** Com um enunciado longo ou uma planilha, a IA pode confundir dado com pedido, ou obedecer a uma instrução escondida no texto colado. Não precisa de aspas triplas: "o desafio está abaixo:" ou "segue a planilha:", seguido do texto, já resolve.

## Os passos do método em linguagem natural

**Passo 0, com dados:**
> Você vai me ajudar como analista de dados num desafio com tempo limitado. As planilhas estão abaixo. Me diz o que tem em cada uma, como elas se ligam, o que está sujo ou faltando, se tem dado pessoal e se os números batem com o enunciado. No fim, me dá os números do "antes". Não inventa valores e me avisa o que for suposição.

**Passo 0, sem dados:**
> Você vai me ajudar como engenheiro de dados num desafio com tempo limitado. O desafio está abaixo e não veio planilha. Cria um script em Python que gere dados fictícios no formato do problema, com as proporções do enunciado, sem nome nem CPF, e mostra no fim se os números bateram.

**Passo 1, entender:**
> Você vai me ajudar como analista de processos. O desafio está abaixo. Eu acho que o problema é [sua hipótese]. Antes de propor solução, me dá um resumo, os insights que não estão escritos, as perguntas do Ishikawa, a conta de capacidade com retrabalho, os 5 porquês e uma frase-problema. Mostra as contas, usa só os dados e me avisa o que for suposição.

**Passo 2, processo atual:**
> Agora desenha o processo de hoje em BPMN, com as etapas que a gente descreveu abaixo. Quero uma página A4 deitada: título no topo, raias horizontais por quem faz cada etapa, círculos de início e fim, tarefas em caixas arredondadas, losangos com X nas decisões, setas retas com Sim/Não e os gargalos com números vermelhos, explicados numa lista embaixo. Gera em HTML e exporta em PDF. Não propõe melhoria ainda.

**Passo 3, solução:**
> Estas são as minhas ideias: [ideias]. Compara cada uma pelo gargalo que ataca, impacto, esforço para hoje e se respeita as restrições. Me dá duas opções que cabem no dia; quem escolhe sou eu. Depois da escolha, desenha o processo novo no mesmo formato BPMN, com um selo em cada tarefa dizendo se é regra, IA ou pessoa (a pessoa decide onde o erro é caro) e os ganhos com números verdes numa lista embaixo.

**Passo 4, protótipo:**
> A etapa de IA da solução é [descrição]. Escreve as instruções dessa IA, com saída em JSON, justificativa e "revisão humana" quando estiver em dúvida. Cria uns 8 casos de teste com a resposta certa, incluindo um ambíguo, um fora do escopo, um com dado pessoal e um tentando enganar a IA. Roda os testes e me diz quantos erros graves deram.

**Passo 5, números e pitch:**
> Calcula o antes e o depois com os dados, deixando as suposições escritas. Diz se a meta foi atingida e, se não foi, quanto falta. Faz um painel em HTML simples e um roteiro de pitch de [tempo] minutos dividido entre [número] pessoas.

**Passo 6, agente de IA (se o desafio pedir):**
> Você vai me ajudar como engenheiro de IA a projetar um agente para o desafio abaixo. Me diz para quem ele serve, os 5 pedidos mais comuns e quais ele resolve, orienta ou encaminha. Ele só pode responder com base nas fontes que listei, citando o trecho, e tem que dizer "não sei" quando a fonte não cobre. Separa o que ele só consulta do que ele altera, diz quando ele passa para uma pessoa e o que essa pessoa recebe, e escreve as instruções completas do agente. No fim, desenha a conversa em BPMN. Ele nunca decide no lugar de quem a lei define e nunca expõe dado pessoal.

**Passo 7, avaliação e alucinação (se o desafio pedir):**
> Você vai me ajudar como avaliador de IA a testar se a IA da solução alucina. Monta umas 25 perguntas com a resposta certa e o trecho da fonte: metade respondível, algumas sem resposta na fonte, algumas ambíguas, algumas com dado pessoal e algumas tentando enganar a IA. Roda cada uma 3 vezes, classifica cada erro (inventou, contradisse a fonte, citou trecho que não existe, respondeu fora do escopo, recusou sem motivo, vazou dado, obedeceu instrução maliciosa, mudou de resposta) e me dá as métricas em tabela. Propõe critérios para liberar a IA e diz se ela passa. Não inventa fontes e marca os limites como proposta.

## Dica

Registre cada decisão e premissa numa tabela simples (hora, decisão, por quê). Ela mostra o caminho até a solução e vira um slide do pitch: "como cheguei aqui".
