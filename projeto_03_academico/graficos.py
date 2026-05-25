"""
Módulo de Gráficos Estatísticos.
Gera 3 visualizações salvas em PNG:
  1. Gráfico de barras com as médias individuais
  2. Distribuição da turma (pizza)
  3. Histograma das médias
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


# Paleta de cores consistente
COR_APROVADO   = '#a6e3a1'   # verde
COR_RECUPERA   = '#f9e2af'   # amarelo
COR_REPROVADO  = '#f38ba8'   # vermelho
COR_FUNDO      = '#1e1e2e'
COR_PAINEL     = '#181825'
COR_TEXTO      = '#cdd6f4'
COR_GRADE      = '#45475a'


def _cor_barra(media: float) -> str:
    """Retorna a cor da barra conforme a situação do aluno."""
    if media >= 7.0:
        return COR_APROVADO
    elif media >= 5.0:
        return COR_RECUPERA
    return COR_REPROVADO


def grafico_medias(analises: list, caminho: str = 'grafico_medias.png'):
    """Gráfico de barras horizontais com as médias de cada aluno."""
    nomes  = [a['nome'].split()[0] for a in analises]   # só o primeiro nome
    medias = [a['media'] for a in analises]
    cores  = [_cor_barra(m) for m in medias]

    fig, ax = plt.subplots(figsize=(12, 8), facecolor=COR_FUNDO)
    ax.set_facecolor(COR_PAINEL)

    bars = ax.barh(nomes, medias, color=cores, edgecolor='#313244', linewidth=0.5)

    # Linha de aprovação
    ax.axvline(x=6.0, color='#f38ba8', linestyle='--', linewidth=1.2,
               label='Mínimo aprovação (6.0)')
    ax.axvline(x=7.0, color='#a6e3a1', linestyle=':', linewidth=1.0,
               label='Aprovado com folga (7.0)')

    # Rótulos nos valores
    for bar, media in zip(bars, medias):
        ax.text(media + 0.1, bar.get_y() + bar.get_height() / 2,
                f'{media:.1f}', va='center', ha='left',
                color=COR_TEXTO, fontsize=8)

    ax.set_xlabel('Média', color=COR_TEXTO)
    ax.set_title('Médias Individuais dos Alunos', color=COR_TEXTO,
                 fontsize=13, fontweight='bold')
    ax.tick_params(colors=COR_TEXTO, labelsize=8)
    ax.spines[:].set_color(COR_GRADE)
    ax.set_xlim(0, 11)
    ax.legend(facecolor='#313244', labelcolor=COR_TEXTO, fontsize=8)

    # Legenda de cores
    patches = [
        mpatches.Patch(color=COR_APROVADO,  label='Aprovado (≥ 7.0)'),
        mpatches.Patch(color=COR_RECUPERA,  label='Recuperação (5.0–6.9)'),
        mpatches.Patch(color=COR_REPROVADO, label='Reprovado (< 5.0)'),
    ]
    ax.legend(handles=patches, facecolor='#313244', labelcolor=COR_TEXTO,
              fontsize=8, loc='lower right')

    plt.tight_layout()
    plt.savefig(caminho, dpi=120, bbox_inches='tight', facecolor=COR_FUNDO)
    plt.close()
    print(f"  Gráfico salvo: {caminho}")


def grafico_distribuicao(percentuais: dict, caminho: str = 'grafico_distribuicao.png'):
    """Gráfico de pizza com a distribuição da turma por situação."""
    labels  = ['Aprovados', 'Recuperação', 'Reprovados']
    valores = [
        percentuais['n_aprovados'],
        percentuais['n_recuperacao'],
        percentuais['n_reprovados'],
    ]
    cores = [COR_APROVADO, COR_RECUPERA, COR_REPROVADO]

    fig, ax = plt.subplots(figsize=(7, 7), facecolor=COR_FUNDO)
    ax.set_facecolor(COR_PAINEL)

    wedges, texts, autotexts = ax.pie(
        valores,
        labels=labels,
        colors=cores,
        autopct='%1.1f%%',
        startangle=140,
        pctdistance=0.75,
        wedgeprops={'edgecolor': '#313244', 'linewidth': 1},
    )

    for t in texts:
        t.set_color(COR_TEXTO)
        t.set_fontsize(11)
    for at in autotexts:
        at.set_color('#1e1e2e')
        at.set_fontweight('bold')
        at.set_fontsize(10)

    ax.set_title('Distribuição da Turma por Situação',
                 color=COR_TEXTO, fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig(caminho, dpi=120, bbox_inches='tight', facecolor=COR_FUNDO)
    plt.close()
    print(f"  Gráfico salvo: {caminho}")


def grafico_histograma(analises: list, media_turma: float,
                       caminho: str = 'grafico_histograma.png'):
    """Histograma da distribuição das médias da turma."""
    medias = [a['media'] for a in analises]

    fig, ax = plt.subplots(figsize=(9, 5), facecolor=COR_FUNDO)
    ax.set_facecolor(COR_PAINEL)

    n, bins, patches = ax.hist(medias, bins=10, color='#89b4fa',
                                edgecolor='#313244', linewidth=0.8)

    # Colore as barras conforme a faixa
    for patch, left in zip(patches, bins[:-1]):
        if left >= 7.0:
            patch.set_facecolor(COR_APROVADO)
        elif left >= 5.0:
            patch.set_facecolor(COR_RECUPERA)
        else:
            patch.set_facecolor(COR_REPROVADO)

    # Linha da média
    ax.axvline(media_turma, color='#cba6f7', linestyle='--', linewidth=1.5,
               label=f'Média da turma ({media_turma:.2f})')
    ax.axvline(6.0, color='#f38ba8', linestyle=':', linewidth=1.2,
               label='Aprovação (6.0)')

    ax.set_xlabel('Média', color=COR_TEXTO)
    ax.set_ylabel('Quantidade de alunos', color=COR_TEXTO)
    ax.set_title('Histograma de Médias da Turma', color=COR_TEXTO,
                 fontsize=13, fontweight='bold')
    ax.tick_params(colors=COR_TEXTO)
    ax.spines[:].set_color(COR_GRADE)
    ax.legend(facecolor='#313244', labelcolor=COR_TEXTO, fontsize=9)

    plt.tight_layout()
    plt.savefig(caminho, dpi=120, bbox_inches='tight', facecolor=COR_FUNDO)
    plt.close()
    print(f"  Gráfico salvo: {caminho}")
