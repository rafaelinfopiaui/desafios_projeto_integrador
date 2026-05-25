"""
Módulo de sensores IoT.
Define a hierarquia de classes: Sensor (base) →
SensorTemperatura, SensorUmidade, SensorLuminosidade.

Aplica: herança, encapsulamento e métodos polimórficos.
"""

import random
from datetime import datetime


class Sensor:
    """
    Classe base para todos os sensores.
    Encapsula atributos comuns e define a interface pública.
    """

    def __init__(self, nome: str, unidade: str, minimo: float, maximo: float,
                 limite_critico_baixo: float, limite_critico_alto: float):
        # Atributos encapsulados (convenção _atributo)
        self._nome = nome
        self._unidade = unidade
        self._minimo = minimo          # mínimo físico do sensor
        self._maximo = maximo          # máximo físico do sensor
        self._limite_baixo = limite_critico_baixo
        self._limite_alto = limite_critico_alto
        self._valor_atual = None
        self._historico = []           # lista de dicionários com leitura + timestamp

    # ── Getters ───────────────────────────────────────────────
    @property
    def nome(self) -> str:
        return self._nome

    @property
    def unidade(self) -> str:
        return self._unidade

    @property
    def valor_atual(self) -> float:
        return self._valor_atual

    @property
    def historico(self) -> list:
        return self._historico

    @property
    def limite_baixo(self) -> float:
        return self._limite_baixo

    @property
    def limite_alto(self) -> float:
        return self._limite_alto

    # ── Métodos principais ────────────────────────────────────
    def gerar_leitura(self) -> float:
        """
        Gera um valor aleatório dentro da faixa física do sensor.
        Subclasses podem sobrescrever para comportamentos específicos.
        """
        self._valor_atual = round(random.uniform(self._minimo, self._maximo), 2)
        self._registrar_historico()
        return self._valor_atual

    def _registrar_historico(self):
        """Salva a leitura atual com timestamp no histórico (encapsulado)."""
        self._historico.append({
            'sensor'   : self._nome,
            'valor'    : self._valor_atual,
            'unidade'  : self._unidade,
            'timestamp': datetime.now().strftime('%H:%M:%S'),
        })

    def esta_em_alerta(self) -> bool:
        """Retorna True se o valor atual estiver fora dos limites críticos."""
        if self._valor_atual is None:
            return False
        return self._valor_atual < self._limite_baixo or self._valor_atual > self._limite_alto

    def mensagem_alerta(self) -> str:
        """Retorna a mensagem de alerta adequada (polimorfismo nas subclasses)."""
        return f"ALERTA: {self._nome} fora do limite! Valor: {self._valor_atual} {self._unidade}"

    def status(self) -> str:
        """Retorna 'CRÍTICO' ou 'NORMAL' com base no valor atual."""
        return 'CRÍTICO' if self.esta_em_alerta() else 'NORMAL'

    def __str__(self) -> str:
        valor = f"{self._valor_atual} {self._unidade}" if self._valor_atual is not None else "—"
        return f"[{self._nome}] Valor: {valor} | Status: {self.status()}"


# ─────────────────────────────────────────────────────────────
class SensorTemperatura(Sensor):
    """
    Sensor de temperatura ambiente.
    Faixa: 10°C a 45°C | Limites críticos: < 15°C ou > 35°C
    """

    def __init__(self):
        super().__init__(
            nome='Temperatura',
            unidade='°C',
            minimo=10.0,
            maximo=45.0,
            limite_critico_baixo=15.0,
            limite_critico_alto=35.0,
        )

    def mensagem_alerta(self) -> str:
        if self._valor_atual > self._limite_alto:
            return f"🌡️  ALERTA: Temperatura ALTA — {self._valor_atual}°C (máx. {self._limite_alto}°C)"
        return f"🌡️  ALERTA: Temperatura BAIXA — {self._valor_atual}°C (mín. {self._limite_baixo}°C)"


# ─────────────────────────────────────────────────────────────
class SensorUmidade(Sensor):
    """
    Sensor de umidade relativa do ar.
    Faixa: 20% a 100% | Limites críticos: < 30% ou > 85%
    """

    def __init__(self):
        super().__init__(
            nome='Umidade',
            unidade='%',
            minimo=20.0,
            maximo=100.0,
            limite_critico_baixo=30.0,
            limite_critico_alto=85.0,
        )

    def mensagem_alerta(self) -> str:
        if self._valor_atual > self._limite_alto:
            return f"💧 ALERTA: Umidade CRÍTICA (alta) — {self._valor_atual}% (máx. {self._limite_alto}%)"
        return f"💧 ALERTA: Umidade CRÍTICA (baixa) — {self._valor_atual}% (mín. {self._limite_baixo}%)"


# ─────────────────────────────────────────────────────────────
class SensorLuminosidade(Sensor):
    """
    Sensor de luminosidade.
    Faixa: 0 a 1000 lux | Limites críticos: < 50 lux ou > 900 lux
    """

    def __init__(self):
        super().__init__(
            nome='Luminosidade',
            unidade='lux',
            minimo=0.0,
            maximo=1000.0,
            limite_critico_baixo=50.0,
            limite_critico_alto=900.0,
        )

    def mensagem_alerta(self) -> str:
        if self._valor_atual < self._limite_baixo:
            return f"💡 ALERTA: Ambiente ESCURO — {self._valor_atual} lux (mín. {self._limite_baixo} lux)"
        return f"💡 ALERTA: Luminosidade EXCESSIVA — {self._valor_atual} lux (máx. {self._limite_alto} lux)"
