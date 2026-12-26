"""Exemplo numerico da proposta curta do projeto 3 (staffing/proposta/proposta.tex).

Um turno com tres cenarios igualmente provaveis: compara a regra atual (previsao mais
folga fixa) com a escala de menor custo medio nos cenarios. TODOS os numeros sao
FICTICIOS e a conta cabe na mao.

Grava as macros em staffing/proposta/tabelas/num_exemplo.tex.
Uso (na raiz do repo):  python staffing/analise/exemplo_proposta.py
"""

import math
from pathlib import Path

SAIDA = Path(__file__).resolve().parents[1] / "proposta" / "tabelas" / "num_exemplo.tex"

CENARIOS = {"Fraco": 120, "Medio": 200, "Forte": 280}   # movimentos no turno
CAP = 40                    # movimentos por motorista no turno
FOLGA = 0.10
C_SOBRA, C_FALTA = 1, 4     # custo de sobrar e de faltar um motorista

prev = sum(CENARIOS.values()) / len(CENARIOS)
regra = math.ceil(prev * (1 + FOLGA) / CAP)
precisa = {k: d // CAP for k, d in CENARIOS.items()}
assert all(d % CAP == 0 for d in CENARIOS.values())


def custos(n):
    return {k: C_SOBRA * max(n - p, 0) + C_FALTA * max(p - n, 0) for k, p in precisa.items()}


def media(n):
    return sum(custos(n).values()) / len(CENARIOS)


otimo = min(range(1, 20), key=media)
exato = prev / CAP
assert exato == int(exato) and regra > exato

assert precisa["Forte"] - regra == 1 and otimo - regra == 1   # o texto diz "falta um" e "um motorista a mais"

macros = {
    "exPrev": f"{prev:.0f}", "exCap": CAP, "exFolga": f"{100 * FOLGA:.0f}",
    "exConta": f"{prev * (1 + FOLGA) / CAP:.1f}",
    "exRegra": regra, "exOtimo": otimo, "exExato": int(exato),
    "exCSobra": C_SOBRA, "exCFalta": C_FALTA,
    "exMediaRegra": f"{media(regra):.1f}", "exMediaOtimo": f"{media(otimo):.1f}",
    "exReducao": f"{100 * (1 - media(otimo) / media(regra)):.0f}",
}
for k in CENARIOS:
    macros[f"exDem{k}"] = CENARIOS[k]
    macros[f"exPrec{k}"] = precisa[k]
    macros[f"exRegra{k}"] = custos(regra)[k]
    macros[f"exOtimo{k}"] = custos(otimo)[k]
SAIDA.write_text("% Gerado por staffing/analise/exemplo_proposta.py (exemplo FICTICIO). Nao editar a mao.\n"
                 + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in macros.items()),
                 encoding="utf-8", newline="\n")
print(macros)
