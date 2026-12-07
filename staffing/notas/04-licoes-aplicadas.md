# 04. Lições do projeto nota 10 aplicadas ao staffing

Criada em 2026-12-06, junto com a versão completa do projeto da inscrição (`preprojeto/admissao.tex`). Repete, adaptada à escala de motoristas, a tabela das 12 ações de `../../rateiq/notas/03-licoes-projeto-nota-10.md`. Lá estão os motivos prováveis da nota 10 e os pontos fracos daquele projeto. As seções citadas são as do `admissao.tex`.

| # | Ação | Equivalente no projeto nota 10 | Onde ficou no `admissao.tex` |
|---|---|---|---|
| 1 | Versão completa e densa, e não o projeto curto de 5 páginas | 20 páginas | 18 páginas em cada versão (PT, EN, cor, P&B), referências incluídas; a proposta curta de 2 páginas (`proposta/`) continua separada |
| 2 | Uma pergunta de pesquisa única e comparativa, com hipóteses derivadas dela | 1.1 | Seção 1.2: pergunta destacada (decisão estocástica contra a regra com folga fixa, no *backtest*), com H1 a H3 derivadas e H4 opcional |
| 3 | Fundamento teórico do problema, não só o método | Teoria da agência | Seção 2: escala de pessoal (2.1), decisão sob incerteza com jornaleiro, dois estágios, VSS, EVPI e robustez (2.2), previsão para decisão (2.3), ponte com o dimensionamento de lotes (2.4) e jornada e segurança (2.5) |
| 4 | Mecanismo do negócio explicado com fórmula, linha do tempo e exemplo numérico fictício | Figuras 1 e 2 | Seção 1.1: Figura 1 (prazos das decisões e incerteza em cada prazo) e Equação 1 (a regra); Seção 2.2: Figura 2 e Equação 2 (um turno fictício, regra contra jornaleiro). Figuras e números saem de `analise/fig_decisoes.py` (macros em `preprojeto/tabelas/num_exemplo.tex`) |
| 5 | Tabela das fontes com granularidade, defasagem, limitação e uso no modelo | Matriz de disponibilidade | Seção 3.2, Quadro 1 (movimentos, horas pagas e escalas, custos e prazos, ações tomadas), sem nomear sistemas nem tabelas |
| 6 | Vazamento temporal: cada decisão só com a informação disponível no seu prazo | Matriz temporal | Seção 3.3, Quadro 2 (o que se sabe na contratação, na escala, no recurso e depois do turno), mais a censura da demanda nos turnos com falta de gente |
| 7 | Escada de modelos com regra de parcimônia | 5 níveis | Seção 3.7, Quadro 3 (D0 regra atual, D1 jornaleiro, D2 inteiro determinístico, D3 dois estágios, D4 robusto, D5 multiestágio), com a regra de ficar com o mais simples não superado; a previsão tem escada própria (Seção 3.5) |
| 8 | Métrica de negócio, não só estatística | Seção 5.10 | Seção 3.9: custo realizado (Equação 8), métricas operacionais, fronteira de custo contra nível de serviço variando o custo de falta, e estudo de simulação com parâmetros conhecidos |
| 9 | Artefato com governança | Painel, seção 5.12 | Seção 3.10: protótipo de planejador que recomenda e não decide, avisa quando a incerteza é alta e exige revisão humana em mudanças grandes |
| 10 | Ética ampliada | LGPD e viés | Seção 3.11: dados da folha só agregados, códigos no lugar de nomes, resultados relativos, LGPD; riscos para quem trabalha (horas extras concentradas, mudança de escala com pouco aviso, intensidade) tratados como restrições |
| 11 | Seção de riscos com mitigação e plano alternativo | Seção 8 | Seção 4, Quadro 4, e o plano alternativo com dados sintéticos e base pública (a base pública ainda está marcada com `\preencher`) |
| 12 | Cronograma com entregáveis e riscos por semestre | Tabela com entregáveis e riscos | Seção 6, Quadro 5 (S1 a S4, 24 meses, com até 12 meses de folga dentro dos 36) |

## O que mantivemos e o projeto nota 10 não tinha

- Hipóteses com hipótese nula, teste e critério de decisão definidos de antemão (Seção 3.1): *bootstrap* em blocos e Diebold-Mariano para H1, τ de Kendall com correção de Holm para H2, proporção de instâncias resolvidas no prazo para H3, TOST para H4.
- Estudo de simulação antes dos dados reais (Seção 3.9).
- Plano alternativo se os dados internos não saírem (Seção 4).
- 36 meses sem qualificação, com plano de 24.
- Formulação completa do modelo (Seção 3.6), com não antecipação para a versão multiestágio, e métodos de solução comparados (Seção 3.8), porque a linha é Pesquisa Operacional.

## O que não copiar

- Nada de parâmetros internos: custos são simbólicos ($c^{\mathrm x}$, $c^{\mathrm o}$ etc.), e os exemplos numéricos são fictícios, gerados por script.
- Volumes só em ordem de grandeza (dezenas de unidades, dezenas de milhares de unidades-turno).
