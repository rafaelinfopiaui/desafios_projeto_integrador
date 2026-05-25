"""
Módulo de Consultas.
Gerencia o ciclo de vida de uma consulta médica:
agendamento, cancelamento e conclusão.
"""
from __future__ import annotations

from datetime import datetime
from enum import Enum


class StatusConsulta(Enum):
    """Estados possíveis de uma consulta."""
    AGENDADA   = 'Agendada'
    REALIZADA  = 'Realizada'
    CANCELADA  = 'Cancelada'


class Consulta:
    """
    Representa uma consulta médica agendada entre
    um paciente e um médico em data/hora específicos.
    """

    _contador_id = 1

    def __init__(self, paciente, medico, data_hora: str,
                 motivo: str = 'Consulta de rotina', urgente: bool = False):
        self._id        = Consulta._contador_id
        Consulta._contador_id += 1
        self._paciente  = paciente
        self._medico    = medico
        self._data_hora = data_hora
        self._motivo    = motivo
        self._urgente   = urgente
        self._status    = StatusConsulta.AGENDADA
        self._observacao = ''

    # ── Getters ───────────────────────────────────────────────
    @property
    def id(self) -> int:
        return self._id

    @property
    def paciente(self):
        return self._paciente

    @property
    def medico(self):
        return self._medico

    @property
    def data_hora(self) -> str:
        return self._data_hora

    @property
    def motivo(self) -> str:
        return self._motivo

    @property
    def urgente(self) -> bool:
        return self._urgente

    @property
    def status(self) -> StatusConsulta:
        return self._status

    # ── Métodos ───────────────────────────────────────────────
    def cancelar(self, motivo_cancelamento: str = ''):
        """Cancela a consulta se ainda estiver agendada."""
        if self._status != StatusConsulta.AGENDADA:
            raise ValueError(f'Consulta {self._id} não pode ser cancelada '
                             f'(status atual: {self._status.value}).')
        self._status     = StatusConsulta.CANCELADA
        self._observacao = motivo_cancelamento

    def realizar(self, observacao: str = ''):
        """Marca a consulta como realizada e registra no histórico do paciente."""
        if self._status != StatusConsulta.AGENDADA:
            raise ValueError(f'Consulta {self._id} já foi {self._status.value.lower()}.')
        self._status     = StatusConsulta.REALIZADA
        self._observacao = observacao
        self._paciente.adicionar_registro(
            f'Consulta #{self._id} com Dr(a). {self._medico.nome} '
            f'({self._medico.especialidade}): {observacao or self._motivo}'
        )

    def exibir(self) -> str:
        urgencia = ' 🚨 URGENTE' if self._urgente else ''
        return (f"  Consulta #{self._id:03}{urgencia}\n"
                f"    Paciente   : {self._paciente.nome}\n"
                f"    Médico     : Dr(a). {self._medico.nome} ({self._medico.especialidade})\n"
                f"    Data/Hora  : {self._data_hora}\n"
                f"    Motivo     : {self._motivo}\n"
                f"    Status     : {self._status.value}"
                + (f"\n    Observação : {self._observacao}" if self._observacao else ''))

    def __str__(self) -> str:
        urgencia = ' 🚨' if self._urgente else ''
        return (f"#{self._id:03}{urgencia} | {self._paciente.nome:<22} "
                f"→ Dr(a). {self._medico.nome:<20} | "
                f"{self._data_hora} | {self._status.value}")
