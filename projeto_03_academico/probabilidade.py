"""
Módulo de Probabilidade e Análise Preditiva.
Calcula a chance de aprovação/reprovação de cada aluno
e identifica aqueles em risco com base na tendência de notas.
"""

import numpy as np

# Critério de aprovação: média >= 6.0
MEDIA_APROVACAO = 6.0

# Faixas de risco definidas por média
FAIXA_APROVADO      = (7.0, 10.0)   # aprovado com folga
FAIXA_RECUPERACAO   = (5.0,  6.9)   # zona de risco
FAIXA_REPROVADO     = (0.0,  4.9)   # reprovado


def calcular_probabilidade_aprovacao(nota1: float, nota2: float, nota3: float) -> float:
    """
    Calcula a probabilidade de aprovação com base nas três notas.

    Lógica:
      - Parte da média simples das notas (peso base).
      - Aplica um bônus/penalidade pela tendência (nota3 > nota1 = melhora).
      - Normaliza entre 0% e 100%.
    """
    media = (nota1 + nota2 + nota3) / 3.0

    # Tendência: diferença entre última e primeira nota
    tendencia = nota3 - nota1

    # Score ponderado: média tem peso maior que a tendência
    score = (media * 0.80) + (tendencia * 0.20)

    # Mapeia score (0–10) para probabilidade (0–100%)
    probabilidade = (score / 10.0) * 100.0

    # Garante faixa válida
    return round(max(0.0, min(100.0, probabilidade)), 1)


def classificar_situacao(media: float) -> str:
    """Classifica o aluno em Aprovado, Recuperação ou Reprovado."""
    if media >= FAIXA_APROVADO[0]:
        return 'Aprovado'
    elif media >= FAIXA_RECUPERACAO[0]:
        return 'Recuperação'
    else:
        return 'Reprovado'


def analisar_tendencia(nota1: float, nota2: float, nota3: float) -> str:
    """
    Identifica a tendência de desempenho do aluno ao longo das provas.
    """
    delta = nota3 - nota1
    if delta > 1.5:
        return '📈 Crescente'
    elif delta < -1.5:
        return '📉 Decrescente'
    else:
        return '➡️  Estável'


def analisar_todos(alunos: list) -> list:
    """
    Aplica a análise completa (probabilidade + situação + tendência)
    para cada aluno da lista.
    Retorna a lista enriquecida com os campos calculados.
    """
    resultado = []
    for a in alunos:
        prob      = calcular_probabilidade_aprovacao(a['nota1'], a['nota2'], a['nota3'])
        situacao  = classificar_situacao(a['media'])
        tendencia = analisar_tendencia(a['nota1'], a['nota2'], a['nota3'])

        resultado.append({
            **a,
            'probabilidade_aprovacao': prob,
            'situacao'               : situacao,
            'tendencia'              : tendencia,
        })

    return resultado


def percentual_aprovacao(analises: list) -> dict:
    """Retorna os percentuais de aprovados, em recuperação e reprovados."""
    total = len(analises)
    if total == 0:
        return {}

    aprovados    = sum(1 for a in analises if a['situacao'] == 'Aprovado')
    recuperacao  = sum(1 for a in analises if a['situacao'] == 'Recuperação')
    reprovados   = sum(1 for a in analises if a['situacao'] == 'Reprovado')

    return {
        'aprovados'   : round((aprovados   / total) * 100, 1),
        'recuperacao' : round((recuperacao / total) * 100, 1),
        'reprovados'  : round((reprovados  / total) * 100, 1),
        'n_aprovados'   : aprovados,
        'n_recuperacao' : recuperacao,
        'n_reprovados'  : reprovados,
    }


def alunos_em_risco(analises: list) -> list:
    """Retorna alunos em recuperação ou reprovados, ordenados pela probabilidade."""
    em_risco = [
        a for a in analises
        if a['situacao'] in ('Recuperação', 'Reprovado')
    ]
    return sorted(em_risco, key=lambda x: x['probabilidade_aprovacao'])
