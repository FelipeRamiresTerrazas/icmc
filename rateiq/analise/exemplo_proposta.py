"""Exemplo numerico da proposta curta do projeto 2 (rateiq/proposta/proposta.tex).

Uma area em que a pesquisa oficial e as areas parecidas discordam: compara a media de
pesos iguais com a media que da mais peso a fonte mais precisa, e leva os dois salarios
a taxa por hora. TODOS os numeros sao FICTICIOS. Conta feita em dolares, para caber na
mao; o modelo do projeto completo trabalha no logaritmo do salario.

Grava as macros em rateiq/proposta/tabelas/num_exemplo.tex.
Uso (na raiz do repo):  python rateiq/analise/exemplo_proposta.py
"""

from pathlib import Path

SAIDA = Path(__file__).resolve().parents[1] / "proposta" / "tabelas" / "num_exemplo.tex"

PESQUISA, PARECIDAS = 24.0, 19.0   # US$/h: salario publicado na area; esperado pelas areas parecidas
ERRO_PESQ, ERRO_PAR = 4.0, 2.0     # erro tipico de cada informacao, US$/h
ENCARGOS, HORAS, MARGEM = 0.25, 1.20, 0.25   # os mesmos do exemplo do projeto completo

# peso proporcional a precisao (1 / erro ao quadrado)
peso = ERRO_PESQ**-2 / (ERRO_PESQ**-2 + ERRO_PAR**-2)
assert ERRO_PESQ == 2 * ERRO_PAR and abs((1 - peso) / peso - 4) < 1e-9  # o texto diz "metade do erro" e "quatro vezes menos"
fator = (1 + ENCARGOS) * HORAS / (1 - MARGEM)


def salario(w):
    return w * PESQUISA + (1 - w) * PARECIDAS


macros = {
    "exPesquisa": f"{PESQUISA:.0f}", "exParecidas": f"{PARECIDAS:.0f}",
    "exErroPesq": f"{ERRO_PESQ:.0f}", "exErroPar": f"{ERRO_PAR:.0f}",
    "exPesoPesq": f"{100 * peso:.0f}", "exPesoPar": f"{100 * (1 - peso):.0f}",
    "exSalFixo": f"{salario(0.5):.2f}", "exTaxaFixo": f"{fator * salario(0.5):.2f}",
    "exSalPrec": f"{salario(peso):.2f}", "exTaxaPrec": f"{fator * salario(peso):.2f}",
    "exDifSal": f"{salario(0.5) - salario(peso):.2f}",
    "exDifTaxa": f"{fator * (salario(0.5) - salario(peso)):.2f}",
    "exEncargos": f"{100 * ENCARGOS:.0f}", "exMargem": f"{100 * MARGEM:.0f}",
    "exMultEnc": f"{1 + ENCARGOS:.2f}", "exHoras": f"{HORAS:.2f}", "exUmMenosM": f"{1 - MARGEM:.2f}",
    "exFator": f"{fator:.0f}",
}
SAIDA.write_text("% Gerado por rateiq/analise/exemplo_proposta.py (exemplo FICTICIO). Nao editar a mao.\n"
                 + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in macros.items()),
                 encoding="utf-8", newline="\n")
print(macros)
