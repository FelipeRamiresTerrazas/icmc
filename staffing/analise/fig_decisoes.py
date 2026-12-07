"""Figuras 1 e 2 do projeto da ideia 3 (escala de motoristas com demanda incerta).

Figura 1 (fig_prazos): linha do tempo das decisoes de equipe de uma unidade, com o
prazo minimo de cada acao (contratar, fixar a escala-padrao, remanejar, chamar
temporario ou sobreaviso, pedir hora extra) e a largura do intervalo da previsao
de movimentos em cada prazo.

Figura 2 (fig_jornaleiro): um turno ficticio. Demanda prevista de dois turnos com a
mesma media e incertezas diferentes; motoristas pela regra com folga fixa contra o
quantil do problema do jornaleiro; custo esperado em funcao do numero de motoristas.

TODOS os numeros sao FICTICIOS, redondos e so ilustrativos: nao vem de dados da
empresa nem de nenhuma fonte (prazos, incertezas, produtividade, custos). O script
calcula o exemplo (para a figura e o texto nunca divergirem) e grava as macros em
staffing/preprojeto/tabelas/num_exemplo.tex.

Gera as quatro variantes (PT/EN, cor/P&B) com a paleta de risco-patio/analise/estilo_fig.py.
Uso (na raiz do repo):  .venv/Scripts/python staffing/analise/fig_decisoes.py
"""

import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402,F401
import numpy as np  # noqa: E402
from scipy.stats import norm  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "risco-patio" / "analise"))
import estilo_fig as ef  # noqa: E402

DOC = RAIZ / "staffing" / "preprojeto"
FIG = DOC / "figuras"
TAB = DOC / "tabelas"

# ----------------------------------------------------------------------------
# Figura 1: prazos minimos de cada acao (dias antes do turno), FICTICIOS
PRAZOS = [  # (chave, dias de antecedencia minima, estagio)
    ("contr", 28.0, 1),   # contratar: recrutamento e treinamento, 4 semanas
    ("escala", 7.0, 1),   # escala-padrao da semana, fixada 1 semana antes
    ("temp", 3.0, 2),     # temporario de agencia
    ("reman", 2.0, 2),    # remanejar entre turnos (aviso ao motorista)
    ("sobre", 0.5, 2),    # sobreaviso: 12 horas
    ("extra", 0.0, 2),    # hora extra: ate o inicio do turno
]
# meia largura do intervalo de 80% da previsao, em % da media, FICTICIA:
# cresce com o logaritmo do horizonte, de INC0 no dia ate INC28 a 4 semanas
INC0, INC28 = 5.0, 30.0


def incerteza(dias):
    return INC0 + (INC28 - INC0) * np.log2(1 + dias) / np.log2(1 + 28)


def eixo(dias):
    """Horizonte em escala logaritmica: x = log2(1 + dias)."""
    return np.log2(1 + np.asarray(dias, dtype=float))


# ----------------------------------------------------------------------------
# Figura 2: um turno ficticio
MEDIA = 200.0                # movimentos esperados no turno
DP_BAIXA, DP_ALTA = 15.0, 80.0  # desvio-padrao da previsao: turno estavel e turno incerto
PROD = 5.0                   # movimentos por hora paga
HORAS = 8.0                  # duracao do turno
FOLGA = 0.10                 # folga fixa da regra
C_FALTA, C_SOBRA = 4.0, 1.0  # custo de faltar e de sobrar um motorista-turno (unidades arbitrarias)
CAP = PROD * HORAS           # movimentos por motorista-turno
Q_OTIMO = C_FALTA / (C_FALTA + C_SOBRA)


def regra():
    return math.ceil(MEDIA * (1 + FOLGA) / CAP)


def custo(n, dp):
    """Custo esperado com n motoristas e demanda normal (media MEDIA, desvio dp),
    em motoristas-turno: C_SOBRA * E[(nK - D)+]/K + C_FALTA * E[(D - nK)+]/K."""
    a = n * CAP
    z = (a - MEDIA) / dp
    falta = dp * norm.pdf(z) + (MEDIA - a) * (1 - norm.cdf(z))
    sobra = (a - MEDIA) + falta
    return (C_SOBRA * sobra + C_FALTA * falta) / CAP


def otimo(dp):
    """n inteiro de menor custo esperado. O quantil critico Q_OTIMO da a capacidade otima
    continua F^{-1}(Q_OTIMO); com n inteiro, o otimo e um dos dois inteiros vizinhos."""
    return min(range(1, 100), key=lambda n: custo(n, dp))


def fmt(x, lang, casas=0):
    s = f"{x:,.{casas}f}"
    return s if lang else s.replace(",", "X").replace(".", ",").replace("X", ".")


