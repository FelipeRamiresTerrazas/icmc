# 01. Origem e escopo: escala de motoristas com demanda incerta

Criada em 2026-12-06 para preparar uma conversa com a linha de Pesquisa Operacional do MECAI em janeiro de 2027. Nota **pública**: sem nome da empresa, de pessoas, clientes, unidades, sistemas ou tabelas; volumes só em ordem de grandeza; nenhum custo, salário, valor de hora extra ou número de motoristas. Tudo aqui é plano, não resultado.

## Origem

A ideia vem de duas notas internas do repositório, das quais só as ideias foram aproveitadas: a ideia de previsão probabilística e escala na lista de ideias de projeto e a opção de artigo sobre escala de motoristas na nota interna sobre o tema, ambas do projeto 1. Lá ela aparecia como extensão ou terceiro artigo; aqui vira uma ideia de tese própria, da linha de Pesquisa Operacional.

## Problema

- Operações de pátio logístico movimentam carretas com motoristas de caminhões de manobra, em dezenas de unidades, em geral em três turnos de 8 horas.
- A demanda de cada unidade, dia e turno (número de movimentos) é incerta, mas pode ser prevista com intervalos a partir de alguns anos de histórico.
- As decisões de equipe têm prazos diferentes, e cada ação tem custo, limite e prazo mínimo de decisão:
  - contratar: semanas de antecedência;
  - escala-padrão por dia da semana e turno: fixada toda semana;
  - perto do dia: remanejar motoristas entre turnos, pedir horas extras (com teto por motorista), chamar sobreaviso ou temporários.
- **Prática comum no setor:** motoristas necessários = teto(movimentos previstos × (1 + folga) / (produtividade × horas do turno)), com folga fixa, mínimo por turno, ações de curto prazo na ordem do custo e mudança fixa da escala quando um turno fica curto em duas de três semanas.
- **Limites da regra:** a folga não depende da incerteza da previsão nem do custo relativo de faltar e de sobrar motorista; os prazos são decididos separadamente; a previsão costuma ser avaliada por erro percentual, que não mede o custo da decisão.

**Pergunta central:** quanto se ganha ao trocar essa regra por uma decisão ótima sob incerteza?

## Formulação planejada

Programa inteiro estocástico de dois estágios (Birge e Louveaux, 2011), depois multiestágio em horizonte rolante.

- **Primeiro estágio (antes da demanda):** escala-padrão inteira por unidade, dia da semana e turno; contratações. Restrições: mínimo por turno, número de tratores disponíveis, turnos por motorista na semana, janelas de 8 horas.
- **Segundo estágio (por cenário de demanda e produtividade):** remanejamento entre turnos, horas extras com teto por motorista, sobreaviso ou temporários e movimentos não atendidos com penalidade.
- **Cenários:** previsão probabilística (quantis ou trajetórias simuladas), com a produtividade (movimentos por hora paga) também incerta.
- **Comparações:**
  - a regra com folga fixa;
  - o problema do jornaleiro por turno (quantil ótimo = custo de faltar / (custo de faltar + custo de sobrar));
  - uma versão robusta com conjunto de incerteza de orçamento (Bertsimas e Sim, 2004).
- **Ponte com dimensionamento de lotes:** planejamento de capacidade multiperíodo com custos fixos de decisão (contratar, mudar a escala) e recurso limitado (hora extra), estrutura próxima do dimensionamento de lotes capacitado; explorar reformulações e desigualdades válidas dessa literatura (Pochet e Wolsey, 2006).
- **Extensão opcional (ponte com o projeto 1):** restrição ou custo sobre a intensidade de trabalho (movimentos por motorista-hora acima do usual da unidade, horas extras em dias seguidos), motivada pela relação entre jornadas longas e lesões (Dembe et al., 2005).

## Perguntas de pesquisa

1. Qual o valor da solução estocástica (VSS) e o custo da robustez em relação à regra com folga fixa?
2. Quanto a calibração da previsão muda o custo da decisão? Avaliar a previsão pela decisão (Elmachtoub e Grigas, 2022), além de escores próprios como a perda quantílica e o CRPS (Gneiting e Raftery, 2007).
3. Que método de solução escala para dezenas de unidades no tempo de uma rotina diária: programação inteira mista por unidade, aproximação por média amostral, decomposição de Benders, *progressive hedging* ou heurística?

