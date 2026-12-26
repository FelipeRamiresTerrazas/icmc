# Mestrado MECAI (ICMC-USP), Felipe

**Sempre responda em português brasileiro.** Mapa do repositório no `README.md`.

## Projetos

O repositório guarda três ideias de tese, cada uma na sua pasta:

- `risco-patio/`: **projeto 1**, risco de acidentes em operações de pátio. É a ideia do pré-projeto, do projeto curto da inscrição e do rascunho da dissertação. As seções "Pré-projeto e dissertação" e "Dados e segurança" abaixo se referem a ele.
- `rateiq/`: **projeto 2**, RateIQ (recomendação de salário e taxa de motoristas por região). Ideia candidata desde 2026-11-23, com notas, uma proposta curta para conversa (`rateiq/proposta/proposta.tex`, até 2 páginas por versão) e um projeto da inscrição em versão completa (`rateiq/preprojeto/admissao.tex`). Base: epics DA-489, DA-490 e DA-491 do Jira da empresa (somente leitura). Ver seção "RateIQ".
- `staffing/`: **projeto 3**, dimensionamento e escala de motoristas com demanda incerta (programação inteira estocástica, linha de Pesquisa Operacional). Ideia candidata desde 2026-12-06, com uma proposta curta para conversa (`staffing/proposta/proposta.tex`, até 2 páginas por versão), um projeto da inscrição em versão completa (`staffing/preprojeto/admissao.tex`) e notas. Ver seção "Escala de motoristas".

Compartilhado na raiz: `estilo/`, `referencias.bib`, `referencias/`, `programa/`, `compilar.py`, `requirements.txt` (um `.venv` na raiz) e as notas gerais em `notas/`. Cada projeto tem `notas/`, e, quando precisar, `preprojeto/`, `analise/`, `dados/` e `resultados/` (os dois últimos fora do git). Os caminhos nas seções de cada projeto são relativos à pasta do projeto.

## Regras de escrita

- **Normas ABNT:** antes de escrever ou revisar texto do pré-projeto, da dissertação ou de artigo, ler `estilo/ABNT.md` (resumo próprio das Diretrizes USP 2024, cujo PDF está em `programa/usp-diretrizes-teses-abnt-2024.pdf`) e passar o checklist da seção 12. Dissertação: ABNT integral. Pré-projeto: o edital prevalece, ABNT no resto. Artigos: normas da revista.
- Sem travessão (—) nem `---` em texto novo.
- Nunca inventar referência. Entrada nova no `referencias.bib` leva `note = {CONFERIR}` até o Felipe checar na fonte. Ao citar resultado de estudo não lido na fonte, escrever de forma geral e marcar `\preencher{conferir ...}`.
- O pré-projeto e qualquer texto externo **não nomeiam a empresa, clientes nem unidades** e dão os volumes da operação (veículos, relatos, viagens, unidades, horas) só em ordem de grandeza, sem números internos exatos. Isso continua valendo depois da autorização da empresa (ver "Dados e segurança").
- O pré-projeto não cita nem se dirige a nenhum docente: a orientação é definida pela coordenação.
- Bilíngue: parágrafos em `\pt{...}` seguido de `\en{...}`; trechos curtos em `\tr{pt}{en}`. Língua escolhida pelo sufixo `_EN` no `-jobname`. O Felipe edita o português e pede "sincroniza o inglês": atualizar os `\en{}` correspondentes aos `\pt{}` alterados.
- Depois de mudar o texto, recompilar (`python compilar.py`, no mínimo PT e EN em cor) e conferir visualmente as páginas alteradas; ao mexer em figura ou legenda com cor, conferir também uma versão P&B.

## Dados e segurança

