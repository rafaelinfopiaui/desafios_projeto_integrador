"""
Módulo de Relatório Inteligente.
Consolida estatísticas, probabilidades e análise preditiva
em um relatório completo salvo em .txt.
"""

from datetime import datetime


def gerar_relatorio(analises: list, stats: dict, percentuais: dict,
                    em_risco: list, caminho: str = 'relatorio_academico.txt') -> str:
    """
    Gera o relatório completo de desempenho acadêmico.
    """
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    melhor = max(analises, key=lambda a: a['media'])
    pior   = min(analises, key=lambda a: a['media'])

    linhas = []

    # ── Cabeçalho ───────────────────────────────────────────
    linhas.append('=' * 65)
    linhas.append('       RELATÓRIO INTELIGENTE DE DESEMPENHO ACADÊMICO')
    linhas.append(f'       Gerado em: {agora}')
    linhas.append('=' * 65)
    linhas.append('')

    # ── Estatísticas da Turma ────────────────────────────────
    linhas.append('[ ESTATÍSTICAS DA TURMA ]')
    linhas.append(f"  Total de alunos     : {len(analises)}")
    linhas.append(f"  Média geral         : {stats['media_turma']}")
    linhas.append(f"  Mediana             : {stats['mediana']}")
    linhas.append(f"  Moda                : {stats['moda']}")
    linhas.append(f"  Variância           : {stats['variancia']}")
    linhas.append(f"  Desvio padrão       : {stats['desvio_padrao']}")
    linhas.append(f"  Maior média         : {stats['maior_media']}")
    linhas.append(f"  Menor média         : {stats['menor_media']}")
    linhas.append('')

    # ── Distribuição ─────────────────────────────────────────
    linhas.append('[ DISTRIBUIÇÃO DA TURMA ]')
    linhas.append(f"  ✅ Aprovados         : {percentuais['n_aprovados']} alunos ({percentuais['aprovados']}%)")
    linhas.append(f"  ⚠️  Recuperação       : {percentuais['n_recuperacao']} alunos ({percentuais['recuperacao']}%)")
    linhas.append(f"  ❌ Reprovados        : {percentuais['n_reprovados']} alunos ({percentuais['reprovados']}%)")
    linhas.append('')

    # ── Destaques ────────────────────────────────────────────
    linhas.append('[ DESTAQUES ]')
    linhas.append(f"  🏆 Melhor aluno  : {melhor['nome']} — média {melhor['media']:.2f} | {melhor['tendencia']}")
    linhas.append(f"  📉 Pior aluno    : {pior['nome']} — média {pior['media']:.2f} | {pior['tendencia']}")
    linhas.append('')

    # ── Alunos em Risco ──────────────────────────────────────
    linhas.append('[ ANÁLISE PREDITIVA — ALUNOS EM RISCO ]')
    if em_risco:
        for a in em_risco:
            linhas.append(
                f"  {a['nome']:<22} "
                f"Média: {a['media']:.1f} | "
                f"Situação: {a['situacao']:<12} | "
                f"Prob. aprovação: {a['probabilidade_aprovacao']:>5.1f}% | "
                f"{a['tendencia']}"
            )
    else:
        linhas.append('  Nenhum aluno em risco de reprovação.')
    linhas.append('')

    # ── Análise Individual Completa ──────────────────────────
    linhas.append('=' * 65)
    linhas.append('       ANÁLISE INDIVIDUAL COMPLETA')
    linhas.append('=' * 65)
    linhas.append(
        f"  {'Nome':<22} {'N1':>4} {'N2':>4} {'N3':>4} "
        f"{'Média':>6}  {'Situação':<12}  {'Prob.%':>6}  Tendência"
    )
    linhas.append('  ' + '-' * 85)

    for a in sorted(analises, key=lambda x: x['media'], reverse=True):
        linhas.append(
            f"  {a['nome']:<22} "
            f"{a['nota1']:>4.1f} {a['nota2']:>4.1f} {a['nota3']:>4.1f} "
            f"{a['media']:>6.2f}  "
            f"{a['situacao']:<12}  "
            f"{a['probabilidade_aprovacao']:>6.1f}%  "
            f"{a['tendencia']}"
        )

    linhas.append('')

    # ── Conclusão ────────────────────────────────────────────
    linhas.append('=' * 65)
    linhas.append('       CONCLUSÃO E TENDÊNCIA DA TURMA')
    linhas.append('=' * 65)

    media = stats['media_turma']
    if media >= 7.0:
        avaliacao = 'Turma com desempenho EXCELENTE.'
    elif media >= 6.0:
        avaliacao = 'Turma com desempenho BOM. Atenção aos alunos em risco.'
    elif media >= 5.0:
        avaliacao = 'Turma com desempenho REGULAR. Intervenção recomendada.'
    else:
        avaliacao = 'Turma com desempenho CRÍTICO. Revisão pedagógica necessária.'

    linhas.append(f'  Média geral: {media:.2f} — {avaliacao}')
    linhas.append(f'  Taxa de aprovação: {percentuais["aprovados"]}%')
    linhas.append(f'  Alunos em risco: {len(em_risco)}')
    linhas.append('=' * 65)

    conteudo = '\n'.join(linhas)
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)

    return conteudo