TXT = {
    "contr": ("Contratar", "Hire"),
    "escala": ("Fixar a escala-padrão", "Set the standard schedule"),
    "temp": ("Chamar temporário", "Call a temporary driver"),
    "reman": ("Remanejar entre turnos", "Move drivers between shifts"),
    "sobre": ("Chamar sobreaviso", "Call an on-call driver"),
    "extra": ("Pedir hora extra", "Request overtime"),
    "est1": ("1º estágio (antes da demanda)", "1st stage (before demand)"),
    "est2": ("2º estágio (recurso perto do dia)", "2nd stage (recourse close to the day)"),
    "inc": ("Incerteza da previsão\n(± % da média, intervalo de 80%)",
            "Forecast uncertainty\n(± % of the mean, 80% interval)"),
    "horiz": ("Antecedência em relação ao turno (escala logarítmica)",
              "Lead time before the shift (logarithmic scale)"),
    "dia": ("turno\n(8 h)", "shift\n(8 h)"),
    "ticks": (["6 sem", "4 sem", "2 sem", "1 sem", "3 d", "2 d", "1 d", "12 h", "0"],
              ["6 wk", "4 wk", "2 wk", "1 wk", "3 d", "2 d", "1 d", "12 h", "0"]),
    "prazo": ("prazo mínimo", "minimum lead time"),
    "nota": ("Exemplo ilustrativo, com valores fictícios.", "Illustrative example with fictitious values."),
    # figura 2
    "a": ("(a) Demanda prevista no turno", "(a) Forecast demand in the shift"),
    "b": ("(b) Custo esperado", "(b) Expected cost"),
    "mov": ("Movimentos no turno", "Moves in the shift"),
    "dens": ("Densidade", "Density"),
    "mot": ("Motoristas escalados", "Drivers scheduled"),
    "custo": ("Custo esperado (motoristas-turno)", "Expected cost (driver-shifts)"),
    "baixa": ("turno estável (dp = {dp})", "stable shift (sd = {dp})"),
    "alta": ("turno incerto (dp = {dp})", "uncertain shift (sd = {dp})"),
    "regra": ("regra: {n} nos dois", "rule: {n} in both"),
    "otimo": ("ótimo", "optimum"),
}


def figura_prazos(lang, modo):
    pal = ef.paleta(modo)
    t = {k: v[lang] for k, v in TXT.items()}
    fig, (ax0, ax1) = plt.subplots(2, 1, figsize=(ef.LARGURA, 3.2), sharex=True,
                                   gridspec_kw=dict(height_ratios=[1, 2.3], hspace=0.08))
    xmin, xmax = eixo(46), -0.35

    # painel de cima: largura do intervalo da previsao em cada prazo
    d = np.linspace(0, 46, 400)
    w = incerteza(d)
    ax0.fill_between(eixo(d), -w, w, color=pal["faixa"], lw=0, hatch="////" if modo == "pb" else None,
                     edgecolor=pal["neutro"])
    ax0.plot(eixo(d), w, color=pal["principal"], lw=0.9)
    ax0.plot(eixo(d), -w, color=pal["principal"], lw=0.9)
    ax0.axhline(0, color=pal["linha"], lw=0.5)
    for chave, dias, _ in PRAZOS:
        if chave in ("contr", "escala", "sobre"):
            v = incerteza(dias)
            ax0.plot([eixo(dias)] * 2, [-v, v], color=pal["referencia"], lw=0.6, ls=":")
            ax0.text(eixo(dias), v + 3, f"±{fmt(v, lang)}%", ha="center", va="bottom", fontsize=6.6)
    ax0.set_ylim(-42, 48)
    ax0.set_yticks([])
    ax0.text(eixo(1.5), -30, t["inc"], ha="center", va="center", fontsize=6.8)
    for lado in ("top", "right", "left"):
        ax0.spines[lado].set_visible(False)

    # painel de baixo: uma linha por acao, do prazo minimo ate o turno
    ys = np.arange(len(PRAZOS))[::-1]
    for (chave, dias, est), y in zip(PRAZOS, ys):
        cor = pal["principal"] if est == 1 else pal["secundaria"]
        ls = "-" if est == 1 else "--"
        mk = "s" if est == 1 else "o"
        ax1.plot([eixo(dias), 0], [y, y], color=cor, lw=1.4, ls=ls)
        ax1.plot(eixo(dias), y, marker=mk, ms=5.5, color=cor, mfc=cor if est == 1 else "white", mew=1.1)
        ax1.text(eixo(dias) + 0.12, y, t[chave], ha="right", va="center", fontsize=7.2)
    ax1.axvline(0, color=pal["linha"], lw=0.8)
    ax1.axvspan(-0.35, 0, color=pal["fundo2"], lw=0)
    ax1.text(-0.175, ys.mean(), t["dia"], ha="center", va="center", fontsize=6.6, rotation=90)
    ax1.set_ylim(-1.5, len(PRAZOS) - 0.4)
    ax1.set_yticks([])
    ticks = [42, 28, 14, 7, 3, 2, 1, 0.5, 0]
    ax1.set_xticks(eixo(ticks))
    ax1.set_xticklabels(t["ticks"], fontsize=7)
    ax1.set_xlim(xmin, xmax)
    ax1.set_xlabel(t["horiz"], fontsize=7.4)
    for lado in ("top", "right", "left"):
        ax1.spines[lado].set_visible(False)
    # legenda dos estagios
    h1 = plt.Line2D([], [], color=pal["principal"], lw=1.4, marker="s", ms=5, label=t["est1"])
    h2 = plt.Line2D([], [], color=pal["secundaria"], lw=1.4, ls="--", marker="o", mfc="white", ms=5,
                    label=t["est2"])
    ax1.legend(handles=[h1, h2], loc="lower left", fontsize=6.8, frameon=False, ncol=2,
               bbox_to_anchor=(0.0, -0.02))
    fig.text(0.99, 0.005, t["nota"], ha="right", va="bottom", fontsize=6.4, style="italic",
             color=pal["referencia"])
    fig.subplots_adjust(left=0.02, right=0.99, top=0.97, bottom=0.17)
    return fig


