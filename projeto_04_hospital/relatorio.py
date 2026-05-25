"""
Módulo de Relatórios.
Gera os relatórios do sistema hospitalar em terminal e em arquivo .txt.
"""

from datetime import datetime
from consulta import StatusConsulta


def relatorio_pacientes_atendidos(hospital, salvar: bool = False):
    """Lista todos os pacientes que tiveram consultas realizadas."""
    atendidos = hospital.relatorio_pacientes_atendidos()
    linhas = []
    linhas.append('\n' + '─' * 60)
    linhas.append('  PACIENTES ATENDIDOS')
    linhas.append('─' * 60)

    if not atendidos:
        linhas.append('  Nenhum paciente atendido ainda.')
    else:
        for c in atendidos:
            linhas.append(f"\n  Paciente   : {c.paciente.nome}")
            linhas.append(f"  Prontuário : {c.paciente.prontuario}")
            linhas.append(f"  Médico     : Dr(a). {c.medico.nome} ({c.medico.especialidade})")
            linhas.append(f"  Data/Hora  : {c.data_hora}")
            linhas.append(f"  Motivo     : {c.motivo}")

    texto = '\n'.join(linhas)
    print(texto)
    if salvar:
        _salvar('relatorio_atendidos.txt', texto)


def relatorio_medicos_disponiveis(hospital):
    """Lista todos os médicos cadastrados."""
    medicos = hospital.relatorio_medicos_disponiveis()
    print('\n' + '─' * 60)
    print('  MÉDICOS DISPONÍVEIS')
    print('─' * 60)
    if not medicos:
        print('  Nenhum médico cadastrado.')
        return
    for m in medicos:
        print(f"\n  {m}")
        print(f"  CRM: {m.crm} | Especialidade: {m.especialidade} | Tel: {m.telefone}")


def relatorio_consultas_do_dia(hospital, data: str):
    """Lista as consultas agendadas para determinado dia."""
    consultas = hospital.listar_consultas_do_dia(data)
    print(f"\n{'─' * 60}")
    print(f"  CONSULTAS DO DIA — {data}")
    print('─' * 60)
    if not consultas:
        print(f"  Nenhuma consulta agendada para {data}.")
        return
    for c in sorted(consultas, key=lambda x: x.data_hora):
        urgencia = ' 🚨 URGENTE' if c.urgente else ''
        print(f"  {c.data_hora[-5:]}  {urgencia}  {c.paciente.nome:<22} "
              f"→ Dr(a). {c.medico.nome} ({c.medico.especialidade})")


def relatorio_completo(hospital):
    """Gera e salva o relatório completo do sistema."""
    agora    = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    resumo   = hospital.resumo()
    linhas   = []

    linhas.append('=' * 65)
    linhas.append(f'  RELATÓRIO COMPLETO — {hospital.nome.upper()}')
    linhas.append(f'  Gerado em: {agora}')
    linhas.append('=' * 65)
    linhas.append('')
    linhas.append('[ RESUMO GERAL ]')
    linhas.append(f"  Pacientes cadastrados    : {resumo['pacientes']}")
    linhas.append(f"  Médicos cadastrados      : {resumo['medicos']}")
    linhas.append(f"  Consultas agendadas      : {resumo['consultas_agendadas']}")
    linhas.append(f"  Consultas realizadas     : {resumo['consultas_realizadas']}")
    linhas.append(f"  Fila de emergência       : {resumo['fila_emergencia']}")
    linhas.append('')

    # Médicos
    linhas.append('[ MÉDICOS ]')
    for m in hospital.listar_medicos():
        linhas.append(f"  {m}")
    linhas.append('')

    # Pacientes
    linhas.append('[ PACIENTES ]')
    for p in hospital.listar_pacientes():
        linhas.append(f"  {p}")
    linhas.append('')

    # Todas as consultas
    linhas.append('[ CONSULTAS ]')
    for c in hospital.listar_consultas():
        linhas.append(f"  {c}")
    linhas.append('')
    linhas.append('=' * 65)

    texto = '\n'.join(linhas)
    print(texto)
    _salvar('relatorio_hospital.txt', texto)
    print('\n  Relatório salvo em: relatorio_hospital.txt')


def _salvar(caminho: str, conteudo: str):
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)
