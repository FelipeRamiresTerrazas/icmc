# 14. Instruções para revisar o pré-projeto do risco-patio

Criada em 2026-12-06 a partir de `13-revisao-literatura.md`. Lista curta de alterações em `risco-patio/preprojeto/partes/` e no `referencias.bib`, para o Felipe e a IA do VS Code. O pré-projeto já está maduro: as mudanças são uma frase na introdução, uma opcional na fundamentação e os DOIs. A dissertação (`risco-patio/dissertacao/`) não é tocada.

## Prompt para a IA

Cole o bloco abaixo no chat da IA do VS Code, com este arquivo aberto.

```
Leia o CLAUDE.md da raiz, as seções "Pré-projeto e dissertação" e "Dados e segurança" dele,
risco-patio/notas/13-revisao-literatura.md e este arquivo
(risco-patio/notas/14-instrucoes-revisao-preprojeto.md). Depois execute as tarefas deste
arquivo UMA DE CADA VEZ, na ordem.

Regras:
- Responda em português brasileiro.
- Só mexa em risco-patio/preprojeto/partes/ e no referencias.bib. Não toque em
  risco-patio/dissertacao/ nem em risco-patio/preprojeto/admissao.tex, salvo se uma tarefa
  pedir.
- Para cada tarefa: mostre o trecho atual, proponha a alteração em \pt{...} e espere eu aprovar.
  Só depois atualize o \en{...} correspondente.
- Use os textos sugeridos neste arquivo como ponto de partida; pode ajustar para encaixar no
  parágrafo, mas sem acrescentar números ou afirmações que não estejam aqui ou na nota 13.
- Nunca invente referência. Entrada nova no .bib leva note = {CONFERIR}.
- Sem travessão (—) nem --- em texto novo.
- O pré-projeto não nomeia a empresa, clientes, unidades nem sistemas, e dá volumes só em ordem
  de grandeza.
- Ao final de cada tarefa, rode `python compilar.py preprojeto --modo cor` e me diga se compilou
  sem erro e se apareceu citação indefinida.
- Não faça commit nem push. Quando eu pedir: .bib na branch referencias, partes/ na branch
  preprojeto, mensagem começando pela área.
```

## Tarefas

### T1. DOIs no `.bib` (branch `referencias`)

Acrescentar `doi = {...}` às 17 entradas da tabela "DOIs que faltam no `.bib`" da nota 13 (`spiegelhalter2005`, `lord2010`, `cai2021`, `brooks2017`, `fellegi1969`, `collins1999`, `clayton1987`, `mannering2014`, `lord2005`, `lambert1992`, `guo2013`, `dunn1996`, `burkner2017`, `breslin2006`, `cameron2013`, `iwgdmf1995`, `gneiting2007`). Se `gneiting2007` já recebeu o DOI pelas instruções do RateIQ ou do staffing, pular. Não mudar o ano de nenhuma entrada. Manter `note = {CONFERIR}`.

Acrescentar também a entrada `fonseca2025` de `risco-patio/notas/13-candidatas.bib`, usada na T2.

Aceite: `python compilar.py preprojeto --modo cor` sem aviso de entrada duplicada; a lista de referências do PDF mostra os DOIs.

### T2. A busca da introdução (Seção 1, `partes/01-introducao.tex`)

Trecho: a frase que termina em `... têm relatos sujeitos a subnotificação \preencher{confirmar com busca sistemática em Scopus e Web of Science}.`

Substituir a frase inteira que começa em "Numa busca preliminar" por (sugestão, PT):

> Numa busca na base OpenAlex, em dezembro de 2026, com os nomes usados para esses veículos (\textit{yard truck}, \textit{terminal tractor}, \textit{yard jockey}, \textit{shunt truck}) e para pátios de carretas, combinados com termos de acidente e lesão, os resultados trataram de terminais portuários e pátios ferroviários, e nenhum modelou o risco de acidentes de caminhões de manobra, veículos que andam pouco, manobram muito e têm relatos sujeitos a subnotificação. Uma revisão sistemática recente sobre o monitoramento de motoristas de caminhão também não inclui operações de pátio \parencite{fonseca2025}.

Assim o `\preencher` sai. Não citar números de resultados no texto (ficam na nota 13).

**Felipe:** se quiser, refaça a busca no OpenAlex (openalex.org, as strings estão na nota 13) antes de aprovar. A busca no Scopus continua pendente para o artigo 1 (nota 09), não para o pré-projeto.

### T3. Escala da telemetria em rodovia (opcional, Seção 3, `partes/03-fundamentacao.tex`)

Trecho: `Em caminhões, eventos críticos registrados pela telemetria de uma grande transportadora dos EUA se associaram a acidentes num modelo binomial negativo com a distância como exposição \parencite{cai2021}, ...`

Acrescentar a escala, que mostra por que o estudo de poder é necessário. Sugestão (PT), no lugar do trecho até a citação:

> Em caminhões, eventos críticos registrados pela telemetria de uma grande transportadora dos EUA, com dezenas de milhares de motoristas e bilhões de milhas, se associaram a acidentes num modelo binomial negativo bayesiano com a distância como exposição \parencite{cai2021}\preencher{conferir na fonte},

O resto da frase fica igual. O artigo não foi lido na íntegra (só o resumo): o `\preencher` fica até o Felipe conferir. Se o texto ficar longo, pular esta tarefa.

### T4. Fechamento

1. Sincronizar os `\en{...}` alterados.
2. `python compilar.py preprojeto` (as quatro versões) e `python compilar.py admissao`, para confirmar que o projeto curto continua com 5 páginas (ele usa o mesmo `.bib`).
3. Conferir visualmente a página da introdução no PT e no EN e a lista de referências.
4. `grep -rn "—" risco-patio/preprojeto/partes/` sem resultados novos.
5. Listar os `\preencher` que sobraram. Devem ser os três de dados e programa (período dos dados, ordens de manutenção, exigência do programa) e, se a T3 entrou, o de `cai2021`.

## Para o Felipe ler na fonte

1. Cai et al. (2021), *Transportation Research Part C*: tire o `\preencher` da T3 depois de ler os métodos e a tabela de resultados. É também a primeira leitura sugerida na nota 06.
2. Fonseca e Ferreira (2025), *Applied Sciences*: acesso aberto; confira a frase da T2.
