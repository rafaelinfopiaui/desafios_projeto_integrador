"""
Módulo de estatísticas textuais.
Gera métricas sobre os comentários analisados.
"""

from collections import Counter


def palavras_mais_usadas(lista_tokens: list, top_n: int = 10) -> list:
    """
    Recebe uma lista de listas de tokens e retorna
    as N palavras mais frequentes em todo o corpus.
    """
    todas_palavras = [token for tokens in lista_tokens for token in tokens]
    contagem = Counter(todas_palavras)
    return contagem.most_common(top_n)


def calcular_porcentagem_satisfacao(resultados: list) -> float:
    """
    Calcula a porcentagem de comentários positivos
    em relação ao total.
    """
    total = len(resultados)
    if total == 0:
        return 0.0
    positivos = sum(1 for r in resultados if r['sentimento'] == 'Positivo')
    return (positivos / total) * 100


def contar_por_sentimento(resultados: list) -> dict:
    """
    Retorna a contagem de comentários por categoria de sentimento.
    """
    contagem = {'Positivo': 0, 'Negativo': 0, 'Neutro': 0}
    for r in resultados:
        contagem[r['sentimento']] += 1
    return contagem


def media_score(resultados: list) -> float:
    """
    Calcula o score médio de sentimento de todos os comentários.
    """
    if not resultados:
        return 0.0
    total = sum(r['score'] for r in resultados)
    return total / len(resultados)


def identificar_principais_reclamacoes(resultados: list, top_n: int = 5) -> list:
    """
    Identifica as palavras mais frequentes nos comentários negativos,
    representando as principais reclamações.
    """
    tokens_negativos = [
        token
        for r in resultados
        if r['sentimento'] == 'Negativo'
        for token in r['tokens']
    ]
    contagem = Counter(tokens_negativos)
    return contagem.most_common(top_n)
