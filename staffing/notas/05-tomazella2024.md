# 05. Nota de leitura: tese de Tomazella (2024, ICMC)

Criada em 2026-12-06. Ficha de leitura para usar como contexto daqui em diante, nas conversas com a linha de Pesquisa Operacional e nos dois documentos do projeto 3. As páginas são as da numeração impressa da tese, não as do leitor de PDF (que somam duas).

- **Referência:** chave `tomazella2024` no `referencias.bib`, com CONFERIR. O PDF (versão revisada, agosto de 2024) está em `referencias/tomazella2024.pdf`.
- **O que é:** tese de doutorado do PPG-CCMC do ICMC, sobre o problema integrado de compra de matéria-prima e dimensionamento de lotes (IPLSP), com 160 páginas.
- **O que foi lido:** a introdução (pp. 23 a 28), o capítulo 4 inteiro (pp. 83 a 108), o capítulo 5 em parte (pp. 109 e 110, 118 e 119, 126 e 127) e as conclusões (pp. 129 a 131). Dos capítulos 2 e 3, só o sumário e as conclusões.

## Por que importa para o staffing

É a referência mais próxima, dentro do próprio ICMC, do que o projeto 3 propõe:
- um problema de dimensionamento de lotes capacitado com demanda incerta, em dois estágios;
- variantes do modelo que diferem só em **quais decisões esperam a demanda**;
- solução pela SAA ajustável;
- avaliação da solução numa amostra grande de cenários, com o VSS e a distribuição do custo.

Além disso, usa o vocabulário da linha: robustez contra flexibilidade, estratégias estática, estática-dinâmica e dinâmica, valor da flexibilidade.

## Capítulo 4: flexibilidade no IPLSP com demanda estocástica

**Enquadramento (pp. 83 e 84)**
- **Robustez contra flexibilidade**, nos termos de King e Wallace (2012): o modelo robusto busca uma solução estável para a maioria das realizações da demanda; o flexível dá ações de recurso para ajustar a solução depois que a demanda aparece.
- **Três estratégias** de Bookbinder e Tan (1988):
  - estática: tudo decidido antes da demanda;
  - dinâmica: quase tudo espera a demanda;
  - estática-dinâmica: um meio-termo.

**Três modelos de dois estágios (pp. 84 e 85 a 90).** A compra de matéria-prima fica sempre no primeiro estágio, porque envolve fornecedores e contratos.

| Modelo | Primeiro estágio | Segundo estágio |
|---|---|---|
| SM1 | compra e toda a produção | estoque e atraso |
| SM2 | compra e *setups* | quantidades produzidas |
| SM3 | compra | *setups* e quantidades, ou seja, um problema de lotes capacitado por cenário |

**SAA clássica (pp. 90 a 92)**
- Resolve $|M|$ amostras independentes.
- A média dos valores ótimos dá um limitante inferior estatístico.
- Cada solução de primeiro estágio é avaliada numa amostra grande $N$; a de menor custo avaliado é a escolhida.
- A lacuna (*gap*) tem intervalo de confiança.
- Tempo para avaliar $|N| = 10000$ cenários: 0,19 s, 43,77 s e 464,78 s para SM1, SM2 e SM3 (p. 92 e Tabela 44, p. 155). Em SM1 o segundo estágio tem solução em tempo $O(JT)$; em SM2 e SM3 é um programa inteiro por cenário (Apêndice C, pp. 153 a 155).

**SAA ajustável (pp. 93 e 94, Figura 12)**
- **Fase 1:** $|M_1|$ amostras pequenas, com $\Omega_1$ cenários cada. Para cada variável binária de primeiro estágio, calcula-se a média ponderada dos seus valores nas soluções. Os pesos favorecem as soluções com menor custo avaliado.
- **Fixação:** a variável é fixada em 0 se a média for $\le \gamma$ e em 1 se for $\ge 1-\gamma$ (Equação 4.42).
- **Fase 2:** com parte das binárias fixas, resolve $|M_2|$ amostras maiores, com $\Omega_2 \gg \Omega_1$ cenários.
- **Limitante inferior:** sai só da fase 1, porque os modelos da fase 2 estão restritos.

