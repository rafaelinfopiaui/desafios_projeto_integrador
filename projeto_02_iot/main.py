"""
Sistema Inteligente de Monitoramento de Ambiente — IoT
Desafio 2 — Sistemas Embarcados e IoT

Arquitetura de classes:
  Sensor (base)
    ├── SensorTemperatura
    ├── SensorUmidade
    └── SensorLuminosidade
  Ambiente   → agrega os três sensores
  Monitoramento → executa o loop de simulação
"""

from ambiente import Ambiente
from monitoramento import Monitoramento
from relatorio import gerar_relatorio, gerar_grafico

# ── Configurações ──────────────────────────────────────────────
TOTAL_LEITURAS      = 50
INTERVALO_SEGUNDOS  = 0.05          # velocidade da simulação
ARQUIVO_RELATORIO   = 'relatorio_iot.txt'
ARQUIVO_GRAFICO     = 'grafico_sensores.png'


def main():
    print('=' * 60)
    print('  SISTEMA DE MONITORAMENTO DE AMBIENTE — IoT')
    print('=' * 60)
    print(f'  Sensores  : Temperatura | Umidade | Luminosidade')
    print(f'  Leituras  : {TOTAL_LEITURAS} ciclos')
    print(f'  Limites   : Temp 15–35°C | Umidade 30–85% | Luz 50–900 lux')

    # 1. Instancia o ambiente e o motor de monitoramento
    ambiente     = Ambiente(nome='Laboratório IoT')
    monitoramento = Monitoramento(
        ambiente=ambiente,
        total_leituras=TOTAL_LEITURAS,
        intervalo=INTERVALO_SEGUNDOS,
    )

    # 2. Executa a simulação
    monitoramento.executar()

    # 3. Gera gráfico
    print('\n[1/2] Gerando gráfico...')
    gerar_grafico(ambiente.sensores, caminho=ARQUIVO_GRAFICO)

    # 4. Gera relatório
    print('[2/2] Gerando relatório...')
    relatorio = gerar_relatorio(
        sensores=ambiente.sensores,
        alertas=monitoramento.alertas,
        caminho=ARQUIVO_RELATORIO,
    )

    # 5. Exibe resumo no terminal
    print('\n' + '=' * 60)
    print('  RELATÓRIO FINAL')
    print('=' * 60)
    print(relatorio)
    print(f'\n  Arquivos gerados:')
    print(f'    📄 {ARQUIVO_RELATORIO}')
    print(f'    📊 {ARQUIVO_GRAFICO}')
    print('=' * 60)


if __name__ == '__main__':
    main()
