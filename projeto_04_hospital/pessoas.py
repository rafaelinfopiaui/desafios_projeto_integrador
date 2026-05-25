"""
Módulo de Pessoas.
Define a hierarquia de classes:
  Pessoa (base)
    ├── Paciente
    └── Medico

Aplica: herança, encapsulamento (getters/setters), polimorfismo.
"""
from __future__ import annotations

from datetime import datetime


class Pessoa:
    """
    Classe base que representa qualquer pessoa no sistema.
    Encapsula atributos sensíveis com getters e setters.
    """

    def __init__(self, nome: str, cpf: str, telefone: str):
        self._nome      = nome
        self.__cpf      = cpf        # atributo privado (name mangling)
        self._telefone  = telefone

    # ── Getters e Setters ─────────────────────────────────────
    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str):
        if not valor.strip():
            raise ValueError('Nome não pode ser vazio.')
        self._nome = valor.strip()

    @property
    def cpf(self) -> str:
        # Retorna CPF mascarado por segurança
        c = self.__cpf.replace('.', '').replace('-', '')
        return f'***.***.{c[6:9]}-{c[9:]}' if len(c) == 11 else self.__cpf

    @cpf.setter
    def cpf(self, valor: str):
        self.__cpf = valor

    @property
    def telefone(self) -> str:
        return self._telefone

    @telefone.setter
    def telefone(self, valor: str):
        self._telefone = valor

    def get_cpf_completo(self) -> str:
        """Retorna o CPF completo (uso interno do sistema)."""
        return self.__cpf

    def exibir_info(self) -> str:
        """Método polimórfico — cada subclasse exibe suas informações."""
        return f"Nome: {self._nome} | CPF: {self.cpf} | Tel: {self._telefone}"

    def __str__(self) -> str:
        return self.exibir_info()


# ─────────────────────────────────────────────────────────────
class Paciente(Pessoa):
    """
    Representa um paciente do hospital.
    Herda de Pessoa e adiciona prontuário e histórico médico.
    """

    _contador_prontuario = 1000   # gerador automático de prontuários

    def __init__(self, nome: str, cpf: str, telefone: str,
                 data_nascimento: str, convenio: str = 'Particular'):
        super().__init__(nome, cpf, telefone)
        self.__prontuario     = Paciente._contador_prontuario
        Paciente._contador_prontuario += 1
        self._data_nascimento = data_nascimento
        self._convenio        = convenio
        self._historico       = []     # lista de registros médicos (encapsulado)

    # ── Getters e Setters ─────────────────────────────────────
    @property
    def prontuario(self) -> int:
        return self.__prontuario

    @property
    def data_nascimento(self) -> str:
        return self._data_nascimento

    @property
    def convenio(self) -> str:
        return self._convenio

    @convenio.setter
    def convenio(self, valor: str):
        self._convenio = valor

    @property
    def historico(self) -> list:
        return list(self._historico)   # retorna cópia (encapsulamento)

    # ── Métodos ───────────────────────────────────────────────
    def adicionar_registro(self, descricao: str):
        """Adiciona um registro ao histórico médico do paciente."""
        self._historico.append({
            'data'      : datetime.now().strftime('%d/%m/%Y %H:%M'),
            'descricao' : descricao,
        })

    def exibir_info(self) -> str:
        return (f"[PACIENTE] {self._nome} | Prontuário: {self.__prontuario} "
                f"| CPF: {self.cpf} | Convênio: {self._convenio} "
                f"| Nasc.: {self._data_nascimento}")

    def __str__(self) -> str:
        return self.exibir_info()


# ─────────────────────────────────────────────────────────────
class Medico(Pessoa):
    """
    Representa um médico do hospital.
    Herda de Pessoa e adiciona CRM, especialidade e salário.
    """

    def __init__(self, nome: str, cpf: str, telefone: str,
                 crm: str, especialidade: str, salario: float):
        super().__init__(nome, cpf, telefone)
        self._crm          = crm
        self._especialidade = especialidade
        self.__salario     = salario    # atributo privado

    # ── Getters e Setters ─────────────────────────────────────
    @property
    def crm(self) -> str:
        return self._crm

    @property
    def especialidade(self) -> str:
        return self._especialidade

    @especialidade.setter
    def especialidade(self, valor: str):
        self._especialidade = valor

    @property
    def salario(self) -> str:
        """Retorna salário mascarado (privacidade)."""
        return 'Confidencial'

    @salario.setter
    def salario(self, valor: float):
        if valor < 0:
            raise ValueError('Salário não pode ser negativo.')
        self.__salario = valor

    def get_salario_completo(self) -> float:
        """Retorna o salário real (uso interno/RH)."""
        return self.__salario

    def exibir_info(self) -> str:
        return (f"[MÉDICO] Dr(a). {self._nome} | CRM: {self._crm} "
                f"| Especialidade: {self._especialidade} "
                f"| Tel: {self._telefone}")

    def __str__(self) -> str:
        return self.exibir_info()