- Repositório **público** no GitHub, por decisão do Felipe (2026-11-15), mesmo com as notas internas. Internas (citam a empresa, sistemas, números agregados ou opiniões pessoais sobre docentes): `notas/01`, `notas/02`, `notas/12` e `risco-patio/notas/03`, `07`, `08` e `10`. Antes de pôr conteúdo interno novo no git, lembrar o Felipe disso; notas novas (como as de `rateiq/`) seguem a regra do pré-projeto: sem nome da empresa, de pessoas, clientes ou unidades, e volumes só em ordem de grandeza.
- Dados da empresa nunca entram no git (`dados/`, `resultados/`, csv, xlsx, json, parquet estão no `.gitignore`). Sem segredos, credenciais ou dados pessoais (nomes de motoristas, RH, informação comercial sensível).
- Repositórios e sistemas da empresa (`analytics-dbt-project`, `yardsafe-log`, Snowflake, Jira, Confluence, Domo): **somente leitura**, nunca commitar neles.
- Snowflake: só pelo usuário de serviço somente leitura (`~/.snowflake/claude_sf.py`, chave JWT). Nunca autenticar com senha (a conta pessoal tem MFA e bloqueia). Uma tentativa de conexão; se falhar, parar e reportar. Não usar navegador para isso.
- **A empresa autorizou o uso dos dados na pesquisa** (informado pelo Felipe em 2026-11-15, para o projeto 1; data e forma da autorização ainda a registrar no pré-projeto). As consultas podem ser no nível do registro, desde que mascaradas:
  - nomes de motoristas e de qualquer pessoa removidos (nunca extrair colunas de nome, e-mail, documento, data de nascimento, raça, sexo, endereço, imagem ou GPS);
  - empresa, clientes e unidades substituídos por códigos (Site 01, 02...); o identificador do veículo trocado por código, com a tabela de correspondência só dentro do ambiente da empresa;
  - texto livre (descrições de acidente, motivos e queixas de manutenção) limpo de nomes, placas e locais antes de qualquer uso, inclusive antes de mandar a qualquer modelo de linguagem.
- Dado pseudonimizado continua sendo dado pessoal pela LGPD: resultados por veículo não são divulgados, só por unidade ou por grupo, com número mínimo de veículos por célula.
- Extrações em `risco-patio/analise/real/` (e futuras) salvam só em `risco-patio/resultados/real/` (fora do git); conclusões internas com números exatos vão para `risco-patio/notas/08`.

## Programa

Regras do MECAI resumidas em `programa/README.md` (36 meses, sem qualificação, 48 créditos em disciplinas). Documentos do programa (edital, linhas, horários) ficam em `programa/`; o edital prevalece sobre a FAQ.

## Organização

- `referencias/`: PDFs de artigos e livros da bibliografia (o Felipe vai colocando). Nome do arquivo = chave do `referencias.bib` (ex.: `lord2010.pdf`). Bibliografia única para os dois projetos.
- `notas/` (raiz): notas gerais (inventário de dados, ideias e ranking, disciplinas, conversa com aluno). `<projeto>/notas/`: notas de cada ideia. As notas do projeto 1 mantêm a numeração antiga (03, 05 a 11).
- `<projeto>/dados/`: fora do git. `risco-patio/dados/publicos/` tem datasets públicos baixados por `risco-patio/analise/dados_publicos.py`.
- LaTeX compila dentro da pasta do documento (`<projeto>/<doc>/`) com `TEXINPUTS=".;../../;"` e `-outdir=output` (PDFs e auxiliares em `<doc>/output/`; use `python compilar.py`; o `latexmkrc` de cada documento força `output/` mesmo sem a opção, e o `.gitignore` barra PDF solto na pasta do documento). O estilo fica em `estilo/` e o `.bib` na raiz, lidos com `../../`.

## Pré-projeto e dissertação (projeto 1, caminhos relativos a `risco-patio/`)

