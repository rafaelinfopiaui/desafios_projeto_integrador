"""
Módulo de Estatística Computacional.
Calcula média, mediana, moda, variância e desvio padrão
da turma utilizando NumPy, Pandas e statistics.
"""

import numpy as np
import pandas as pd
import statistics


def construir_dataframe(alunos: list) -> pd.DataFrame:
    """Converte a lista de dicionários em um DataFrame Pandas."""
    return pd.DataFrame(alunos)


def calcular_estatisticas(df: pd.DataFrame) -> dict:
    """
    Calcula as principais métricas estatísticas da turma
    sobre as médias individuais dos alunos.

    Utiliza:
      - NumPy  → média, variância, desvio padrão
      - Pandas → mediana, describe
      - statistics → moda
    """
    medias = df['media'].values  # array NumPy

    # Moda (statistics — retorna o valor mais frequente)
    # Arredondamos para 1 casa para aumentar a chance de repetição
    medias_arredondadas = [round(m, 1) for m in medias]
    try:
        moda = statistics.mode(medias_arredondadas)
    except statistics.StatisticsError:
        moda = medias_arredondadas[0]   # sem moda única → primeiro valor

    return {
        'media_turma'   : round(float(np.mean(medias)), 2),
        'mediana'       : round(float(np.median(medias)), 2),
        'moda'          : moda,
        'variancia'     : round(float(np.var(medias)), 2),
        'desvio_padrao' : round(float(np.std(medias)), 2),
        'maior_media'   : round(float(np.max(medias)), 2),
        'menor_media'   : round(float(np.min(medias)), 2),
        'describe'      : df['media'].describe().round(2),
    }


def alunos_abaixo_da_media(df: pd.DataFrame, media_turma: float) -> pd.DataFrame:
    """Retorna apenas os alunos com média abaixo da média da turma."""
    return df[df['media'] < media_turma][['nome', 'media']].sort_values('media')


def melhor_e_pior_aluno(df: pd.DataFrame) -> tuple:
    """Retorna (melhor_aluno, pior_aluno) como dicionários."""
    melhor = df.loc[df['media'].idxmax()].to_dict()
    pior   = df.loc[df['media'].idxmin()].to_dict()
    return melhor, pior
