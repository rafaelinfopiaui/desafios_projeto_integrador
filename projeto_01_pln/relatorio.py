"""
Módulo de geração de relatório final.
Salva os resultados completos da análise em arquivo de texto.
"""

from datetime import datetime


def gerar_relatorio(resultados: list, estatisticas: dict, caminho: str = 'resultados.txt'):
    """
    Gera o relatório completo da análise de sentimentos
    e salva em arquivo .txt.
    """
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    linhas = []

    # Cabeçalho
    linhas.append('=' * 60)
    linhas.append('       RELATÓRIO DE ANÁLISE DE SENTIMENTOS')
    linhas.append(f'       Gerado em: {agora}')
    linhas.append('=' * 60)
    linhas.append('')

    # Resumo geral
    linhas.append('[ RESUMO GERAL ]')
    linhas.append(f"  Total de comentários analisados : {estatisticas['total']}")
    linhas.append(f"  Comentários positivos           : {estatisticas['contagem']['Positivo']}")
    linhas.append(f"  Comentários negativos           : {estatisticas['contagem']['Negativo']}")
    linhas.append(f"  Comentários neutros             : {estatisticas['contagem']['Neutro']}")
    linhas.append(f"  Porcentagem de satisfação       : {estatisticas['satisfacao']:.1f}%")
    linhas.append(f"  Score médio de sentimento       : {estatisticas['media_score']:.2f}")
    linhas.append('')

    # Palavras mais usadas
    linhas.append('[ PALAVRAS MAIS UTILIZADAS ]')
    for i, (palavra, freq) in enumerate(estatisticas['palavras_top'], 1):
        linhas.append(f"  {i:2}. {palavra:<20} → {freq}x")
    linhas.append('')

    # Principais reclamações
    linhas.append('[ PRINCIPAIS RECLAMAÇÕES (palavras em comentários negativos) ]')
    if estatisticas['reclamacoes']:
        for i, (palavra, freq) in enumerate(estatisticas['reclamacoes'], 1):
            linhas.append(f"  {i}. {palavra:<20} → {freq}x")
    else:
        linhas.append('  Nenhum comentário negativo encontrado.')
    linhas.append('')

    # Conclusão
    satisfacao = estatisticas['satisfacao']
    if satisfacao >= 70:
        conclusao = 'Os clientes estão majoritariamente satisfeitos com o serviço.'
    elif satisfacao >= 40:
        conclusao = 'O nível de satisfação é moderado. Há espaço significativo para melhorias.'
    else:
        conclusao = 'O nível de satisfação é baixo. Atenção urgente aos pontos negativos.'

    linhas.append('[ CONCLUSÃO ]')
    linhas.append(f'  {conclusao}')
    linhas.append('')

    # Detalhe por comentário
    linhas.append('=' * 60)
    linhas.append('       ANÁLISE INDIVIDUAL DOS COMENTÁRIOS')
    linhas.append('=' * 60)
    for i, r in enumerate(resultados, 1):
        linhas.append(f"\n  [{i:02}] {r['original']}")
        linhas.append(f"       Sentimento : {r['sentimento']}")
        linhas.append(f"       Nível      : {r['nivel']}")
        linhas.append(f"       Score      : {r['score']:+d}")
        linhas.append(f"       Tokens     : {', '.join(r['tokens'][:8])}")

    linhas.append('')
    linhas.append('=' * 60)
    linhas.append('              FIM DO RELATÓRIO')
    linhas.append('=' * 60)

    conteudo = '\n'.join(linhas)

    # Salva em arquivo
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)

    return conteudo