- `dissertacao/` é rascunho de trabalho, separado do pré-projeto: nada dele vai para o pré-projeto sem o Felipe pedir.
- Tabelas (`dissertacao/tabelas/`) e figuras (`dissertacao/figuras/`) são geradas por `analise/viabilidade/*.py`. Não editar à mão; mudar o script e rodar de novo. Números citados no texto do capítulo 5 têm de bater com as tabelas: conferir depois de rodar.
- Tabelas entram dentro de `tabular` com `\tabinput{arquivo.tex}` (o `\input` normal quebra antes do `\bottomrule`).
- Os estudos de viabilidade usam a ESTRUTURA do dataset público do Kaggle (exposição, caminhões, terminais) com acidentes simulados; os incidentes do dataset são aleatórios e não servem para mostrar efeito.
- O pré-projeto (Seção 5.8, "Estudo preliminar de viabilidade") cita números do capítulo 5 e usa `fig_poder.pdf` / `fig_poder_en.pdf` de `dissertacao/figuras/`. Se os scripts de viabilidade rodarem de novo, conferir e atualizar esses números nos dois documentos. Enquadramento obrigatório: simulação calibrada em dados públicos, nunca "testamos a ideia com os dados do Kaggle".
- A Seção 5.9.2 do pré-projeto ("Exploração dos dados da operação") cita resultados de `analise/real/testes.py` e `r/h2_misto.R` (saídas em `resultados/real/`, fora do git) e usa `fig_real.pdf` / `fig_real_en.pdf`, geradas por `analise/real/figuras.py`. No pré-projeto entram porcentagens arredondadas, razões e volumes só em ordem de grandeza; números exatos ficam em `notas/08`. O texto trata esses resultados como evidência exploratória, nunca como conclusão de hipótese.
- Estrutura da dissertação em três níveis: cap. 4 descritivo, cap. 7 preditivo, cap. 8 prescritivo. O cap. 4 e a subseção "Descrição preliminar" do pré-projeto (Seção 4) usam figuras e números gerados por `analise/real/descritiva.py` e `r/descritiva.R` (`fig_desc_*`, `tabelas/tab_descritiva.tex`, `tabelas/num_descritiva*.tex`). O texto cita os números só pelas macros (`\descZeros` etc.), nunca digitados; o pré-projeto lê as mesmas macros. Se os scripts rodarem de novo, recompilar os dois documentos e reler os parágrafos, porque a interpretação pode mudar. Figuras e números desses scripts não mostram volumes absolutos da operação (só valores relativos, proporções ou ordens de grandeza).
- Python e R: Python para extração, preparação, bootstrap, previsão e figuras; R para modelos mistos (glmmTMB, DHARMa), num projeto renv em `r/` (Rscript em `C:/Users/Usuario/AppData/Local/Programs/R/R-4.6.1/bin/Rscript.exe`, rodar dentro de `risco-patio/r/`). Python roda da raiz com `.venv/Scripts/python risco-patio/analise/...`; os scripts acham `dados/`, `resultados/` e `dissertacao/` relativos a `risco-patio/`.
- Figuras: matplotlib (ou ggplot2 no R), PDF, fonte serifada, largura 6,3 polegadas, rótulos em português com vírgula decimal. Todo script de figura gera quatro variantes, `nome.pdf`, `nome_en.pdf`, `nome_pb.pdf` e `nome_en_pb.pdf`, com a paleta de `analise/estilo_fig.py` / `r/estilo_fig.R` (cores por papel; nunca cor fixa no script). No LaTeX, sempre `\includegraphics{\arqfig{nome}}`; legenda que cita cor usa `\corpb{colorido}{P&B}`. Marcadores, tracejados e hachuras iguais nos dois modos, para a figura funcionar impressa em P&B.
- Compilar com `python compilar.py` (trinta e dois PDFs: pré-projeto, projeto curto e dissertação do projeto 1, proposta curta, projeto da inscrição e cópia `admissao_jeff.tex` do RateIQ, proposta curta e projeto da inscrição do staffing, em quatro versões cada) ou um subconjunto (`python compilar.py preprojeto --modo cor`).

## RateIQ (projeto 2, caminhos relativos a `rateiq/`)

