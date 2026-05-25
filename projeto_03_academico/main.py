"""
Sistema Inteligente de Análise de Desempenho Acadêmico
Desafio 3 — Banco de Dados + Probabilidade + Estatística

Pipeline:
  1. Criação e população do banco SQLite
  2. Leitura e construção do DataFrame
  3. Estatísticas (NumPy + Pandas + statistics)
  4. Probabilidade de aprovação + análise preditiva
  5. Geração de gráficos (Matplotlib)
  6. Relatório inteligente (.txt)
"""

from banco import criar_tabela, popular_banco, buscar_todos
from estatisticas import construir_dataframe, calcular_estatisticas, melhor_e_pior_aluno
from probabilidade import analisar_todos, percentual_aprovacao, alunos_em_risco
from graficos import grafico_medias, grafico_distribuicao, grafico_histograma
from relatorio import gerar_relatorio

# ── Configurações ──────────────────────────────────────────────
ARQUIVO_RELATORIO = 'relatorio_academico.txt'


def exibir_tabela_alunos(alunos: list):
    """Exibe todos os alunos cadastrados no banco."""
    print(f"\n  {'ID':<4} {'Nome':<22} {'N1':>4} {'N2':>4} {'N3':>4} {'Média':>6}")
    print('  ' + '-' * 50)
    for a in alunos:
        print(f"  {a['id']:<4} {a['nome']:<22} "
              f"{a['nota1']:>4.1f} {a['nota2']:>4.1f} {a['nota3']:>4.1f} {a['media']:>6.2f}")


def exibir_estatisticas(stats: dict):
    """Exibe o resumo estatístico no terminal."""
    print('\n' + '─' * 55)
    print('  ESTATÍSTICAS DA TURMA')
    print('─' * 55)
    print(f"  Média geral     : {stats['media_turma']}")
    print(f"  Mediana         : {stats['mediana']}")
    print(f"  Moda            : {stats['moda']}")
    print(f"  Variância       : {stats['variancia']}")
    print(f"  Desvio padrão   : {stats['desvio_padrao']}")
    print(f"  Maior média     : {stats['maior_media']}")
    print(f"  Menor média     : {stats['menor_media']}")
    print('\n  Describe (Pandas):')
    print(stats['describe'].to_string(name=True))


def exibir_probabilidades(analises: list, percentuais: dict):
    """Exibe as probabilidades de aprovação de cada aluno."""
    print('\n' + '─' * 55)
    print('  PROBABILIDADE DE APROVAÇÃO POR ALUNO')
    print('─' * 55)
    for a in sorted(analises, key=lambda x: x['probabilidade_aprovacao'], reverse=True):
        barra = '█' * int(a['probabilidade_aprovacao'] / 5)
        print(f"  {a['nome']:<22} {barra:<20} {a['probabilidade_aprovacao']:>5.1f}% "
              f"| {a['situacao']}")

    print(f"\n  ✅ Aprovados   : {percentuais['n_aprovados']} ({percentuais['aprovados']}%)")
    print(f"  ⚠️  Recuperação : {percentuais['n_recuperacao']} ({percentuais['recuperacao']}%)")
    print(f"  ❌ Reprovados  : {percentuais['n_reprovados']} ({percentuais['reprovados']}%)")


def exibir_alunos_em_risco(em_risco: list):
    """Destaca alunos em risco de reprovação."""
    print('\n' + '─' * 55)
    print('  ALUNOS EM RISCO DE REPROVAÇÃO')
    print('─' * 55)
    if not em_risco:
        print('  Nenhum aluno em risco.')
        return
    for a in em_risco:
        print(f"  ⚠️  {a['nome']:<22} Média: {a['media']:.2f} | "
              f"Situação: {a['situacao']:<12} | {a['tendencia']}")


def main():
    print('=' * 55)
    print('  SISTEMA DE DESEMPENHO ACADÊMICO')
    print('=' * 55)

    # 1. Banco de dados
    print('\n[1/6] Criando e populando o banco de dados...')
    criar_tabela()
    popular_banco()
    alunos = buscar_todos()
    print(f'      {len(alunos)} alunos cadastrados.')
    exibir_tabela_alunos(alunos)

    # 2. DataFrame
    print('\n[2/6] Construindo DataFrame...')
    df = construir_dataframe(alunos)

    # 3. Estatísticas
    print('[3/6] Calculando estatísticas...')
    stats = calcular_estatisticas(df)
    exibir_estatisticas(stats)

    # 4. Probabilidade e análise preditiva
    print('\n[4/6] Calculando probabilidades...')
    analises    = analisar_todos(alunos)
    percentuais = percentual_aprovacao(analises)
    em_risco    = alunos_em_risco(analises)
    exibir_probabilidades(analises, percentuais)
    exibir_alunos_em_risco(em_risco)

    # 5. Gráficos
    print('\n[5/6] Gerando gráficos...')
    grafico_medias(analises)
    grafico_distribuicao(percentuais)
    grafico_histograma(analises, stats['media_turma'])

    # 6. Relatório
    print(f'\n[6/6] Gerando relatório em "{ARQUIVO_RELATORIO}"...')
    relatorio = gerar_relatorio(analises, stats, percentuais, em_risco, ARQUIVO_RELATORIO)
    print('\n' + '=' * 65)
    print(relatorio)
    print('=' * 55)
    print('\n  Arquivos gerados:')
    print(f'    📄 {ARQUIVO_RELATORIO}')
    print('    📊 grafico_medias.png')
    print('    📊 grafico_distribuicao.png')
    print('    📊 grafico_histograma.png')
    print('=' * 55)


if __name__ == '__main__':
    main()
