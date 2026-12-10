# Gateways: as decisões que o método cobre

Cada gateway é uma pergunta que muda o caminho. Eles aparecem no [fluxo do método](../fluxo/fluxo-metodo.pdf) e dentro dos prompts.

| # | Pergunta | Se SIM | Se NÃO | Onde entra |
|---|---|---|---|---|
| G1 | O desafio trouxe dados (planilha, CSV, API, PDFs)? | Prompt 0A: diagnóstico dos dados | Prompt 0B: dados sintéticos no formato do problema | Passo 0 |
| G2 | Os dados têm dado pessoal (nome, CPF, endereço, saúde)? | Remover ou pseudonimizar **antes** de mandar para a IA | Seguir | Passo 0 |
| G3 | Os dados são grandes demais para colar na IA? | Mandar só o esquema (colunas) + uma amostra; calcular com código | Colar o arquivo inteiro | Passo 0 |
| G3b | Vieram várias planilhas ou muito texto? | Leitura do desafio (insights + Ishikawa) e mapa das planilhas: chaves em comum e qual responde a qual pergunta | Seguir | Passos 0 e 1 |
| G4 | Os números do enunciado batem com os dados? | Seguir | Apontar a diferença, decidir qual número vale e registrar | Passos 0 e 1 |
| G5 | Os números fecham entre si (capacidade, demanda, prazo)? | Seguir | Adotar uma premissa explícita e registrar | Passo 1 |
| G6 | O problema tem um fluxo de etapas (um processo)? | AS-IS e TO-BE em BPMN/Mermaid | Jornada do usuário ou árvore do problema, no lugar do BPMN | Passo 2 |
| G7 | O desafio já impõe a solução ("construa um chatbot")? | Pular a ideação; focar em escopo, qualidade e riscos da solução pedida | Ideação aberta com matriz impacto × esforço | Passo 3 |
| G8 | O erro dessa etapa é caro ou irreversível? | Pessoa decide (IA no máximo sugere) | Regra ou IA podem executar | Passo 3 |
| G9 | Há público com acesso limitado (sem digital, idosos, PcD)? | Canal equivalente, mesmo prazo e mesma informação | Seguir | Passos 3 e 5 |
| G10 | O notebook tem as ferramentas (Python, mmdc, internet)? | Gerar PDF e painel direto | Plano B: HTML com Mermaid via navegador; se sem internet, diagrama em texto | Passos 2 e 5 |
| G11 | Os testes da IA passaram (zero erro crítico)? | Seguir para o pitch | Ajustar critérios ou exemplos do prompt; na dúvida, mandar para pessoa | Passo 4 |
| G12 | Falta menos de 1 hora para o fim? | Congelar escopo: entregar o que funciona e listar o resto como próximo passo | Seguir construindo | Qualquer passo |
| G13 | O resultado atinge a meta do desafio? | Mostrar | Mostrar mesmo assim, com o quanto falta e o próximo passo para chegar lá | Passo 5 |
| G15 | O desafio pede um agente de IA, ou a solução escolhida é um agente? | [Prompt 6](../prompts/06-agente-de-ia.md): fontes, limites, passagem para pessoa, instruções | Seguir com o protótipo simples | Passos 3 e 4 |
| G16 | O desafio pede para testar a IA, medir alucinação ou dar garantias? | [Prompt 7](../prompts/07-avaliacao-e-alucinacao.md): conjunto de teste, métricas e critérios de liberação | Testes do Prompt 4 bastam | Passo 4, antes do pitch |
| G14 | A entrega exigida inclui repositório, vídeo ou documento? | Reservar tempo para isso antes do pitch | Só pitch | Início e Passo 5 |

## Lacunas que o método evita

- **Confiar na conta da IA.** Toda conta principal é refeita no papel (1 minuto).
- **Número perfeito demais.** Premissas sempre escritas; resultado que não atinge a meta é mostrado com o próximo passo.
- **Dado pessoal na IA.** G2 vem antes de qualquer análise.
- **Ferramenta que não existe no notebook.** G10 tem plano B em HTML.
- **Esquecer a entrega formal.** G14 é checado no início.
- **Desafio que não é de processo.** O tipo do desafio é identificado na leitura; ver [tipos de desafio](tipos-de-desafio.md).
- **Dizer que a IA "não alucina" sem prova.** G16 leva a um conjunto de teste com números.
