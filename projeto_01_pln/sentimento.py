"""
Módulo de classificação de sentimento.
Utiliza listas de palavras positivas e negativas em português
para classificar cada comentário.
"""

# Palavras indicadoras de sentimento POSITIVO
PALAVRAS_POSITIVAS = {
    'gostei', 'excelente', 'ótimo', 'ótima', 'incrível', 'adorei',
    'satisfeito', 'satisfeita', 'parabéns', 'eficiente', 'rápido',
    'rápida', 'fácil', 'intuitivo', 'intuitiva', 'moderno', 'moderna',
    'qualidade', 'recomendo', 'superou', 'agradável', 'simpático',
    'simpáticos', 'prestativos', 'confiável', 'estável', 'bonita',
    'rapidez', 'valeu', 'bem', 'boa', 'bom', 'muito', 'bastante',
    'resolveu', 'funcionou', 'perfeito', 'perfeita', 'amei', 'top',
    'feliz', 'positivo', 'positiva', 'prazer', 'sucesso',
}

# Palavras indicadoras de sentimento NEGATIVO
PALAVRAS_NEGATIVAS = {
    'travou', 'péssima', 'péssimo', 'horrível', 'lento', 'lenta',
    'frustrado', 'frustrada', 'defeito', 'decepcionado', 'decepcionante',
    'decepcionada', 'problema', 'problemas', 'bugs', 'confuso', 'confusa',
    'caro', 'cara', 'ignorado', 'ignorada', 'demais', 'demorou',
    'nunca', 'não', 'ruim', 'mal', 'pior', 'trava', 'travam',
    'reclamação', 'reclamações', 'falha', 'falhou', 'erro', 'erros',
    'insatisfeito', 'insatisfeita', 'terrível', 'desagradável',
    'impossível', 'difícil', 'complicado', 'complicada',
}


def classificar_sentimento(tokens: list) -> tuple:
    """
    Classifica o sentimento de uma lista de tokens.

    Retorna uma tupla: (classificação, score)
    - classificação: 'Positivo', 'Negativo' ou 'Neutro'
    - score: diferença entre contagens (positivos - negativos)
    """
    score_positivo = sum(1 for token in tokens if token in PALAVRAS_POSITIVAS)
    score_negativo = sum(1 for token in tokens if token in PALAVRAS_NEGATIVAS)

    score = score_positivo - score_negativo

    if score > 0:
        classificacao = 'Positivo'
    elif score < 0:
        classificacao = 'Negativo'
    else:
        classificacao = 'Neutro'

    return classificacao, score


def nivel_satisfacao(score: int) -> str:
    """
    Retorna o nível de satisfação com base no score.
    """
    if score >= 3:
        return 'Muito Satisfeito'
    elif score == 2:
        return 'Satisfeito'
    elif score == 1:
        return 'Levemente Satisfeito'
    elif score == 0:
        return 'Indiferente'
    elif score == -1:
        return 'Levemente Insatisfeito'
    elif score == -2:
        return 'Insatisfeito'
    else:
        return 'Muito Insatisfeito'
