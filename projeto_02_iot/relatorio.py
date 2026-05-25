"""
Módulo de Relatório Final.
Calcula estatísticas das leituras e gera o relatório em arquivo .txt.
Também gera gráfico com matplotlib.
"""

from datetime import datetime
from collections import Counter
import matplotlib
matplotlib.use('Agg')   # backend sem janela (compatível com servidor)
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def calcular_estatisticas(sensores: list) -> dict:
    """
    Calcula média, maior e menor valor para cada sensor.
    Recebe a lista de objetos Sensor após a simulação.
    """
    stats = {}
    for sensor in sensores:
        valores = [r['valor'] for r in sensor.historico]
        if valores:
            stats[sensor.nome] = {
                'unidade': sensor.unidade,
                'media'  : round(sum(valores) / len(valores), 2),
                'maximo' : max(valores),
                'minimo' : min(valores),
                'total'  : len(valores),
            }
    return stats


def gerar_grafico(sensores: list, caminho: str = 'grafico_sensores.png'):
    """
    Gera um gráfico de linhas com a evolução das leituras de cada sensor.
    Salva como arquivo PNG.
    """
    fig, axes = plt.subplots(3, 1, figsize=(12, 9), facecolor='#1e1e2e')
    fig.suptitle('Monitoramento IoT — Histórico de Leituras',
                 color='white', fontsize=14, fontweight='bold', y=0.98)

    cores = ['#f38ba8', '#89dceb', '#a6e3a1']
    nomes = [s.nome for s in sensores]

    for ax, sensor, cor in zip(axes, sensores, cores):
        valores = [r['valor'] for r in sensor.historico]
        ciclos  = list(range(1, len(valores) + 1))

        ax.set_facecolor('#181825')
        ax.plot(ciclos, valores, color=cor, linewidth=1.5, alpha=0.9)
        ax.fill_between(ciclos, valores, alpha=0.15, color=cor)

        # Linhas de limite crítico
        ax.axhline(sensor.limite_baixo, color='#fab387', linestyle='--',
                   linewidth=0.8, label=f'Mín. crítico ({sensor.limite_baixo})')
        ax.axhline(sensor.limite_alto, color='#f38ba8', linestyle='--',
                   linewidth=0.8, label=f'Máx. crítico ({sensor.limite_alto})')

        ax.set_ylabel(f'{sensor.nome} ({sensor.unidade})', color='white', fontsize=9)
        ax.tick_params(colors='#cdd6f4', labelsize=8)
        ax.spines[:].set_color('#45475a')
        ax.legend(fontsize=7, facecolor='#313244', labelcolor='#cdd6f4',
                  loc='upper right', framealpha=0.7)

        # Média
        media = sum(valores) / len(valores)
        ax.axhline(media, color='#cba6f7', linestyle=':', linewidth=1,
                   label=f'Média ({media:.1f})')

    axes[-1].set_xlabel('Ciclo de leitura', color='white', fontsize=9)
    plt.tight_layout()
    plt.savefig(caminho, dpi=120, bbox_inches='tight', facecolor='#1e1e2e')
    plt.close()
    print(f"  Gráfico salvo em: {caminho}")


def gerar_relatorio(sensores: list, alertas: list,
                    caminho: str = 'relatorio_iot.txt') -> str:
    """
    Gera o relatório final em arquivo .txt com estatísticas completas.
    """
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    stats = calcular_estatisticas(sensores)
    contagem_alertas = Counter(a['sensor'] for a in alertas)

    linhas = []
    linhas.append('=' * 60)
    linhas.append('       RELATÓRIO FINAL — MONITORAMENTO IoT')
    linhas.append(f'       Gerado em: {agora}')
    linhas.append('=' * 60)
    linhas.append('')

    # Resumo por sensor
    for nome, s in stats.items():
        linhas.append(f'[ {nome.upper()} ]')
        linhas.append(f"  Leituras realizadas : {s['total']}")
        linhas.append(f"  Valor médio         : {s['media']} {s['unidade']}")
        linhas.append(f"  Maior valor         : {s['maximo']} {s['unidade']}")
        linhas.append(f"  Menor valor         : {s['minimo']} {s['unidade']}")
        linhas.append(f"  Alertas gerados     : {contagem_alertas.get(nome, 0)}")
        linhas.append('')

    # Total de alertas
    linhas.append('[ ALERTAS ]')
    linhas.append(f'  Total de alertas    : {len(alertas)}')
    linhas.append('')

    if alertas:
        linhas.append('  Registro dos alertas:')
        for a in alertas:
            linhas.append(f"  Ciclo {a['leitura']:02} | {a['mensagem']}")
    else:
        linhas.append('  Nenhum alerta registrado.')

    linhas.append('')
    linhas.append('=' * 60)
    linhas.append('         CONCLUSÃO')
    linhas.append('=' * 60)

    total_ciclos = stats[list(stats.keys())[0]]['total'] if stats else 0
    taxa = (len(alertas) / (total_ciclos * len(sensores)) * 100) if total_ciclos else 0
    if taxa < 10:
        conclusao = 'Ambiente operando dentro dos parâmetros normais.'
    elif taxa < 30:
        conclusao = 'Ambiente com ocorrências moderadas. Monitoramento recomendado.'
    else:
        conclusao = 'Ambiente crítico. Intervenção necessária.'

    linhas.append(f'  Taxa de alertas: {taxa:.1f}%')
    linhas.append(f'  {conclusao}')
    linhas.append('=' * 60)

    conteudo = '\n'.join(linhas)
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)

    return conteudo