def figura_jornaleiro(lang, modo):
    pal = ef.paleta(modo)
    t = {k: v[lang] for k, v in TXT.items()}
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(ef.LARGURA, 2.45), gridspec_kw=dict(wspace=0.28))
    nr = regra()
    turnos = [("baixa", DP_BAIXA, pal["principal"], "-", "o"),
              ("alta", DP_ALTA, pal["secundaria"], "--", "s")]

    # (a) densidades
    x = np.linspace(0, MEDIA + 3.3 * DP_ALTA, 600)
    for chave, dp, cor, ls, mk in turnos:
        ax0.plot(x, norm.pdf(x, MEDIA, dp), color=cor, ls=ls, lw=1.2,
                 label=t[chave].format(dp=fmt(dp, lang)))
        no = otimo(dp)
        ax0.axvline(no * CAP, color=cor, ls=ls, lw=0.8)
        ax0.plot(no * CAP, 0, marker=mk, color=cor, ms=5, clip_on=False, zorder=5)
    ax0.axvline(nr * CAP, color=pal["linha"], ls=":", lw=1.0)
    ax0.set_xlim(0, x[-1])
    ax0.set_ylim(0, norm.pdf(MEDIA, MEDIA, DP_BAIXA) * 1.75)
    ax0.text(nr * CAP + 5, ax0.get_ylim()[1] * 0.42, t["regra"].format(n=nr), ha="left", va="center",
             fontsize=6.3, rotation=90)
    ax0.set_xlabel(t["mov"])
    ax0.set_ylabel(t["dens"])
    ax0.set_yticks([])
    ax0.set_title(t["a"], loc="left", fontsize=7.8)
    ax0.legend(loc="upper left", fontsize=6.3, frameon=True, framealpha=1, edgecolor="none", borderpad=0.3)
    if not lang:
        ax0.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: fmt(v, lang)))

    # (b) custo esperado por numero de motoristas
    ns = np.arange(nr - 2, nr + 4)
    for chave, dp, cor, ls, mk in turnos:
        c = [custo(n, dp) for n in ns]
        ax1.plot(ns, c, color=cor, ls=ls, lw=1.0, marker=mk, ms=3.8, mfc="white",
                 label=t[chave].format(dp=fmt(dp, lang)))
        no = otimo(dp)
        ax1.plot(no, custo(no, dp), marker=mk, color=cor, ms=6.5, zorder=5)
        ax1.annotate(t["otimo"], (no, custo(no, dp)), xytext=(0, -11), textcoords="offset points",
                     ha="center", fontsize=6.3, color=cor if modo == "cor" else pal["linha"])
    ax1.axvline(nr, color=pal["linha"], ls=":", lw=1.0)
    ax1.text(nr + 0.08, ax1.get_ylim()[1] * 0.98, t["regra"].format(n=nr), ha="left", va="top", fontsize=6.4)
    ax1.set_xticks(ns)
    ax1.set_xlabel(t["mot"])
    ax1.set_ylabel(t["custo"])
    ax1.set_title(t["b"], loc="left", fontsize=7.8)
    if not lang:
        ax1.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: fmt(v, lang, 1)))
    for ax in (ax0, ax1):
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
    fig.text(0.99, 0.005, t["nota"], ha="right", va="bottom", fontsize=6.4, style="italic",
             color=pal["referencia"])
    fig.subplots_adjust(left=0.05, right=0.99, top=0.91, bottom=0.2)
    return fig


