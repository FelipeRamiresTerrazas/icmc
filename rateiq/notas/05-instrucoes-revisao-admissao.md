# 05. Instruções para revisar o projeto da inscrição do RateIQ

Criada em 2026-12-06 a partir de `04-revisao-literatura.md`. É uma lista de alterações em `rateiq/preprojeto/admissao.tex` e no `referencias.bib`, em ordem de execução, para o Felipe e para a IA do VS Code trabalharem juntos. Os números de linha são do arquivo em 2026-12-06 e podem mudar: localize sempre pelo rótulo (`\label`) ou pelo texto citado.

## Prompt para a IA

Cole o bloco abaixo no chat da IA do VS Code, com este arquivo aberto.

```
Leia o CLAUDE.md da raiz, a seção "RateIQ" dele, rateiq/notas/04-revisao-literatura.md
e este arquivo (rateiq/notas/05-instrucoes-revisao-admissao.md). Depois execute as tarefas
deste arquivo UMA DE CADA VEZ, na ordem, em rateiq/preprojeto/admissao.tex e no referencias.bib.

Regras:
- Responda em português brasileiro.
- Para cada tarefa: mostre o trecho atual, proponha a alteração em \pt{...} e espere eu aprovar
  antes de aplicar. Só depois de eu aprovar o português, atualize o \en{...} correspondente.
- Use os textos sugeridos neste arquivo como ponto de partida; pode ajustar para encaixar no
  parágrafo, mas sem mudar o sentido nem acrescentar números ou afirmações que não estejam aqui
  ou na nota 04.
- Nunca invente referência. Entrada nova no .bib leva note = {CONFERIR}. Resultado de estudo
  marcado "(não lido na íntegra)" na nota 04 entra escrito de forma geral, com
  \preencher{conferir ...}.
- Sem travessão (—) nem --- em texto novo.
- Não nomeie a empresa, clientes, unidades, sistemas nem o produto (o nome RateIQ não aparece
  no texto). Volumes internos só em ordem de grandeza.
- O projeto é escrito no futuro e não traz resultados.
- Conteúdo em grade vai em quadro (ambiente do próprio .tex), com título em cima e \fonte{} embaixo.
- Ao final de cada tarefa, rode `python compilar.py rateiq` e me diga se compilou sem erro,
  quantas páginas tem cada versão e se apareceu alguma citação indefinida.
- Não faça commit nem push. Quando eu pedir commit: alterações do .bib na branch referencias,
  alterações de rateiq/ na branch rateiq, mensagem começando pela área.
```

## Tarefas

### T1. Bibliografia (branch `referencias`)

Arquivo: `referencias.bib`.

1. Acrescentar as entradas de `rateiq/notas/04-candidatas.bib` que forem citadas nas tarefas abaixo: `dey2019`, `dunn2023`, `burris2020`, `bersson2024`, `mao2023`, `ybarra2008`, `arima2015`, `bockel2025`, `roberts2017`, `croushore2001`, `kostiuk1990`, `franco2021`, `lohr2017`. As demais (`barber2023`, `yang2020`, `kim2020`, `batra2023`, `migliato2023`) ficam no arquivo de candidatas até serem usadas.
2. Acrescentar DOI às entradas existentes:
   - `agrawal2007`: `doi = {10.1057/palgrave.rpm.5160085}`; conferir se o periódico está como *Journal of Revenue and Pricing Management*.
   - `gneiting2007`: `doi = {10.1198/016214506000001437}`.
   - `moretti2011`: `doi = {10.1016/S0169-7218(11)02412-9}`.
   - `burks2019`: `doi = {10.21916/mlr.2019.5}`; periódico *Monthly Labor Review*.
3. Manter `note = {CONFERIR}` em todas, inclusive nas que ganharam DOI.

Aceite: o `.bib` compila sem aviso de entrada duplicada e as chaves acima existem.

### T2. Burks e Monaco (Seção 2.1, perto da linha 205)

Trecho: a frase que termina em `\parencite{burks2019}\preencher{conferir na fonte}`.

A frase confere com a fonte (ver nota 04, seção "Mercado de trabalho e turno"). Remover o `\preencher{conferir na fonte}` no PT e o `\preencher{check in the source}` no EN. O texto fica como está.

**Felipe:** confirme lendo o resumo do artigo no site do BLS antes de aprovar. Leva dois minutos.

### T3. Adicional de turno (Seção 2.1, linha 198)

Trecho: `... o empregador precisa pagar mais \parencite{rosen1986}.`

Acrescentar a evidência empírica logo depois. Sugestão (PT):

> Para o trabalho em turnos, a evidência empírica clássica encontra um prêmio salarial positivo, com forte autosseleção dos trabalhadores entre turnos \parencite{kostiuk1990}\preencher{conferir na fonte}.