**Desenho do experimento (pp. 94 a 98)**
- **Instâncias:** 72, com 1, 3 ou 5 produtos, 10 matérias-primas, 5 fornecedores e 12 períodos.
- **Demanda:** de dados reais de vendas alterados por sigilo (p. 95); os cenários são uniformes em $\pm 50\%$ da média (p. 96).
- **Custo de atraso:** 50 vezes o custo de estoque.
- **Solver:** Gurobi 10, com limite de 3600 s.
- **Configurações da SAA ajustável:** $|M_1| = |M_2| = 10$, $\gamma \in \{0;\ 0,05;\ 0,15;\ 0,25\}$ e pares $(\Omega_1, \Omega_2)$ entre 25 e 1000.
- **Comparação:** contra a SAA clássica, com 600 s por iteração.

**Resultados**
- **Contra a SAA clássica:** a ajustável dá limitantes superiores melhores em menos tempo (pp. 98 a 101). Nas melhores configurações, ela fixa mais de 80% das binárias (p. 107).
- **O que conta na SAA ajustável:** a força está em explorar mais cenários fixando as variáveis certas, não em resolver cada modelo até o ótimo (p. 98).
- **Poucos cenários na fase 1:** com $\Omega_1 = 100$, as soluções da fase 1 saíram ruins e a fixação piorou (p. 100).
- **SM3, o modelo mais flexível:** só as duas melhores configurações bateram SM2; nas outras, a solução de baixa qualidade apagou o valor da flexibilidade (p. 101).
- **VSS:** 51,44%, 42,97% e 41,49% para SM1, SM2 e SM3 (p. 102). A definição é $\mathrm{VSS} = (\mathrm{EEV} - \mathrm{RP}) / \mathrm{EEV}$. O valor é alto porque a compra fica no primeiro estágio e o modelo determinístico não compra além da média.
- **Valor da flexibilidade (p. 102):**
  - de SM1 para SM2, 10,71% de redução do custo esperado, mas só 2,28% com um produto: a flexibilidade vale mais quando vários produtos disputam a capacidade;
  - de SM2 para SM3, 0,34% em média: 1,12% com *setups* caros (TBO = 4) e um aumento de 0,50% com TBO = 1, porque as soluções comparadas não são ótimas.
- **Distribuição do custo (pp. 104 a 107, Figura 13 e Tabela 31):**
  - avaliada em 10000 cenários, em quatro instâncias;
  - SM1 tem a distribuição mais espalhada, e as três têm cauda à direita;
  - a mediana fica abaixo da média;
  - o percentil 95 de SM3 passa o de SM2 nas quatro instâncias, embora a média de SM3 seja menor com TBO = 4: mais flexibilidade pode piorar a cauda.

**Trabalhos futuros apontados (pp. 108 e 131)**
- Melhorar a SAA ajustável com formulações mais fortes (localização de facilidades) e desigualdades válidas.
- Outros parâmetros incertos, principalmente o prazo de entrega do fornecedor.

## Capítulo 5: perecibilidade e políticas de recurso realistas

- **O problema (p. 110):** o recurso ótimo pode ser indesejável para a gestão, por exemplo deixar estoque vencer de propósito nos cenários de demanda baixa.
- **O que a tese faz:** compara a política ótima com políticas simples e implementáveis, e mede quanto custa usá-las:
  - OIC contra FIFO, para SM1 (pp. 118 e 119);
  - OPR contra LPR, para SM2 (p. 126). A LPR evita a perda de cerca de 7% da produção com custo esperado cerca de 4% maior (Tabela 37).
- **Formulações:** as de localização de facilidades melhoraram o desempenho do solver (pp. 126 e 127).

## Capítulos 2 e 3 (panorama)

- **Capítulo 2:** heurísticas MIP para o IPLSP com perecibilidade. A melhor é um *fix-and-optimise* adaptativo (AFO), indicado para outros problemas de lotes (p. 129).
- **Capítulo 3:** modelos orientados a nível de serviço, com abordagem biobjetivo que prioriza o atendimento da demanda (Seção 3.5.5, p. 76). A extensão para demanda estocástica ficou em aberto por ser difícil de resolver (p. 131).