def macros():
    """Numeros do exemplo para o texto (nunca digitados no .tex)."""
    nr, nb, na = regra(), otimo(DP_BAIXA), otimo(DP_ALTA)
    crb, cob = custo(nr, DP_BAIXA), custo(nb, DP_BAIXA)
    cra, coa = custo(nr, DP_ALTA), custo(na, DP_ALTA)
    pz = {k: d for k, d, _ in PRAZOS}
    linhas = [
        "% Gerado por staffing/analise/fig_decisoes.py (exemplo FICTICIO). Nao editar a mao.",
        "% Figura 1: prazos minimos e incerteza da previsao",
        f"\\newcommand{{\\exPrazoContr}}{{{pz['contr'] / 7:.0f}}}",   # semanas
        f"\\newcommand{{\\exPrazoEscala}}{{{pz['escala']:.0f}}}",     # dias
        f"\\newcommand{{\\exPrazoTemp}}{{{pz['temp']:.0f}}}",         # dias
        f"\\newcommand{{\\exPrazoReman}}{{{pz['reman']:.0f}}}",       # dias
        f"\\newcommand{{\\exPrazoSobre}}{{{pz['sobre'] * 24:.0f}}}",  # horas
        f"\\newcommand{{\\exIncContr}}{{{incerteza(pz['contr']):.0f}}}",
        f"\\newcommand{{\\exIncEscala}}{{{incerteza(pz['escala']):.0f}}}",
        f"\\newcommand{{\\exIncSobre}}{{{incerteza(pz['sobre']):.0f}}}",
        "% Figura 2: um turno",
        f"\\newcommand{{\\exMedia}}{{{MEDIA:.0f}}}",
        f"\\newcommand{{\\exDpBaixa}}{{{DP_BAIXA:.0f}}}",
        f"\\newcommand{{\\exDpAlta}}{{{DP_ALTA:.0f}}}",
        f"\\newcommand{{\\exProd}}{{{PROD:.0f}}}",
        f"\\newcommand{{\\exHorasTurno}}{{{HORAS:.0f}}}",
        f"\\newcommand{{\\exCapMot}}{{{CAP:.0f}}}",
        f"\\newcommand{{\\exFolga}}{{{FOLGA * 100:.0f}}}",
        f"\\newcommand{{\\exCFalta}}{{{C_FALTA:.0f}}}",
        f"\\newcommand{{\\exCSobra}}{{{C_SOBRA:.0f}}}",
        f"\\newcommand{{\\exQuantil}}{{{Q_OTIMO:.2f}}}",
        f"\\newcommand{{\\exRegra}}{{{nr}}}",
        f"\\newcommand{{\\exOtimoBaixa}}{{{nb}}}",
        f"\\newcommand{{\\exOtimoAlta}}{{{na}}}",
        f"\\newcommand{{\\exCustoRegraBaixa}}{{{crb:.2f}}}",
        f"\\newcommand{{\\exCustoOtimoBaixa}}{{{cob:.2f}}}",
        f"\\newcommand{{\\exCustoRegraAlta}}{{{cra:.2f}}}",
        f"\\newcommand{{\\exCustoOtimoAlta}}{{{coa:.2f}}}",
        f"\\newcommand{{\\exReducaoBaixa}}{{{100 * (crb - cob) / crb:.0f}}}",
        f"\\newcommand{{\\exReducaoAlta}}{{{100 * (cra - coa) / cra:.0f}}}",
    ]
    TAB.mkdir(parents=True, exist_ok=True)
    (TAB / "num_exemplo.tex").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def main():
    ef.aplicar()
    matplotlib.rcParams["mathtext.fontset"] = "dejavuserif"  # simbolos serifados, como o texto
    FIG.mkdir(parents=True, exist_ok=True)
    for nome, fazer in (("fig_prazos", figura_prazos), ("fig_jornaleiro", figura_jornaleiro)):
        for lang, modo in ef.variantes():
            fig = fazer(lang, modo)
            arq = FIG / f"{nome}{ef.sufixo(lang, modo)}.pdf"
            fig.savefig(arq)
            plt.close(fig)
            print(arq.relative_to(RAIZ))
    macros()
    print((TAB / "num_exemplo.tex").relative_to(RAIZ))


if __name__ == "__main__":
    main()