### T4. Viés de seleção nas propostas (Seção 2.2, linha 221)

Trecho: `... o que pode enviesar a curva estimada \preencher{conferir referência sobre viés de seleção em funções de resposta}.`

Substituir o `\preencher` pela referência e separar os dois problemas. Sugestão (PT), no lugar da frase inteira que começa em "Segundo, o histórico":

> Segundo, o histórico só contém as propostas que de fato foram feitas, a preços escolhidos por pessoas que viam informações que o analista pode não ver. Esse viés de seleção das propostas é distinto da endogeneidade, já estudada na literatura de precificação: num estudo semissintético com ofertas de crédito, modelos de resposta estimados sem corrigi-lo pioraram à medida que o viés crescia, e métodos de inferência causal o reduziram sem eliminá-lo \parencite{bockel2025}.

Manter a frase seguinte ("Esse viés é tratado como risco na Seção~\ref{sec:riscos}.").

### T5. OEWS como estimativa por modelo (Seção 2.3, depois do parágrafo da linha 230)

Este é o ponto mais importante da revisão. O modelo de Fay e Herriot supõe que o erro de cada estimativa direta tem variância conhecida e independente entre áreas, mas a OEWS sai pelo método MB3 desde 2021.

Acrescentar um parágrafo novo depois do que termina em "A média de pesos fixos é o caso particular em que os pesos não dependem da precisão." Sugestão (PT):

> Uma ressalva se aplica à principal fonte deste projeto. Desde a edição de 2021, a OEWS não é uma estimativa direta no sentido clássico: o método MB3 junta três anos de painéis e prevê os salários dos estabelecimentos não respondentes a partir de doadores parecidos em setor, porte e geografia \parencite{dey2019}, e a variância publicada passa a medir a incerteza dessa previsão, e não só a do sorteio da amostra \parencite{bls2025oews}. Isso tem três consequências para o modelo: o erro padrão publicado será tratado como aproximação da variância $\psi_{go}$, com análise de sensibilidade a um fator de escala; os erros de áreas do mesmo estado podem ser correlacionados, porque compartilham doadores, o que justifica a validação em blocos de estado (Seção~\ref{sec:validacao}); e edições consecutivas compartilham parte da amostra, o que precisa ser levado em conta quando uma edição posterior servir de referência para avaliar uma anterior (Seção~\ref{sec:vazamento}).

Ajustar também o Quadro de fontes (`\label{qua:fontes}`, linha 320), coluna "medida de erro" da OEWS: trocar "erro padrão relativo do salário médio" por "erro padrão relativo do salário médio, calculado pelo modelo MB3".

**Felipe:** confira no manual de métodos da OEWS (site do BLS, "Handbook of Methods, OEWS, Calculation" e "Presentation") se a descrição da variância está certa para a edição que você vai usar.

### T6. Covariáveis com erro (Seção 2.3, mesmo bloco da T5, ou na Seção da escada, `\label{sec:escada}`)

As covariáveis da ACS têm margem de erro publicada. Sugestão (PT), uma frase no fim do parágrafo da T5 ou na descrição do modelo M2:

> As covariáveis vindas da ACS também têm erro amostral, grande nas áreas pequenas; como ignorá-lo pode prejudicar o estimador de pequenas áreas \parencite{ybarra2008}\preencher{conferir na fonte}, a margem de erro publicada entrará no modelo bayesiano como variância conhecida da covariável \parencite{arima2015}\preencher{conferir na fonte}.

Os dois artigos não foram lidos na íntegra: mantenha os `\preencher` até o Felipe conseguir ler.

### T7. Cobertura com grupos deixados de fora (Seção 2.4, linha 246)

Trecho: o parágrafo que termina em "verificar a cobertura nessas condições é parte da pergunta (H2)."

Acrescentar, antes dessa última frase, o que a literatura diz sobre deixar grupos inteiros de fora. Sugestão (PT):

> Para prever um grupo inteiro deixado de fora, como uma área ou uma unidade, há versões da predição conformal que tratam os grupos como sorteados de uma população de grupos; a versão com garantia em amostra finita só produz um intervalo finito de 90\% a partir de cerca de 20 grupos \parencite{dunn2023}. Há também intervalos que combinam a informação de outras áreas com cobertura exata em cada área, qualquer que seja o modelo entre áreas \parencite{burris2020,bersson2024}, mas eles exigem dados dentro da própria área e não se aplicam às áreas sem histórico, que são o caso central deste projeto. Para dados espaciais com locais fixos, como as áreas da OEWS, a permutabilidade também não vale em geral \parencite{mao2023}.

A última frase do parágrafo original fica depois disso.

### T8. H2 com poucas unidades (Seção 3.1, `\label{sec:hipoteses}`, linha 288)

Trecho: o parágrafo **H2 (calibração)**.

Acrescentar no fim. Sugestão (PT):