## Dados e avaliação

- Histórico de movimentos por unidade, dia e turno (alguns anos).
- Horas pagas e escalas da folha de pagamento, agregadas por unidade e turno, sem dados pessoais.
- Previsões probabilísticas geradas de forma reprodutível, com validação temporal.
- **Backtest de decisão em horizonte rolante:** em cada data, planejar só com a previsão disponível naquele momento e medir, com a demanda realizada, custo total, movimentos não atendidos, participação das horas extras e estabilidade da escala. Custos como parâmetros, com análise de sensibilidade.
- Uso dos dados sujeito a autorização da empresa (a de 2026-11-15 foi para o projeto 1).

## Cronograma

Plano de 24 meses (4 semestres), dentro do prazo máximo de 36 meses do programa:

| Atividade | S1 | S2 | S3 | S4 |
| :-- | :-: | :-: | :-: | :-: |
| Disciplinas | x | x | x | |
| Revisão bibliográfica, formulação, dados e previsão probabilística | x | x | | |
| Implementação e métodos de solução | | x | x | |
| Backtest e comparação com as alternativas | | | x | x |
| Artigo e dissertação (S3 e S4), depósito e defesa (S4) | | | x | x |

## Riscos e perguntas em aberto

- A avaliação é contrafactual: o custo de faltar motorista (atraso, multa contratual, movimento perdido) precisa de premissas que a operação aceite. Por isso os custos entram como parâmetros, com sensibilidade.
- A produtividade observada depende da própria escala (com menos gente, cada um faz mais movimentos por hora até um limite): tratar como incerta e, se der, como função da equipe.
- Escalas e horas pagas dependem de dados de folha, mais sensíveis que os movimentos; confirmar o acesso agregado antes de qualquer extração.
- O tamanho do problema (dezenas de unidades, três turnos, cenários) pode exigir decomposição; a pergunta 3 trata disso.

## Referências (no `referencias.bib`, todas com CONFERIR)

Na versão simples da proposta curta (2026-12-26) ficaram só `vandenbergh2013`, `kim2015`, `tadumadze2020` e `birge2011`; as demais seguem no projeto completo ou no `.bib`. Usadas na proposta curta depois da revisão de 2026-12-06 (`03-instrucoes-revisao-proposta.md`): `vandenbergh2013`, `kim2015`, `tadumadze2020`, `birge2011`, `bertsimas2004`, `pochet2006`, `elmachtoub2022`, `gneiting2007` e `agra2018`. Saíram da proposta para caber em 2 páginas, mas continuam no `.bib` e no projeto completo: `ernst2004` e `defraeye2016` (a revisão de Van den Bergh et al. cobre o mesmo papel), `hyndman2021` (a frase dos cenários ficou sem citação) e `dembe2005` (com a extensão opcional de segurança, que segue como H4 no projeto completo). As opcionais da revisão `hu2025` e `kannan2025` não couberam e ficam em `02-candidatas.bib`. A terceira opcional, `tomazella2024`, também não coube na proposta, mas entrou no `.bib` em 2026-12-06 depois da leitura da tese (nota de leitura em `05-tomazella2024.md`).

Acrescentadas em 2026-12-06 para o projeto da inscrição em versão completa (`preprojeto/admissao.tex`), com os dados bibliográficos conferidos no Crossref pelo DOI, mas sem leitura do texto integral: `kim2015` (escala de enfermagem como programa inteiro estocástico de dois estágios, o trabalho mais próximo), `shapiro2021` (multiestágio e não antecipação), `kleywegt2002` (aproximação por média amostral), `vanslyke1969` (método *L-shaped*), `rockafellar1991` (*progressive hedging*), `green2007` (demanda que varia no tempo), `bertsimas2020` (analítica prescritiva) e `ban2019` (jornaleiro com covariáveis).

## Documentos

- `proposta/proposta.tex`: proposta curta (2 páginas por versão) para a conversa de janeiro de 2027.
- `preprojeto/admissao.tex`: projeto da inscrição em versão completa (18 páginas por versão), com a formulação inteira, a escada D0 a D5, as hipóteses H1 a H4 com teste e critério, a matriz de disponibilidade e o cronograma S1 a S4. Onde ficou cada uma das 12 ações do projeto nota 10: `04-licoes-aplicadas.md`.