- Ideia candidata; o pré-projeto continua sendo o do projeto 1 até o Felipe decidir trocar. Nada do RateIQ entra em `risco-patio/` sem ele pedir.
- `notas/01-origem-e-escopo.md` resume as epics DA-489 a DA-491 e as issues DA-492 a DA-500; se as epics mudarem no Jira, atualizar essa nota (só leitura no Jira).
- Salário pago e taxa cobrada são informação comercial sensível: nunca no git, nem agregados por cliente ou site. A autorização de 2026-11-15 foi para o projeto 1; até o Felipe confirmar que cobre o RateIQ, não extrair dados internos de pagamento, faturamento ou CRM para esta pasta.
- Dados públicos (BLS, BEA, Census, HUD) podem ser baixados para `rateiq/dados/publicos/` (fora do git) por script em `rateiq/analise/`.
- `proposta/proposta.tex`: proposta curta, **no máximo 2 páginas por versão** incluindo referências, resumo do `preprojeto/admissao.tex` no mesmo formato e com as mesmas seções da proposta curta do staffing, para as duas serem comparadas. Desde 2026-12-26, a pedido do Felipe, é a **versão simples**: no máximo uma fórmula, escrita com palavras, método explicado em linguagem comum com o nome técnico entre parênteses e um exemplo fictício pequeno, para ele explicar em voz alta; as equações ficam só no `preprojeto/admissao.tex`. Os números do exemplo saem de `analise/exemplo_proposta.py` (`proposta/tabelas/num_exemplo.tex`); não digitar. Mesmas regras de sigilo; o nome RateIQ não aparece. Compila com `python compilar.py rateiq-proposta` (PDF `Proposta_Precificacao_MECAI_Felipe_Terrazas`). Nas duas propostas curtas, um `\DeclareSourcemap` esconde a nota `CONFERIR` só das chaves listadas, conferidas em 2026-12-26; chave nova só entra na lista depois de conferida.
- `preprojeto/admissao.tex`: projeto da inscrição em **versão completa** (decisão de 2026-11-26: sem limite de 5 páginas, porque o edital não limita e o projeto nota 10 da turma de 2026 tinha 20; meta de cerca de 12 a 18 páginas por versão, densas). Segue o roteiro do item 3.4.2 do edital e as 12 ações da tabela de `notas/03-licoes-projeto-nota-10.md`. Mesmas regras do projeto curto do projeto 1: só a ideia, no futuro, sem resultados, sem nomear a empresa nem o produto interno (o nome RateIQ não aparece no texto). Conteúdo textual em grade vai em `quadro` (ambiente definido no próprio `.tex`), com título em cima e `\fonte{}` embaixo. A Figura 1 e os números do exemplo fictício saem de `analise/fig_cadeia.py` (`preprojeto/figuras/` e `preprojeto/tabelas/num_exemplo.tex`); não digitar esses números. Compila com `python compilar.py rateiq` (PDF `Projeto_Precificacao_MECAI_Felipe_Terrazas`). O projeto curto do projeto 1 (`risco-patio/preprojeto/admissao.tex`) continua com 5 páginas.

## Escala de motoristas (projeto 3, caminhos relativos a `staffing/`)

