"""
Módulo de limpeza de texto.
Responsável por pré-processar os comentários antes da análise.
"""

import re
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Stopwords em português
STOPWORDS_PT = set(stopwords.words('portuguese'))


def remover_pontuacao(texto: str) -> str:
    """Remove toda pontuação do texto."""
    return texto.translate(str.maketrans('', '', string.punctuation))


def remover_numeros(texto: str) -> str:
    """Remove números do texto."""
    return re.sub(r'\d+', '', texto)


def converter_minusculo(texto: str) -> str:
    """Converte texto para letras minúsculas."""
    return texto.lower()


def remover_stopwords(tokens: list) -> list:
    """Remove palavras sem valor semântico (stopwords) da lista de tokens."""
    return [token for token in tokens if token not in STOPWORDS_PT and len(token) > 1]


def limpar_texto(texto: str) -> str:
    """
    Aplica o pipeline completo de limpeza em um texto:
    1. Converte para minúsculo
    2. Remove pontuação
    3. Remove números
    4. Remove espaços extras
    """
    texto = converter_minusculo(texto)
    texto = remover_pontuacao(texto)
    texto = remover_numeros(texto)
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto


def tokenizar(texto: str) -> list:
    """
    Tokeniza o texto limpo e remove stopwords.
    Retorna uma lista de tokens relevantes.
    """
    tokens = word_tokenize(texto, language='portuguese')
    tokens = remover_stopwords(tokens)
    return tokens
