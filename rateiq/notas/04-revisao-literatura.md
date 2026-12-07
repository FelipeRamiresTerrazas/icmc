# 04. Revisão de literatura do RateIQ (dezembro de 2026)

Criada em 2026-12-06. Complementa as referências já citadas em `preprojeto/admissao.tex` e responde aos `\preencher` de literatura. Nenhuma entrada entrou no `referencias.bib`: as candidatas estão em `04-candidatas.bib`, todas com `note = {CONFERIR}`. A marca "(não lido na íntegra)" indica artigo de que só li resumo ou trecho.

A base teórica do projeto está bem montada: Fay e Herriot, encolhimento, mudança de suporte, predição conformal e funções de resposta a propostas são as referências certas, e todos os DOIs já citados resolvem para o artigo esperado. A revisão encontrou quatro pontos que mudam o texto do projeto, e não só a bibliografia. O primeiro é que a OEWS já não é uma estimativa direta de desenho amostral. O segundo é que, com dezenas de unidades, a garantia conformal ao deixar uma unidade inteira de fora fica no limite do possível. O terceiro é que covariáveis vindas da ACS têm erro amostral, e ignorá-lo pode piorar o modelo. O quarto é que já existe referência para o viés de seleção nas funções de resposta a propostas.

## O que muda no projeto

### A OEWS é estimativa por modelo