## O que levar para o staffing

| Na tese | No staffing |
|---|---|
| Compra no primeiro estágio, por envolver terceiros e contratos | Contratação e escala-padrão no primeiro estágio, pelo prazo |
| SM1, SM2 e SM3, que mudam quais decisões esperam a demanda | Escada de modelos: o que pode ser decidido perto do dia (horas extras, remanejamento, sobreaviso). O valor de cada ação de curto prazo é medido do mesmo jeito, comparando versões com e sem ela |
| Valor da flexibilidade maior com vários produtos disputando capacidade | Hipótese natural: o remanejamento vale mais com várias unidades ou turnos disputando motoristas |
| SAA ajustável: fixa as binárias que se repetem entre amostras | Candidata para a escala-padrão inteira, que deve se repetir entre amostras na maior parte das unidades e turnos. Atenção ao $\Omega_1$ pequeno demais (p. 100) |
| Avaliação de cada solução em 10000 cenários, com o segundo estágio barato em SM1 | No *backtest*, o recurso de curto prazo com regra simples pode ser avaliado rápido; com recurso inteiro, o custo de avaliar cresce muito (464 s em SM3) |
| Média, mediana e percentil 95 do custo, e a cauda pior no modelo mais flexível | Relatar o percentil 95 do custo realizado ao lado da média (já está na proposta) |
| Política ótima contra política implementável, e o custo de usá-la (capítulo 5) | Comparar o recurso ótimo com a ordem de custo usada na prática (horas extras, depois sobreaviso) e medir quanto custa a regra simples |
| Formulações mais fortes e desigualdades válidas como trabalho futuro | Ponte com Pochet e Wolsey (2006), já prevista: é exatamente o que a tese deixou em aberto |

**Diferenças a não esquecer**
- Lá a demanda é uniforme e sintética em torno de um histórico; aqui os cenários sairão de uma previsão probabilística calibrada.
- Lá o horizonte é fechado, com 12 períodos; aqui é rolante. A própria tese observa que, num horizonte rolante, sobra e falta passam para o período seguinte (p. 104).
- Lá a produtividade é conhecida; aqui é incerta.

## Onde pode entrar nos documentos (não feito)

- **Proposta curta:** `\parencite{tomazella2024}` depois de `agra2018` na pergunta (c), se sobrar espaço. Hoje as quatro versões estão justas em 2 páginas.
- **Projeto da inscrição** (`preprojeto/admissao.tex`), que ainda não cita `agra2018` nem `tomazella2024`:
  - Seção 2.2: robustez contra flexibilidade (King e Wallace; Bookbinder e Tan, ambos ainda fora do `.bib`);
  - Seção 2.4: a ponte com lotes, com a tese como exemplo de lotes capacitado estocástico;
  - Seção 3.8: SAA ajustável entre os métodos de solução;
  - Seção 3.9: percentil 95 e avaliação em amostra grande.
- **Atenção às 18 páginas:** qualquer acréscimo no projeto da inscrição precisa caber nelas.

## Cuidados

- **Citação:** citar a tese, que tem só o autor, e não os artigos ou o manuscrito do capítulo 4. Esses têm coautores docentes do programa, e o pré-projeto não cita nem se dirige a docentes. O manuscrito do capítulo 4 aparece na p. 130 como "em preparação", então não deve ser citado como publicado.
- **Atribuição do método:** a SAA ajustável é de Agra, Requejo e Rodrigues (2018). A tese aplica e avalia o método no IPLSP. Citar `agra2018` pelo método e `tomazella2024` pela aplicação em lotes com flexibilidade.
- **Números:** os percentuais acima valem para as instâncias da tese. No staffing, servem só como ordem de grandeza do que a comparação pode mostrar, nunca como expectativa de resultado.
- **Pista a conferir:** a tese lista um trabalho de escala de equipes de enfermagem com *fix-and-optimise* no LV SBPO (p. 131). O texto diz 2013, mas a LV edição do SBPO é de 2023. Pode interessar ao staffing; conferir nos anais antes de pôr no `.bib`.
