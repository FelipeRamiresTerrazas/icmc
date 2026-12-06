# Projeto 3: escala de motoristas com demanda incerta

Terceira ideia de tese, criada em 2026-12-06. Ainda é **candidata**, e por enquanto só existe como uma **proposta curta (2 páginas por versão) para uma conversa** com a linha de Pesquisa Operacional do MECAI em janeiro de 2027. O pré-projeto continua sendo o da primeira ideia (`../risco-patio/`) até o Felipe decidir trocar.

**O que é.** Operações de pátio decidem a equipe de motoristas em vários prazos: contratar (semanas antes), fixar a escala-padrão por dia da semana e turno (toda semana) e, perto do dia, remanejar motoristas entre turnos, pedir horas extras ou chamar sobreaviso e temporários. Na prática do setor, isso costuma ser feito por uma regra com folga fixa sobre uma previsão pontual. A proposta pergunta quanto se ganha ao trocar a regra por uma decisão ótima sob incerteza.

**Onde está a pesquisa.** Na formulação e na avaliação: um programa inteiro estocástico de dois estágios (depois multiestágio, em horizonte rolante), com cenários tirados de uma previsão probabilística; comparação com a regra, com o problema do jornaleiro por turno e com uma versão robusta; ponte com os modelos de dimensionamento de lotes capacitado; e avaliação da previsão pela decisão que ela induz, num *backtest* em horizonte rolante. Detalhes em `notas/01-origem-e-escopo.md`.

```
staffing/
├── README.md
├── proposta/
│   ├── proposta.tex      proposta curta para conversa (até 2 páginas por versão), bilíngue
│   ├── latexmkrc         força a saída em output/
│   └── output/           PDFs (PT, EN, cor, P&B): python compilar.py staffing
└── notas/
    └── 01-origem-e-escopo.md   problema, formulação, perguntas, dados e riscos, sem nomes nem números internos
```

Se a ideia avançar, esta pasta ganha `analise/`, `dados/` e `resultados/` (os dois últimos fora do git), como as outras.

## Cuidados

- O repositório é público. Nada aqui nomeia a empresa, pessoas, clientes, unidades, sistemas ou tabelas, e volumes internos aparecem só em ordem de grandeza.
- Custos, salários, valor da hora extra e número de motoristas não entram no texto nem no git. Na proposta, os custos são parâmetros simbólicos.
- Escalas e horas pagas vêm da folha de pagamento: só agregadas por unidade e turno, sem dados pessoais. A autorização de uso dos dados (2026-11-15) foi dada para a pesquisa de risco; conferir se cobre este tema antes de extrair qualquer coisa.
- Jira, Confluence e os repositórios da empresa: só leitura.
