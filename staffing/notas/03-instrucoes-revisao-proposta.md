# 03. Instruções para revisar a proposta curta do staffing

Criada em 2026-12-06 a partir de `02-revisao-literatura.md`. Lista de alterações em `staffing/proposta/proposta.tex` e no `referencias.bib`, em ordem, para o Felipe e a IA do VS Code. A restrição que manda em tudo: **no máximo 2 páginas por versão, referências incluídas**. Por isso as tarefas trocam e encurtam mais do que acrescentam, e algumas são opcionais.

## Prompt para a IA

Cole o bloco abaixo no chat da IA do VS Code, com este arquivo aberto.

```
Leia o CLAUDE.md da raiz, a seção "Staffing" dele, staffing/notas/02-revisao-literatura.md
e este arquivo (staffing/notas/03-instrucoes-revisao-proposta.md). Depois execute as tarefas
deste arquivo UMA DE CADA VEZ, na ordem, em staffing/proposta/proposta.tex e no referencias.bib.

Regras:
- Responda em português brasileiro.
- Para cada tarefa: mostre o trecho atual, proponha a alteração em \pt{...} e espere eu aprovar.
  Só depois atualize o \en{...} correspondente.
- Limite rígido: cada uma das quatro versões (PT, EN, cor, P&B) tem de caber em 2 páginas com
  as referências, em 11 pt, espaço simples e margens de 2 cm. Não mude fonte, margem nem
  espaçamento para caber: corte palavras. Depois de cada tarefa, rode
  `python compilar.py staffing` e me diga quantas páginas tem cada versão. Se passar de 2,
  proponha o que cortar antes de seguir.
- Use os textos sugeridos neste arquivo como ponto de partida; pode encurtar, mas sem acrescentar
  números ou afirmações que não estejam aqui ou na nota 02.
- Nunca invente referência. Entrada nova no .bib leva note = {CONFERIR}.
- Sem travessão (—) nem --- em texto novo.
- Não nomeie a empresa, clientes, unidades, sistemas nem tabelas; não dê custos, salários, valor de
  hora extra nem número de motoristas. Tudo no futuro, sem resultados.
- Não faça commit nem push. Quando eu pedir: .bib na branch referencias, staffing/ na branch
  staffing, mensagem começando pela área.
```

## Tarefas

### T1. Bibliografia (branch `referencias`)

1. Acrescentar ao `referencias.bib`, a partir de `staffing/notas/02-candidatas.bib`, as entradas usadas abaixo: `kim2015`, `tadumadze2020` e `agra2018` (obrigatórias) e, se as tarefas opcionais entrarem, `hu2025`, `kannan2025` e `tomazella2024`. As demais ficam no arquivo de candidatas. O PDF da tese de Tomazella já está em `referencias/tomazella2024.pdf`, com o nome da chave, como pede o `referencias/README.md`.
2. Se ainda não foi feito pelas instruções do RateIQ: `gneiting2007` recebe `doi = {10.1198/016214506000001437}`.
3. Manter `note = {CONFERIR}` em todas.

### T2. Posicionar a proposta (Seção 1, fim do primeiro parágrafo)

Trecho: `Escala de pessoal é tema clássico da pesquisa operacional \parencite{ernst2004,vandenbergh2013}, inclusive com demanda variável no tempo \parencite{defraeye2016}; o autor trabalha no setor, o que permitirá usar dados reais.`

Substituir por (sugestão, PT):

> Escala de pessoal é tema clássico da pesquisa operacional \parencite{vandenbergh2013,defraeye2016}, e a escala em dois estágios, com ajuste perto da data, já foi formulada como programa inteiro estocástico para enfermagem \parencite{kim2015}. Em pátios de carretas, porém, a literatura sequencia os movimentos dos caminhões de manobra com a frota e a equipe dadas, e aponta o dimensionamento sob incerteza como lacuna \parencite{tadumadze2020}. O autor trabalha no setor, o que permitirá usar dados reais.

Isso tira `ernst2004` da proposta (a revisão de Van den Bergh et al. cobre o mesmo papel) para abrir espaço. A entrada continua no `.bib`.

**Felipe:** confira no artigo de Tadumadze et al. (acesso aberto) as seções de limitações e trabalhos futuros antes de aprovar a frase sobre a lacuna.

### T3. Dizer o que é novo (Seção 2, primeira frase)

Trecho: `Propõe-se um programa inteiro estocástico de dois estágios \parencite{birge2011}, depois estendido a multiestágio em horizonte rolante.`

Acrescentar, numa frase curta, o que difere de Kim e Mehrotra. Sugestão (PT):