O modelo de Fay e Herriot trata a estimativa de cada área como valor verdadeiro mais um erro amostral de variância conhecida, e a H1 depende disso. Desde a edição de maio de 2021, porém, a OEWS sai pelo método MB3, que junta seis painéis semestrais (três anos) e prevê salários e composição ocupacional dos estabelecimentos não respondentes a partir de doadores parecidos em estado, setor, porte e área ([Dey et al. 2019](https://doi.org/10.21916/mlr.2019.19)). Os doadores pesam mais quando são de painéis recentes e de geografia próxima, e quase todo o emprego imputado vem de doadores do mesmo estado e do mesmo setor de quatro dígitos. A documentação do BLS diz que, nesse desenho, a variância publicada mede a incerteza do modelo de previsão, e não a variabilidade do sorteio da amostra ([BLS, manual de métodos da OEWS](https://www.bls.gov/opub/hom/oews/presentation.htm)).

Isso tem três consequências para o projeto. O erro padrão relativo da OEWS não é exatamente o $\psi$ do modelo de Fay e Herriot, e convém tratá-lo como variância aproximada, com análise de sensibilidade (por exemplo, multiplicá-lo por um fator estimado). As estimativas de áreas vizinhas compartilham doadores, de modo que os erros amostrais não são independentes entre áreas do mesmo estado, o que reforça o *bootstrap* em blocos de estado já previsto na H1. E cada edição reaproveita dois terços da amostra da anterior, o que cria dependência temporal entre edições e afeta a validação que respeita a data de publicação. Uma frase sobre isso no Quadro de fontes e na seção do modelo antecipa a pergunta óbvia da banca.

### Cobertura com poucas unidades

A H2 pede cobertura nominal deixando de fora áreas metropolitanas (dados públicos) e unidades (dados internos). A predição conformal comum supõe observações permutáveis, o que não vale quando se deixa um grupo inteiro de fora. [Dunn et al. 2023](https://doi.org/10.1080/01621459.2022.2060112) tratam exatamente desse caso, com grupos sorteados de uma população de grupos e a tarefa de prever uma observação de um grupo novo. O método com garantia em amostra finita (subamostragem, uma observação por grupo) só produz intervalo finito a 90% quando há pelo menos 19 grupos. A alternativa sem garantia (média das funções de distribuição dos grupos) dá intervalos menores, mas teve cobertura abaixo da nominal com até cerca de 35 grupos nas simulações dos autores.

Com dados públicos, os grupos são centenas de áreas da OEWS e o problema não aparece. Com dados internos, na ordem de dezenas de unidades, a parte interna da H2 fica no limite: com 20 unidades, um intervalo de 90% com garantia é possível, mas largo e instável. Vale escrever isso no projeto como risco conhecido, com a referência, e definir a H2 interna como descritiva (cobertura observada e seu intervalo) se o número de unidades ficar abaixo de cerca de 20.

Há também uma linha recente que combina estimação em pequenas áreas e garantias frequentistas por área. [Burris e Hoff 2020](https://doi.org/10.1093/jssam/smz010) constroem intervalos para a média de cada área com cobertura exata qualquer que seja o modelo de ligação entre áreas, mais estreitos em média que o intervalo direto (redução de 0,4% a 13,2% nas simulações). [Bersson e Hoff 2024](https://doi.org/10.1093/jssam/smae010) fazem o mesmo para prever uma nova observação da área, usando a densidade preditiva de um modelo hierárquico como medida de conformidade: os hiperparâmetros de cada área vêm só das outras áreas, e a cobertura vale mesmo com o modelo errado. Na aplicação a radônio em 85 condados de Minnesota, os intervalos foram mais estreitos que os conformais só com dados da área em 68% dos condados, e mais largos onde a informação externa era ruim. Os dois métodos, porém, precisam de dados dentro da área: Burris e Hoff de uma estimativa direta com erro normal, e Bersson e Hoff de pelo menos duas observações (os condados com uma só ficaram de fora). Para áreas sem histórico, que são o caso central do RateIQ, eles não dão garantia, e o projeto pode dizer isso como motivo para a avaliação empírica da cobertura em áreas deixadas de fora. Uma variante interessante para os sites com algum histórico é usar o método de Bersson e Hoff na camada interna.

Dois trabalhos dão o quadro geral para quando a permutabilidade falha. [Barber et al. 2023](https://doi.org/10.1214/23-aos2276) (não lido na íntegra) limitam a perda de cobertura quando os dados não são permutáveis, o que serve de base para a discussão das edições da OEWS que mudam com o tempo. [Mao et al. 2023](https://doi.org/10.1080/01621459.2022.2147531) (não lido na íntegra) mostram que, para dados espaciais, a permutabilidade depende de como os locais foram amostrados: vale se os locais são sorteados e falha se são fixos, e propõem uma versão local. As áreas da OEWS são fixas, o que é mais um argumento para medir a cobertura empiricamente.

### Covariáveis com erro

O modelo usa covariáveis da ACS (renda, densidade, composição da força de trabalho), que têm margem de erro publicada e são grandes nas áreas pequenas. [Ybarra e Lohr 2008](https://doi.org/10.1093/biomet/asn048) (não lido na íntegra) mostram que, quando a covariável do modelo de Fay e Herriot é medida com erro, usar o estimador comum ignorando esse erro pode ser pior que ficar com a estimativa direta, e propõem um estimador que corrige isso. [Arima et al. 2015](https://doi.org/10.1111/sjos.12120) (não lido na íntegra) dão a versão bayesiana, que se encaixa no modelo hierárquico bayesiano do projeto. A margem de erro da ACS pode entrar no modelo como variância conhecida da covariável, com pouco custo.

### Viés de seleção nas propostas

O `\preencher` sobre viés de seleção em funções de resposta tem agora uma referência direta. [Bockel-Rickermann et al. 2025](https://doi.org/10.1016/j.dss.2024.114378) separam dois problemas. A endogeneidade, já estudada em precificação, vem de variáveis não observadas que afetam a resposta do cliente. O viés de seleção das propostas vem de o preço observado depender das características do cliente, pela política de preço vigente ou pelos descontos dados pelo vendedor. Num conjunto semissintético de mais de 12 mil ofertas de crédito imobiliário de um banco belga, com o viés simulado em níveis crescentes, os modelos não causais pioraram (a floresta aleatória foi a mais prejudicada, e a regressão logística perdeu precisão na curva de resposta), e os métodos de inferência causal ajudaram sem resolver o problema por completo. Os autores também alertam que o escore de Brier não detecta esse viés, porque não mede o erro em preços que não foram praticados. As limitações pesam no RateIQ: supõem que não há confundidores não observados nem mudança no tempo, e não modelam negociação nem concorrentes. Li o *preprint* do arXiv (2023), com os mesmos autores e dados; a versão publicada pode ter mudado números. Com dezenas de propostas ganhas, a H3 não comporta esses métodos, mas a referência sustenta a frase do projeto e o tratamento do viés como risco.

## Outras fontes por tema

### Integração de fontes

O plano de calibrar o nível de mercado com poucos dados internos é um problema de integração de dados: uma pesquisa probabilística grande (OEWS) e uma amostra pequena e não probabilística (as unidades da empresa). [Lohr e Raghunathan 2017](https://doi.org/10.1214/16-STS584) (não lido na íntegra) revisam os métodos para combinar pesquisas com outras fontes, inclusive em pequenas áreas. [Yang e Kim 2020](https://doi.org/10.1007/s42081-020-00093-w) (não lido na íntegra; o artigo tem uma correção publicada, a abrir antes de citar qualquer número) organizam a integração de amostras probabilísticas e não probabilísticas, e [Kim e Tam 2020](https://doi.org/10.1111/insr.12434) (não lido na íntegra) tratam da combinação de grandes bases com amostras de pesquisa. O modelo bivariado de Fay e Herriot, que usa uma pesquisa grande para melhorar estimativas de uma pequena, tem aplicação recente do Census Bureau com a ACS em [Franco e Bell 2021](https://doi.org/10.1093/jssam/smaa040) (não lido na íntegra), e pode ser a forma mais limpa de escrever a camada interna do modelo.

### Validação e vazamento temporal

A escolha de validar deixando áreas inteiras de fora tem respaldo geral em [Roberts et al. 2017](https://doi.org/10.1111/ecog.02881) (não lido na íntegra), que recomendam validação em blocos sempre que os dados têm estrutura espacial, temporal ou hierárquica, porque a validação aleatória subestima o erro. A ideia de usar em cada data só as edições já publicadas é o conceito de dados em tempo real (*vintages*) de [Croushore e Stark 2001](https://doi.org/10.1016/s0304-4076%2801%2900072-0) (não lido na íntegra), referência clássica que complementa a de vazamento já citada ([Kaufman et al. 2012](https://doi.org/10.1145/2382577.2382579)).

### Mercado de trabalho e turno

A frase do projeto sobre motoristas de caminhão confere com a fonte. [Burks e Monaco 2019](https://doi.org/10.21916/mlr.2019.5) concluem que o mercado funciona como outros mercados de trabalho operários e tende a ser apertado, sem barreiras especiais de entrada ou saída. A rotatividade alta se concentra nas transportadoras de carga completa de longa distância, que empregam de um sexto a um quarto dos motoristas de caminhão pesado, com rotatividade anual média de 94% nas grandes. O `\preencher{conferir na fonte}` dessa frase pode sair, e o DOI pode entrar no `.bib`.

Para o adicional de turno, a referência empírica clássica é [Kostiuk 1990](https://doi.org/10.1086/261719) (não lido na íntegra), que encontra prêmio salarial positivo para o trabalho em turnos e forte autosseleção, e complementa [Rosen 1986](https://doi.org/10.1016/S1573-4463%2886%2901015-5) na justificativa de estimar por turno.

Se a API comercial ou os agregadores de vagas entrarem como fonte, vale citar [Batra et al. 2023](https://doi.org/10.3386/w31984) (não lido na íntegra; texto para discussão do NBER), que encontram poucos anúncios com salário nos Estados Unidos e salários anunciados cerca de 40% acima dos da OEWS nas ocupações de salário baixo. É um argumento para tratar essas fontes como enviesadas, com peso aprendido pelo modelo, e não como estimativa direta.

## Dissertações próximas no ICMC

O próprio MECAI já aprovou dissertação sobre preço em leilão: [Migliato 2023](https://www.teses.usp.br/teses/disponiveis/55/55137/tde-29032023-141721/), sobre a previsão de deságios em leilões de transmissão da ANEEL com inteligência artificial interpretável (não lido na íntegra). É o paralelo mais próximo da parte de propostas do RateIQ e mostra o formato que o programa aceita. Na predição conformal, o grupo do ICMC e da UFSCar tem trabalhos recentes no programa interinstitucional de estatística, como [Reis 2023](https://www.teses.usp.br/teses/disponiveis/104/104131/tde-29082023-113330/), sobre regiões preditivas livres de suposição (não lido na íntegra). Não encontrei dissertação da USP que aplique estimação em pequenas áreas a salários ou a precificação.

## A lacuna declarada no projeto

O projeto diz que a aplicação da estimação em pequenas áreas à precificação de mão de obra terceirizada "parece pouco estudada". As buscas não acharam nenhum trabalho que junte as duas coisas, mas busca sem resultado não prova ausência. A frase pode ficar como está, trocando o `\preencher` por uma formulação defensável: a estimação em pequenas áreas é usada para salários e rendas em estatística oficial ([Fay e Herriot 1979](https://doi.org/10.1080/01621459.1979.10482505); [Franco e Bell 2021](https://doi.org/10.1093/jssam/smaa040)), e a precificação sob encomenda usa o preço de mercado como entrada ([Agrawal e Ferguson 2007](https://doi.org/10.1057/palgrave.rpm.5160085)), mas não se encontrou trabalho que use a primeira como entrada da segunda.

## Ajustes no `referencias.bib` atual

Das 32 referências citadas no projeto, as 14 que já têm DOI no `.bib` resolvem para o artigo esperado, e nenhuma tem retratação registrada no Crossref. As outras são em geral páginas de órgãos públicos e livros; quatro artigos estão sem DOI e podem recebê-lo:

| Chave | DOI |
| :-- | :-- |
| `agrawal2007` | 10.1057/palgrave.rpm.5160085 (*Journal of Revenue and Pricing Management*) |
| `gneiting2007` | 10.1198/016214506000001437 |
| `moretti2011` | 10.1016/S0169-7218(11)02412-9 |
| `burks2019` | 10.21916/mlr.2019.5 |

`holm1979` não tem DOI (está no JSTOR) e fica assim. Em `manning2021`, o Crossref registra 2020 (publicação *online*); o volume impresso é de 2021, e 2021 está certo para a ABNT. Esses DOIs não substituem a conferência na fonte que o `CONFERIR` pede.
