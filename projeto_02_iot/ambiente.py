"""
Módulo do Ambiente.
A classe Ambiente agrega os três sensores e fornece
uma visão unificada do estado do local monitorado.
"""

from sensores import SensorTemperatura, SensorUmidade, SensorLuminosidade


class Ambiente:
    """
    Representa o ambiente físico monitorado.
    Agrega os sensores e expõe o status geral do local.
    """

    def __init__(self, nome: str = 'Laboratório Principal'):
        self._nome = nome
        # Composição: Ambiente possui sensores
        self._sensores = [
            SensorTemperatura(),
            SensorUmidade(),
            SensorLuminosidade(),
        ]

    # ── Getters ───────────────────────────────────────────────
    @property
    def nome(self) -> str:
        return self._nome

    @property
    def sensores(self) -> list:
        return self._sensores

    # ── Métodos ───────────────────────────────────────────────
    def realizar_leitura(self):
        """Dispara uma leitura em todos os sensores do ambiente."""
        for sensor in self._sensores:
            sensor.gerar_leitura()

    def sensores_em_alerta(self) -> list:
        """Retorna apenas os sensores que estão em estado crítico."""
        return [s for s in self._sensores if s.esta_em_alerta()]

    def esta_seguro(self) -> bool:
        """Retorna True somente se nenhum sensor estiver em alerta."""
        return len(self.sensores_em_alerta()) == 0

    def status_geral(self) -> str:
        return '✅ SEGURO' if self.esta_seguro() else '🚨 CRÍTICO'

    def exibir_leituras(self):
        """Exibe os valores atuais de cada sensor de forma formatada."""
        for sensor in self._sensores:
            print(f"     {sensor}")
