"""
Módulo de Monitoramento.
Responsável por executar o loop de simulação, registrar alertas
e exibir o dashboard no terminal a cada ciclo.
"""

import time
from ambiente import Ambiente


class Monitoramento:
    """
    Motor de monitoramento contínuo.
    Gerencia o ciclo de leituras, alertas e histórico global.
    """

    def __init__(self, ambiente: Ambiente, total_leituras: int = 50,
                 intervalo: float = 0.05):
        self._ambiente = ambiente
        self._total_leituras = total_leituras
        self._intervalo = intervalo          # segundos entre leituras (simulado)
        self._alertas = []                   # histórico de todos os alertas
        self._leitura_atual = 0

    # ── Getters ───────────────────────────────────────────────
    @property
    def alertas(self) -> list:
        return self._alertas

    @property
    def total_alertas(self) -> int:
        return len(self._alertas)

    # ── Métodos internos ──────────────────────────────────────
    def _registrar_alertas(self):
        """Coleta alertas dos sensores em estado crítico neste ciclo."""
        for sensor in self._ambiente.sensores_em_alerta():
            self._alertas.append({
                'leitura' : self._leitura_atual,
                'sensor'  : sensor.nome,
                'valor'   : sensor.valor_atual,
                'unidade' : sensor.unidade,
                'mensagem': sensor.mensagem_alerta(),
            })

    def _exibir_dashboard(self):
        """Imprime o dashboard do ciclo atual no terminal."""
        print(f"\n  ┌─ Ciclo {self._leitura_atual:02}/{self._total_leituras} "
              f"── {self._ambiente.nome} ── {self._ambiente.status_geral()} ─┐")

        for sensor in self._ambiente.sensores:
            alerta_flag = ' ⚠' if sensor.esta_em_alerta() else '   '
            print(f"  │  {alerta_flag} {sensor.nome:<14} "
                  f"{sensor.valor_atual:>7.2f} {sensor.unidade:<4} "
                  f"│ {sensor.status()}")

        print(f"  │  Alertas acumulados: {self.total_alertas:<4}                     │")
        print(f"  └────────────────────────────────────────────────────┘")

        # Exibe mensagens de alerta deste ciclo
        for sensor in self._ambiente.sensores_em_alerta():
            print(f"     {sensor.mensagem_alerta()}")

    # ── Método principal ──────────────────────────────────────
    def executar(self):
        """
        Executa o loop completo de monitoramento com `total_leituras` ciclos.
        """
        print(f"\n  Iniciando monitoramento — {self._total_leituras} leituras programadas\n")

        for i in range(1, self._total_leituras + 1):
            self._leitura_atual = i
            self._ambiente.realizar_leitura()
            self._registrar_alertas()
            self._exibir_dashboard()
            time.sleep(self._intervalo)

        print(f"\n  Monitoramento encerrado. Total de alertas: {self.total_alertas}")