> Em relação à escala de enfermagem em dois estágios \parencite{kim2015}, a formulação acrescenta várias unidades, a produtividade incerta (movimentos por hora paga) e um terceiro prazo de decisão, a contratação.

Se não couber, juntar à frase da T2.

### T4. Pergunta (b): evidência e hipótese

Trecho: o item (b) das perguntas de pesquisa.

Acrescentar ao fim (sugestão, PT): "Na escala de enfermagem, o ganho relativo do modelo estocástico cresceu com o erro da previsão \parencite{kim2015}; a proposta vai testar se isso se repete e se a calibração da previsão explica o ganho melhor que o erro percentual."

Opcional, se sobrar espaço: na frase "Os cenários sairão de uma previsão probabilística dos movimentos, em quantis ou trajetórias \parencite{hyndman2021}", acrescentar "ou da previsão pontual somada a resíduos fora da amostra \parencite{kannan2025}".

### T4b. Pergunta (a): valor de cada ação de curto prazo

Trecho: o item (a), "Qual o valor da solução estocástica (VSS) e o custo da robustez ante a regra com folga fixa?"

Ampliar com o valor da flexibilidade, como na tese de Tomazella (ver nota 02, seção "Encaixe na linha do ICMC"). Sugestão (PT):

> Qual o valor da solução estocástica (VSS), o custo da robustez ante a regra com folga fixa e o valor de cada ação de curto prazo (horas extras, remanejamento e sobreaviso), medido comparando versões do modelo em que cada uma é ou não permitida?

Sem referência nova, para não gastar espaço. Se sobrar espaço, `\parencite{tomazella2024}` no fim, que é o mesmo procedimento numa tese do ICMC.

### T5. Pergunta (c): métodos de solução

Trecho: o item (c), "Que método escala para dezenas de unidades no tempo de uma rotina diária: programação inteira mista por unidade, aproximação por média amostral, decomposição de Benders, \textit{progressive hedging} ou heurística?"

Trocar "aproximação por média amostral" por "aproximação por média amostral, inclusive a versão ajustável, que fixa as decisões inteiras que se repetem entre amostras \parencite{agra2018}". Se couber, acrescentar ao fim do item: "Um ponto de partida para o recurso inteiro é convexificar o segundo estágio com desigualdades de arredondamento inteiro misto \parencite{kim2015}." (esta segunda frase é opcional).

### T5b. Avaliação com risco (Seção 4, opcional)

Trecho: "... medir, com a demanda realizada, o custo total, os movimentos não atendidos, a parcela de horas extras e a estabilidade da escala, com análise de sensibilidade aos custos."

Se couber, trocar "o custo total, os movimentos não atendidos" por "o custo total e os movimentos não atendidos, em média e no percentil 95,". São cinco palavras e mostram preocupação com o risco, não só com a média.

### T6. Política interpretável (opcional)

Na frase das comparações ("A formulação será comparada com a regra \eqref{eq:regra}, com o problema do jornaleiro por turno ... e com uma versão robusta ..."), acrescentar uma quarta alternativa, se couber (sugestão, PT): "e com uma política simples de escala-base e reforço, do tipo proposto para enfermagem de pronto-socorro \parencite{hu2025}".

Ela é útil para o caráter profissional do mestrado (uma regra que a operação consiga usar), mas é a primeira a sair se a página apertar.

### T7. Fechamento

1. Sincronizar os `\en{...}` alterados.
2. `python compilar.py staffing`: as quatro versões com exatamente 2 páginas, sem citação indefinida.
3. Conferir visualmente a página 2 (referências) no PT e no EN.
4. `grep -n "—" staffing/proposta/proposta.tex` sem resultados novos.
5. Atualizar a lista de referências no fim de `staffing/notas/01-origem-e-escopo.md` (tirar `ernst2004` da proposta, acrescentar `kim2015`, `tadumadze2020`, `agra2018` e as opcionais que entraram).

## Para ler antes da conversa de janeiro

1. Kim e Mehrotra (2015): versão aberta no CORE (procure pelo título). É o artigo que o orientador provavelmente conhece; saiba dizer em duas frases o que a proposta faz de diferente.
2. Tadumadze, Boysen e Emde (2020), *OR Spectrum*: acesso aberto. Seções de limitações e trabalhos futuros.
3. Tese de Tomazella (2024), em `referencias/tomazella2024.pdf`: introdução (pp. 23 a 27 da numeração impressa) e capítulo 4 (pp. 83 a 108), sobre robustez contra flexibilidade, SAA ajustável e valor da flexibilidade. É o vocabulário da linha.
