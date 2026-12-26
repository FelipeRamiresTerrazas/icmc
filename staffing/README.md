# Projeto 3: escala de motoristas com demanda incerta

Terceira ideia de tese, criada em 2026-12-06. Ainda é **candidata**, para uma conversa com a linha de Pesquisa Operacional do MECAI em janeiro de 2027. O pré-projeto continua sendo o da primeira ideia (`../risco-patio/`) até o Felipe decidir trocar. Há dois documentos:

- uma **proposta curta** (`proposta/`, até 2 páginas por versão), para a conversa;
- um **projeto da inscrição em versão completa** (`preprojeto/admissao.tex`, 18 páginas por versão), no mesmo nível do projeto do RateIQ, seguindo o roteiro do item 3.4.2 do edital e as 12 ações de `../rateiq/notas/03-licoes-projeto-nota-10.md` (onde cada uma ficou: `notas/04-licoes-aplicadas.md`).

**O que é.** Operações de pátio decidem a equipe de motoristas em vários prazos: contratar (semanas antes), fixar a escala-padrão por dia da semana e turno (toda semana) e, perto do dia, remanejar motoristas entre turnos, pedir horas extras ou chamar sobreaviso e temporários. Na prática do setor, isso costuma ser feito por uma regra com folga fixa sobre uma previsão pontual. O projeto pergunta quanto se ganha ao trocar a regra por uma decisão ótima sob incerteza.

**Onde está a pesquisa.** Na formulação e na avaliação: um programa inteiro estocástico de dois estágios (depois multiestágio, em horizonte rolante), com cenários tirados de uma previsão probabilística; comparação numa escada de seis políticas (regra atual, jornaleiro por turno, inteiro determinístico, dois estágios, robusto, multiestágio), com regra de parcimônia; ponte com os modelos de dimensionamento de lotes capacitado; e avaliação da previsão pela decisão que ela induz, num *backtest* em horizonte rolante. Detalhes em `notas/01-origem-e-escopo.md`.

```
staffing/
├── README.md
├── proposta/
│   ├── proposta.tex      proposta curta e simples para conversa (até 2 páginas, uma fórmula só), bilíngue
│   ├── latexmkrc         força a saída em output/
│   ├── tabelas/          números do exemplo fictício (gerados por analise/exemplo_proposta.py)
│   └── output/           PDFs (PT, EN, cor, P&B): python compilar.py staffing
├── preprojeto/
│   ├── admissao.tex      projeto da inscrição, versão completa (18 páginas por versão), bilíngue
│   ├── latexmkrc         força a saída em output/
│   ├── figuras/          fig_prazos e fig_jornaleiro, 4 variantes cada (geradas, não editar)
│   ├── tabelas/          num_exemplo.tex: macros do exemplo fictício (gerado, não editar)
│   └── output/           PDFs (PT, EN, cor, P&B): python compilar.py staffing-pre
├── analise/
│   ├── exemplo_proposta.py  exemplo fictício da proposta curta
│   └── fig_decisoes.py   gera as duas figuras e as macros do exemplo fictício
└── notas/
    ├── 01-origem-e-escopo.md            problema, formulação, perguntas, dados e riscos, sem nomes nem números internos
    ├── 02-revisao-literatura.md         revisão de literatura para a proposta (com 02-candidatas.bib)
    ├── 03-instrucoes-revisao-proposta.md  tarefas de revisão da proposta curta
    ├── 04-licoes-aplicadas.md           as 12 ações do projeto nota 10 e onde ficaram no admissao.tex
    └── 05-tomazella2024.md              nota de leitura da tese de Tomazella (2024, ICMC): SAA ajustável, valor da flexibilidade
```

As figuras e os números do exemplo fictício (prazos, incertezas, custos relativos, motoristas pela regra e pelo jornaleiro) saem de `analise/fig_decisoes.py`, rodado da raiz com `.venv/Scripts/python staffing/analise/fig_decisoes.py`. O texto cita esses números só pelas macros (`\exRegra` etc.), nunca digitados. Se a ideia avançar, a pasta ganha `dados/` e `resultados/` (fora do git), como as outras.

## Cuidados

- O repositório é público. Nada aqui nomeia a empresa, pessoas, clientes, unidades, o app, sistemas ou tabelas, e volumes internos aparecem só em ordem de grandeza.
- Custos, salários, valor da hora extra, número de motoristas e produtividade real não entram no texto nem no git. Os custos são parâmetros simbólicos, e os exemplos numéricos são fictícios e saem de script.
- Escalas e horas pagas vêm da folha de pagamento: só agregadas por unidade e turno, sem dados pessoais. A autorização de uso dos dados (2026-11-15) foi dada para a pesquisa de risco; conferir se cobre este tema antes de extrair qualquer coisa.
- Jira, Confluence e os repositórios da empresa: só leitura.
