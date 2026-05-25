"""
Módulo Hospital.
Classe central que gerencia pacientes, médicos, consultas
e a fila de emergência.
"""
from __future__ import annotations

from collections import deque
from consulta import Consulta, StatusConsulta
from pessoas import Paciente, Medico


class Hospital:
    """
    Classe principal do sistema hospitalar.
    Gerencia o cadastro de pacientes e médicos,
    o agendamento de consultas e a fila de emergência.
    """

    def __init__(self, nome: str):
        self._nome      = nome
        self._pacientes : list[Paciente] = []
        self._medicos   : list[Medico]   = []
        self._consultas : list[Consulta] = []
        self._fila_emergencia : deque    = deque()  # fila FIFO de emergências

    # ── Propriedades ──────────────────────────────────────────
    @property
    def nome(self) -> str:
        return self._nome

    # ── Cadastro ──────────────────────────────────────────────
    def cadastrar_paciente(self, paciente: Paciente):
        """Cadastra um novo paciente verificando CPF duplicado."""
        for p in self._pacientes:
            if p.get_cpf_completo() == paciente.get_cpf_completo():
                raise ValueError(f'Paciente com CPF já cadastrado.')
        self._pacientes.append(paciente)

    def cadastrar_medico(self, medico: Medico):
        """Cadastra um novo médico verificando CRM duplicado."""
        for m in self._medicos:
            if m.crm == medico.crm:
                raise ValueError(f'Médico com CRM {medico.crm} já cadastrado.')
        self._medicos.append(medico)

    # ── Busca ─────────────────────────────────────────────────
    def buscar_paciente(self, nome: str) -> Paciente | None:
        nome = nome.lower()
        for p in self._pacientes:
            if nome in p.nome.lower():
                return p
        return None

    def buscar_medico(self, nome_ou_especialidade: str) -> list[Medico]:
        termo = nome_ou_especialidade.lower()
        return [
            m for m in self._medicos
            if termo in m.nome.lower() or termo in m.especialidade.lower()
        ]

    def buscar_medico_por_crm(self, crm: str) -> Medico | None:
        for m in self._medicos:
            if m.crm == crm:
                return m
        return None

    def buscar_paciente_por_prontuario(self, prontuario: int) -> Paciente | None:
        for p in self._pacientes:
            if p.prontuario == prontuario:
                return p
        return None

    # ── Consultas ─────────────────────────────────────────────
    def agendar_consulta(self, paciente: Paciente, medico: Medico,
                         data_hora: str, motivo: str = 'Consulta de rotina',
                         urgente: bool = False) -> Consulta:
        """
        Agenda uma consulta. Se urgente, insere também na fila de emergência.
        """
        consulta = Consulta(paciente, medico, data_hora, motivo, urgente)
        self._consultas.append(consulta)
        if urgente:
            self._fila_emergencia.append(consulta)
        return consulta

    def cancelar_consulta(self, id_consulta: int, motivo: str = '') -> bool:
        """Cancela uma consulta pelo ID."""
        for c in self._consultas:
            if c.id == id_consulta:
                c.cancelar(motivo)
                return True
        return False

    def realizar_consulta(self, id_consulta: int, observacao: str = '') -> bool:
        """Marca uma consulta como realizada."""
        for c in self._consultas:
            if c.id == id_consulta:
                c.realizar(observacao)
                return True
        return False

    def listar_consultas_do_dia(self, data: str) -> list[Consulta]:
        """Retorna consultas agendadas para uma data específica (formato DD/MM/AAAA)."""
        return [
            c for c in self._consultas
            if c.data_hora.startswith(data) and c.status == StatusConsulta.AGENDADA
        ]

    def listar_horarios_disponiveis(self, medico: Medico, data: str) -> list[str]:
        """
        Retorna horários disponíveis de um médico em determinada data.
        Horários padrão: 08h às 17h em intervalos de 1h.
        """
        todos_horarios = [f'{data} {h:02}:00' for h in range(8, 18)]
        ocupados = {
            c.data_hora for c in self._consultas
            if c.medico.crm == medico.crm
            and c.data_hora.startswith(data)
            and c.status == StatusConsulta.AGENDADA
        }
        return [h for h in todos_horarios if h not in ocupados]

    # ── Fila de Emergência ────────────────────────────────────
    def proximo_emergencia(self) -> Consulta | None:
        """Remove e retorna o próximo paciente da fila de emergência (FIFO)."""
        return self._fila_emergencia.popleft() if self._fila_emergencia else None

    def tamanho_fila_emergencia(self) -> int:
        return len(self._fila_emergencia)

    # ── Relatórios ────────────────────────────────────────────
    def relatorio_pacientes_atendidos(self) -> list[Consulta]:
        return [c for c in self._consultas if c.status == StatusConsulta.REALIZADA]

    def relatorio_medicos_disponiveis(self) -> list[Medico]:
        return list(self._medicos)

    def relatorio_consultas_agendadas(self) -> list[Consulta]:
        return [c for c in self._consultas if c.status == StatusConsulta.AGENDADA]

    def resumo(self) -> dict:
        return {
            'pacientes'          : len(self._pacientes),
            'medicos'            : len(self._medicos),
            'consultas_agendadas': len(self.relatorio_consultas_agendadas()),
            'consultas_realizadas': len(self.relatorio_pacientes_atendidos()),
            'fila_emergencia'    : self.tamanho_fila_emergencia(),
        }

    # ── Listas públicas (somente leitura) ─────────────────────
    def listar_pacientes(self) -> list[Paciente]:
        return list(self._pacientes)

    def listar_medicos(self) -> list[Medico]:
        return list(self._medicos)

    def listar_consultas(self) -> list[Consulta]:
        return list(self._consultas)