> Com dados públicos, os grupos deixados de fora são centenas de áreas, e o teste é viável. Com dados internos, na ordem de dezenas de unidades, a cobertura com garantia fica no limite do possível \parencite{dunn2023}; se houver menos de cerca de 20 unidades com dados suficientes, a parte interna de H2 será relatada de forma descritiva, com a cobertura observada e o seu intervalo, sem teste de equivalência.

E no Quadro de riscos (`\label{qua:riscos}`, perto da linha 651) acrescentar uma linha:

| Risco | Efeito | Mitigação |
| :-- | :-- | :-- |
| Poucas unidades para a cobertura | intervalos com garantia largos ou indefinidos na validação interna | H2 interna descritiva abaixo de cerca de 20 unidades; H2 principal com áreas públicas |

(no `.tex`, no formato `\tr{...}{...} & ... \\` das outras linhas)

### T9. Validação e vazamento (`\label{sec:validacao}` e `\label{sec:vazamento}`)

1. Onde o texto justifica deixar áreas inteiras de fora e o *bootstrap* em blocos de estado, acrescentar `\parencite{roberts2017}` com uma frase curta. Sugestão (PT): "A validação em blocos, e não aleatória, é a recomendação geral quando os dados têm estrutura espacial, temporal ou hierárquica, porque a validação aleatória subestima o erro de previsão \parencite{roberts2017}\preencher{conferir na fonte}."
2. Onde o texto explica usar em cada data só as edições já publicadas, acrescentar `\parencite{croushore2001}` junto de `kaufman2012`, chamando essas edições de "safras" ou "*vintages*" dos dados.
3. Decisão para o Felipe, não para a IA: se a avaliação usar uma edição posterior da OEWS como referência de uma anterior, edições consecutivas compartilham parte dos painéis (T5). Duas opções para escrever: (a) usar como referência a edição sem painéis em comum (três anos depois) ou (b) usar a seguinte e declarar a sobreposição como limitação. Diga qual prefere antes de a IA mexer neste ponto.

### T10. A lacuna declarada (Seção 1.3 Justificativa, linha 152)

Trecho: `... parece pouco estudada \preencher{conferir na revisão bibliográfica}.`

Substituir a frase inteira que começa em "A estimação em pequenas áreas é consolidada". Sugestão (PT):

> A estimação em pequenas áreas é consolidada em estatística oficial, inclusive para rendas e salários \parencite{rao2015,fay1979}, e a precificação sob encomenda usa o preço de mercado como principal entrada da curva de ganho \parencite{agrawal2007}, mas não se encontrou trabalho que use a primeira como entrada da segunda, nem que trate, no mesmo problema, a mudança de suporte geográfico e a escassez de dados internos.

### T11. Camada interna como integração de dados (opcional, Seção da escada, `\label{sec:escada}`)

Se couber, uma frase na descrição da camada interna do modelo, para ligar o método a uma literatura reconhecida. Sugestão (PT):

> Do ponto de vista da amostragem, a camada interna combina uma pesquisa probabilística grande com uma amostra pequena e não probabilística, um problema de integração de dados \parencite{lohr2017}\preencher{conferir na fonte}; uma formulação alternativa é o modelo de Fay e Herriot bivariado, usado para melhorar estimativas de uma pesquisa pequena com outra maior \parencite{franco2021}\preencher{conferir na fonte}.

### T12. Fechamento

1. Sincronizar todos os `\en{...}` alterados.
2. Rodar `python compilar.py rateiq` e conferir as quatro versões: sem citação indefinida (`??` ou chave em negrito), meta de 12 a 18 páginas por versão.
3. Conferir visualmente as páginas alteradas no PT e no EN em cor, e uma página com quadro na versão P&B.
4. Procurar travessões novos: `grep -n "—" rateiq/preprojeto/admissao.tex`.
5. Listar os `\preencher` que sobraram, para o Felipe decidir o que conferir primeiro.

## Para o Felipe ler na fonte (ordem sugerida)

Os artigos de que a revisão depende e que estão abertos:

1. Dey, Piccone e Miller (2019), *Monthly Labor Review*: aberto no site do BLS. Sustenta a T5.
2. Burks e Monaco (2019), *Monthly Labor Review*: aberto. Libera a T2.
3. Dunn, Wasserman e Ramdas (2023): versão aberta no arXiv (1809.07441). Sustenta T7 e T8.
4. Bersson e Hoff (2024) e Burris e Hoff (2020): Bersson aberto no arXiv (2204.08122). Sustentam a T7.
5. Bockel-Rickermann et al.: versão aberta no arXiv (2309.03730). Sustenta a T4.

Ybarra e Lohr (2008) e Arima et al. (2015) estão fechados; ficam com `\preencher` até haver acesso (por exemplo, pela rede da USP depois da matrícula).
