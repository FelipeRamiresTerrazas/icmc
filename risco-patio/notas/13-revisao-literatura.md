# 13. Revisão de literatura do pré-projeto (dezembro de 2026)

Criada em 2026-12-06. Revisa as 36 referências citadas em `preprojeto/partes/` e `preprojeto/admissao.tex` e retoma as pendências de literatura da nota 06. Nota pública: sem nome da empresa, de sistemas ou de unidades.

O pré-projeto está bem apoiado na literatura: as sugestões da seção 3 da nota 06 já foram quase todas aplicadas (`filom2022`, `vanbelle2012`, `collins1999`, `cai2021`, `driessen2024`, `dembe2005`, `breslin2006`, `rosenman2006` e `boden2008` estão no texto), o tratamento da dependência entre fontes na captura e recaptura já está escrito com cuidado, e nenhuma referência tem retratação registrada. Sobram três coisas de literatura, todas pequenas: a busca sistemática que a introdução promete, 17 entradas do `.bib` sem DOI que já podem recebê-lo e uma referência recente que reforça o argumento de que a telemetria estudada é a de estrada. Os outros três `\preencher` do pré-projeto (período dos dados, ligação das ordens de manutenção e exigência do programa) dependem de dados e regras, não de literatura.

## A busca que a introdução promete

A introdução diz que não se encontrou estudo revisado por pares sobre o risco de acidentes de caminhões de manobra e marca `\preencher{confirmar com busca sistemática em Scopus e Web of Science}`. Repeti as duas primeiras buscas da seção 6 da nota 06 no OpenAlex, um índice aberto de mais de 250 milhões de trabalhos, em 2026-12-06:

| Busca (título, resumo e palavras-chave) | Resultados | O que apareceu |
| :-- | :-: | :-- |
| ("yard truck" OR "yard tractor" OR "terminal tractor" OR "yard jockey" OR "yard hostler" OR "shunt truck" OR "spotter truck" OR "switcher truck") AND (safety OR accident\* OR crash\* OR collision\* OR injur\*) | 17 | Terminais de contêineres (agendamento de guindastes e caminhões, uma análise de acidentes para treinamento num terminal coreano), mangueiras e abastecimento de tratores portuários, caminhões autônomos. Nenhum sobre centros de distribuição. |
| ("trailer yard" OR "yard management" OR "yard operations" OR "distribution center yard" OR "warehouse yard") AND (safety OR accident\* OR crash\* OR collision\* OR injur\* OR risk) | 84 | Pátios ferroviários (fatores humanos, locomotivas por controle remoto), pátios de contêineres, simulação de pátios. Nenhum modela acidentes de caminhões de manobra. |
| ("powered industrial truck\*" OR forklift\*) AND (injur\* OR accident\* OR collision\*) AND (warehous\* OR "distribution center\*" OR logistic\*), desde 2010 | 162 | Empilhadeiras: robótica, simulação para treinamento, rastreamento para evitar atropelamentos. Confirma que a segurança em armazéns é tratada pelas empilhadeiras. |

O resultado confirma a lacuna com uma busca documentada e reproduzível, o que basta para o pré-projeto. Para o artigo 1 (nota 09), vale repetir no Scopus, como a própria nota 09 já lista nas pendências, porque o OpenAlex cobre bem periódicos mas menos anais de congresso do setor.

Uma revisão sistemática recente reforça o argumento de que a literatura de telemetria é de estrada. [Fonseca e Ferreira 2025](https://doi.org/10.3390/app15126513) buscaram em PubMed, Scopus, Web of Science e IEEE Xplore estudos de 2009 a 2024 sobre tecnologias de monitoramento de motoristas de caminhão e incluíram 40 de 725 registros. A evidência de que os eventos registrados preveem acidentes ou melhoram a segurança é mista e quase sempre indireta, e as lacunas apontadas são amostras pequenas, estudos curtos, alarmes falsos e falta de padrão de avaliação; operações de baixa velocidade, pátios e terminais não aparecem, e o único estudo próximo é um sistema para caminhões de mineração. Li o texto principal; o apêndice não.

## A escala dos estudos de telemetria em rodovia

O resumo de [Cai et al. 2021](https://doi.org/10.1016/j.trc.2021.103016) (não lido na íntegra) dá a escala do estudo que o pré-projeto toma como referência: 31.828 motoristas e cerca de 2,3 bilhões de milhas, com modelos binomiais negativos bayesianos; cada evento crítico a mais por 10 mil milhas se associou a 8,4% a mais de acidentes. A ordem de grandeza ajuda a explicar, no pré-projeto, por que o estudo de poder com dados simulados é necessário: um efeito dessa magnitude, que só aparece com bilhões de milhas, dificilmente seria detectado numa frota de algumas centenas de caminhões de pátio, e por isso H2 é testada também por equivalência. Os autores destacam que, antes deles, a associação entre eventos críticos e acidentes era inconsistente e não tinha sido verificada em motoristas de caminhão.

## DOIs que faltam no `.bib`

Todas as 36 referências citadas no pré-projeto conferem. As 14 que já tinham DOI resolvem para a obra esperada. Das outras 22, o Crossref tem DOI para 17, conferido contra título, autores e ano:

| Chave | DOI |
| :-- | :-- |
| `spiegelhalter2005` | 10.1002/sim.1970 |
| `lord2010` | 10.1016/j.tra.2010.02.001 |
| `cai2021` | 10.1016/j.trc.2021.103016 |
| `brooks2017` | 10.32614/RJ-2017-066 |
| `fellegi1969` | 10.1080/01621459.1969.10501049 |
| `collins1999` | 10.1002/(SICI)1097-0274(199911)36:5<513::AID-AJIM3>3.0.CO;2-K |
| `clayton1987` | 10.2307/2532003 |
| `mannering2014` | 10.1016/j.amar.2013.09.001 |
| `lord2005` | 10.1016/j.aap.2004.02.004 |
| `lambert1992` | 10.2307/1269547 |
| `guo2013` | 10.1016/j.aap.2012.06.014 |
| `dunn1996` | 10.1080/10618600.1996.10474708 |
| `burkner2017` | 10.18637/jss.v080.i01 |
| `breslin2006` | 10.1136/oem.2005.021006 |
| `cameron2013` | 10.1017/CBO9781139013567 |
| `iwgdmf1995` | 10.1093/oxfordjournals.aje.a117558 |
| `gneiting2007` | 10.1198/016214506000001437 (a mesma correção das instruções do RateIQ e do staffing; basta fazer uma vez) |

Ficam sem DOI, por serem livros, páginas ou obras sem registro: `hauer1997`, `holm1979`, `gelman2007`, `hyndman2021` e `yogape2025`.

Diferenças de ano que não são erro: o Crossref registra `spiegelhalter2005` em 2004, `breslin2006` em 2005 e `driessen2024` em 2023, que são as datas de publicação *online*; o ano do volume impresso, que é o que a ABNT pede, está certo no `.bib`.

## O que não muda

A revisão não sugere mudar método nem hipóteses. A literatura que apareceu nas buscas (agendamento em terminais, empilhadeiras, telemetria em rodovia) só confirma o enquadramento que o texto já tem. `dotoig2018`, que liga o tempo de permanência no pátio ao risco de acidente (nota 06), continua uma boa frase opcional para a introdução, se houver espaço.
