"""
Sistema Inteligente de Análise de Comentários de Clientes
Desafio 1 — Processamento de Linguagem Natural (PLN)

Pipeline:
  1. Leitura dos comentários
  2. Limpeza e tokenização
  3. Classificação de sentimento
  4. Estatísticas textuais
  5. Geração do relatório final
"""

import os
from limpeza import limpar_texto, tokenizar
from sentimento import classificar_sentimento, nivel_satisfacao
from estatisticas import (
    palavras_mais_usadas,
    calcular_porcentagem_satisfacao,
    contar_por_sentimento,
    media_score,
    identificar_principais_reclamacoes,
)
from relatorio import gerar_relatorio


# ── Configurações ─────────────────────────────────────────────
ARQUIVO_COMENTARIOS = 'comentarios.txt'
ARQUIVO_RESULTADOS  = 'resultados.txt'


def ler_comentarios(caminho: str) -> list:
    """Lê o arquivo de comentários e retorna uma lista de strings."""
    if not os.path.exists(caminho):
        raise FileNotFoundError(f"Arquivo '{caminho}' não encontrado.")
    with open(caminho, 'r', encoding='utf-8') as f:
        linhas = [l.strip() for l in f if l.strip()]
    return linhas


def processar_comentario(comentario: str) -> dict:
    """
    Processa um único comentário aplicando todo o pipeline de PLN.
    Retorna um dicionário com os resultados.
    """
    texto_limpo   = limpar_texto(comentario)
    tokens        = tokenizar(texto_limpo)
    sentimento, score = classificar_sentimento(tokens)
    nivel         = nivel_satisfacao(score)

    return {
        'original'  : comentario,
        'limpo'     : texto_limpo,
        'tokens'    : tokens,
        'sentimento': sentimento,
        'score'     : score,
        'nivel'     : nivel,
    }


def exibir_progresso(resultados: list):
    """Imprime no terminal uma prévia dos resultados individuais."""
    print('\n' + '─' * 60)
    print('  ANÁLISE INDIVIDUAL DOS COMENTÁRIOS')
    print('─' * 60)

    icones = {'Positivo': '✅', 'Negativo': '❌', 'Neutro': '➖'}

    for i, r in enumerate(resultados, 1):
        icone = icones.get(r['sentimento'], '❓')
        print(f"\n  [{i:02}] {r['original']}")
        print(f"       {icone} {r['sentimento']} | Nível: {r['nivel']} | Score: {r['score']:+d}")


def exibir_estatisticas(estatisticas: dict):
    """Imprime o resumo estatístico no terminal."""
    c = estatisticas['contagem']
    print('\n' + '=' * 60)
    print('  ESTATÍSTICAS FINAIS')
    print('=' * 60)
    print(f"  Total de comentários : {estatisticas['total']}")
    print(f"  ✅ Positivos          : {c['Positivo']}")
    print(f"  ❌ Negativos          : {c['Negativo']}")
    print(f"  ➖ Neutros            : {c['Neutro']}")
    print(f"  📊 Satisfação geral   : {estatisticas['satisfacao']:.1f}%")
    print(f"  📈 Score médio        : {estatisticas['media_score']:.2f}")

    print('\n  🔤 Palavras mais usadas:')
    for palavra, freq in estatisticas['palavras_top']:
        barra = '█' * freq
        print(f"     {palavra:<18} {barra} ({freq}x)")

    if estatisticas['reclamacoes']:
        print('\n  ⚠️  Principais reclamações:')
        for palavra, freq in estatisticas['reclamacoes']:
            print(f"     {palavra:<18} ({freq}x)")

    print('=' * 60)


def main():
    print('=' * 60)
    print('  SISTEMA DE ANÁLISE DE COMENTÁRIOS — PLN')
    print('=' * 60)

    # 1. Leitura
    print('\n[1/4] Lendo comentários...')
    comentarios = ler_comentarios(ARQUIVO_COMENTARIOS)
    print(f"      {len(comentarios)} comentários carregados.")

    # 2. Processamento
    print('[2/4] Processando (limpeza + tokenização + sentimento)...')
    resultados = [processar_comentario(c) for c in comentarios]
    print('      Processamento concluído.')

    # 3. Estatísticas
    print('[3/4] Calculando estatísticas...')
    lista_tokens = [r['tokens'] for r in resultados]
    estatisticas = {
        'total'       : len(resultados),
        'contagem'    : contar_por_sentimento(resultados),
        'satisfacao'  : calcular_porcentagem_satisfacao(resultados),
        'media_score' : media_score(resultados),
        'palavras_top': palavras_mais_usadas(lista_tokens, top_n=10),
        'reclamacoes' : identificar_principais_reclamacoes(resultados, top_n=5),
    }

    # 4. Relatório
    print(f'[4/4] Gerando relatório em "{ARQUIVO_RESULTADOS}"...')
    gerar_relatorio(resultados, estatisticas, caminho=ARQUIVO_RESULTADOS)
    print('      Relatório salvo com sucesso.\n')

    # Exibição no terminal
    exibir_progresso(resultados)
    exibir_estatisticas(estatisticas)

    print(f'\n  📄 Relatório completo salvo em: {ARQUIVO_RESULTADOS}')
    print('=' * 60)


if __name__ == '__main__':
    main()