- Ideia candidata, para conversa com a linha de Pesquisa Operacional em janeiro de 2027; o pré-projeto continua sendo o do projeto 1. Nada do staffing entra em `risco-patio/` sem o Felipe pedir.
- Regras dos dois documentos e das notas (repo público): não nomeiam a empresa, clientes, unidades, o app, sistemas (folha, gestão de pátio, plataforma de dados) nem tabelas; volumes só em ordem de grandeza; nenhum custo, salário, valor de hora extra, número de motoristas ou produtividade real. Custos são parâmetros simbólicos, e exemplos numéricos são fictícios e saem de script. Tudo no futuro, como plano, sem resultados, e a ferramenta não aparece como já construída.
- `proposta/proposta.tex`: proposta curta, **no máximo 2 páginas por versão** incluindo referências, em fonte de 11 pt, espaço simples e margens de 2 cm (não é pré-projeto). Plano de 24 meses (4 semestres), dentro do prazo máximo de 36. Desde 2026-12-26, a pedido do Felipe, é a **versão simples**: no máximo uma fórmula, escrita com palavras, método explicado em linguagem comum com o nome técnico entre parênteses e um exemplo fictício pequeno, para ele explicar em voz alta; as equações ficam só no `preprojeto/admissao.tex`. Os números do exemplo saem de `analise/exemplo_proposta.py` (`proposta/tabelas/num_exemplo.tex`); não digitar. Compila com `python compilar.py staffing` (PDF `Proposta_Escala_MECAI_Felipe_Terrazas`); depois de mudar o texto, conferir que as quatro versões continuam com 2 páginas.
- `preprojeto/admissao.tex`: projeto da inscrição em **versão completa** (decisão de 2026-12-06: meta de 15 a 18 páginas por versão, densas; hoje 18), no mesmo nível do RateIQ. Mesmo preâmbulo, cabeçalho (linha de pesquisa: Pesquisa Operacional) e ordem de seções do `rateiq/preprojeto/admissao.tex`; segue o roteiro do item 3.4.2 do edital e as 12 ações do projeto nota 10, com o lugar de cada uma em `notas/04-licoes-aplicadas.md`. Conteúdo textual em grade vai em `quadro`, com título em cima e `\fonte{}` embaixo. As Figuras 1 (prazos das decisões) e 2 (um turno fictício, regra contra jornaleiro) e os números do exemplo fictício saem de `analise/fig_decisoes.py` (`preprojeto/figuras/`, quatro variantes de cada, e `preprojeto/tabelas/num_exemplo.tex`, macros `\ex...`); não digitar esses números nem editar os arquivos gerados. Rodar da raiz com `.venv/Scripts/python staffing/analise/fig_decisoes.py`. Compila com `python compilar.py staffing-pre` (PDF `Projeto_Escala_MECAI_Felipe_Terrazas`); depois de mudar o texto, conferir que as quatro versões continuam com no máximo 18 páginas.
- `notas/01-origem-e-escopo.md` é a descrição pública do problema; as fontes internas da ideia são `risco-patio/notas/10` (seções 2 e 4, opção A) e `notas/02` (Ideia 5), que não podem ser copiadas para cá com nomes ou números.
- Escalas e horas pagas vêm da folha de pagamento: só agregadas por unidade e turno. A autorização de 2026-11-15 foi para o projeto 1; até o Felipe confirmar que cobre este tema, não extrair dados internos para esta pasta.

## Git

Commits e push só quando o Felipe pedir. A `main` reúne tudo e deve sempre compilar. Há uma branch por área, e cada commit mexe só nos arquivos da sua área:

| Branch | Arquivos |
|---|---|
| `preprojeto` | `risco-patio/preprojeto/` |
| `dissertacao` | `risco-patio/dissertacao/` (capítulos, tabelas e figuras geradas, PDFs) |
| `analise` | `risco-patio/analise/`, `risco-patio/r/`, `requirements.txt` |
| `artigos` | `risco-patio/notas/09-plano-de-artigos.md` e, no futuro, os textos dos artigos |
| `notas` | `notas/`, `risco-patio/notas/` (menos a 09) e `programa/` |
| `referencias` | `referencias.bib`, `referencias/` |
| `rateiq` | `rateiq/` (todo o projeto 2, enquanto for pequeno) |
| `staffing` | `staffing/` (todo o projeto 3, enquanto for pequeno) |
| `infra` | `README.md`, `CLAUDE.md`, `.gitignore`, `.vscode/`, `estilo/`, `compilar.py`, `risco-patio/README.md` |

- Antes de começar numa branch: `git switch <area>` e `git merge main`, para ter o resto do repositório atualizado.
- Mensagem de commit começa pela área: `preprojeto: ...`, `analise: ...`.
- Mudança que atravessa áreas (ex.: script que gera uma figura citada no pré-projeto) vira um commit por área, na ordem `analise`, `dissertacao`, `preprojeto`, cada um na sua branch.
- Merge na `main` com `git merge --no-ff <area>`, só quando o Felipe decidir.
