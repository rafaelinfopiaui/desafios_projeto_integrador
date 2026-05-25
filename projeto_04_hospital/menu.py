"""
Módulo de Menu Interativo.
Interface de linha de comando para operar o sistema hospitalar.
"""

from pessoas import Paciente, Medico
from relatorio import (relatorio_pacientes_atendidos, relatorio_medicos_disponiveis,
                       relatorio_consultas_do_dia, relatorio_completo)


def limpar():
    print('\n' * 2)


def cabecalho(hospital):
    resumo = hospital.resumo()
    print('═' * 60)
    print(f'  🏥  {hospital.nome}')
    print(f'  Pacientes: {resumo["pacientes"]}  |  Médicos: {resumo["medicos"]}  '
          f'|  Agendadas: {resumo["consultas_agendadas"]}  '
          f'|  🚨 Emergência: {resumo["fila_emergencia"]}')
    print('═' * 60)


def menu_principal(hospital):
    """Exibe o menu principal e retorna a opção escolhida."""
    cabecalho(hospital)
    print('''
  1 — Cadastrar paciente
  2 — Cadastrar médico
  3 — Agendar consulta
  4 — Cancelar consulta
  5 — Realizar consulta
  6 — Listar médicos
  7 — Buscar paciente
  8 — Horários disponíveis
  9 — Fila de emergência
  ─────────────────────
  R — Relatórios
  0 — Sair
''')
    return input('  Opção: ').strip().upper()


def menu_relatorios(hospital):
    """Submenu de relatórios."""
    print('''
  ─── RELATÓRIOS ───────────────────────
  1 — Pacientes atendidos
  2 — Médicos disponíveis
  3 — Consultas do dia
  4 — Relatório completo (salva em .txt)
  0 — Voltar
''')
    op = input('  Opção: ').strip()

    if op == '1':
        relatorio_pacientes_atendidos(hospital)
    elif op == '2':
        relatorio_medicos_disponiveis(hospital)
    elif op == '3':
        data = input('  Data (DD/MM/AAAA): ').strip()
        relatorio_consultas_do_dia(hospital, data)
    elif op == '4':
        relatorio_completo(hospital)


# ── Fluxos de cada opção ─────────────────────────────────────

def fluxo_cadastrar_paciente(hospital):
    print('\n  ── CADASTRAR PACIENTE ──')
    nome    = input('  Nome completo : ')
    cpf     = input('  CPF           : ')
    tel     = input('  Telefone      : ')
    nasc    = input('  Nascimento    : ')
    conv    = input('  Convênio [Particular]: ') or 'Particular'
    try:
        p = Paciente(nome, cpf, tel, nasc, conv)
        hospital.cadastrar_paciente(p)
        print(f'\n  ✅ Paciente cadastrado! Prontuário: {p.prontuario}')
    except ValueError as e:
        print(f'\n  ❌ Erro: {e}')


def fluxo_cadastrar_medico(hospital):
    print('\n  ── CADASTRAR MÉDICO ──')
    nome  = input('  Nome completo   : ')
    cpf   = input('  CPF             : ')
    tel   = input('  Telefone        : ')
    crm   = input('  CRM             : ')
    esp   = input('  Especialidade   : ')
    sal   = input('  Salário         : ')
    try:
        m = Medico(nome, cpf, tel, crm, esp, float(sal))
        hospital.cadastrar_medico(m)
        print(f'\n  ✅ Médico cadastrado! CRM: {crm}')
    except (ValueError, TypeError) as e:
        print(f'\n  ❌ Erro: {e}')


def fluxo_agendar_consulta(hospital):
    print('\n  ── AGENDAR CONSULTA ──')

    # Busca paciente
    nome_p = input('  Nome do paciente (parcial): ')
    pac = hospital.buscar_paciente(nome_p)
    if not pac:
        print('  ❌ Paciente não encontrado.')
        return
    print(f'  Paciente: {pac.nome} (Prontuário: {pac.prontuario})')

    # Busca médico
    nome_m = input('  Nome ou especialidade do médico: ')
    medicos = hospital.buscar_medico(nome_m)
    if not medicos:
        print('  ❌ Médico não encontrado.')
        return
    if len(medicos) > 1:
        print('  Médicos encontrados:')
        for i, m in enumerate(medicos):
            print(f'    [{i}] {m.nome} — {m.especialidade}')
        idx = int(input('  Escolha o número: '))
        med = medicos[idx]
    else:
        med = medicos[0]
    print(f'  Médico: Dr(a). {med.nome} ({med.especialidade})')

    data    = input('  Data da consulta (DD/MM/AAAA): ')
    hora    = input('  Hora (HH:MM): ')
    motivo  = input('  Motivo [Consulta de rotina]: ') or 'Consulta de rotina'
    urgente = input('  Urgente? (s/N): ').strip().lower() == 's'

    data_hora = f'{data} {hora}'
    c = hospital.agendar_consulta(pac, med, data_hora, motivo, urgente)
    urgencia_txt = ' 🚨 URGENTE' if urgente else ''
    print(f'\n  ✅ Consulta #{c.id} agendada!{urgencia_txt}')


def fluxo_cancelar_consulta(hospital):
    print('\n  ── CANCELAR CONSULTA ──')
    _listar_agendadas(hospital)
    try:
        id_c   = int(input('\n  ID da consulta: '))
        motivo = input('  Motivo do cancelamento: ')
        if hospital.cancelar_consulta(id_c, motivo):
            print(f'  ✅ Consulta #{id_c} cancelada.')
        else:
            print(f'  ❌ Consulta #{id_c} não encontrada.')
    except ValueError as e:
        print(f'  ❌ Erro: {e}')


def fluxo_realizar_consulta(hospital):
    print('\n  ── REALIZAR CONSULTA ──')
    _listar_agendadas(hospital)
    try:
        id_c = int(input('\n  ID da consulta: '))
        obs  = input('  Observação/diagnóstico: ')
        if hospital.realizar_consulta(id_c, obs):
            print(f'  ✅ Consulta #{id_c} realizada e registrada no histórico do paciente.')
        else:
            print(f'  ❌ Consulta #{id_c} não encontrada.')
    except ValueError as e:
        print(f'  ❌ Erro: {e}')


def fluxo_listar_medicos(hospital):
    print('\n  ── MÉDICOS CADASTRADOS ──')
    medicos = hospital.listar_medicos()
    if not medicos:
        print('  Nenhum médico cadastrado.')
        return
    for m in medicos:
        print(f'\n  {m}')


def fluxo_buscar_paciente(hospital):
    print('\n  ── BUSCAR PACIENTE ──')
    nome = input('  Nome (parcial): ')
    pac  = hospital.buscar_paciente(nome)
    if not pac:
        print('  ❌ Paciente não encontrado.')
        return
    print(f'\n  {pac}')
    print(f'  Convênio: {pac.convenio}')
    print(f'  Nascimento: {pac.data_nascimento}')
    if pac.historico:
        print('\n  Histórico médico:')
        for r in pac.historico:
            print(f"    [{r['data']}] {r['descricao']}")
    else:
        print('  Sem histórico médico.')


def fluxo_horarios_disponiveis(hospital):
    print('\n  ── HORÁRIOS DISPONÍVEIS ──')
    nome_m = input('  Nome do médico: ')
    medicos = hospital.buscar_medico(nome_m)
    if not medicos:
        print('  ❌ Médico não encontrado.')
        return
    med  = medicos[0]
    data = input('  Data (DD/MM/AAAA): ')
    disponiveis = hospital.listar_horarios_disponiveis(med, data)
    print(f'\n  Dr(a). {med.nome} — {data}')
    if disponiveis:
        print('  Horários disponíveis:')
        for h in disponiveis:
            print(f'    {h[-5:]}')
    else:
        print('  Nenhum horário disponível nesta data.')


def fluxo_emergencia(hospital):
    print('\n  ── FILA DE EMERGÊNCIA ──')
    print(f'  Pacientes na fila: {hospital.tamanho_fila_emergencia()}')
    if hospital.tamanho_fila_emergencia() == 0:
        print('  Fila de emergência vazia.')
        return
    chamar = input('  Chamar próximo paciente? (s/N): ').strip().lower()
    if chamar == 's':
        c = hospital.proximo_emergencia()
        if c:
            print(f'\n  🚨 PRÓXIMO DA EMERGÊNCIA:')
            print(c.exibir())


# ── Auxiliar ─────────────────────────────────────────────────

def _listar_agendadas(hospital):
    agendadas = hospital.relatorio_consultas_agendadas()
    if not agendadas:
        print('  Nenhuma consulta agendada.')
        return
    print('\n  Consultas agendadas:')
    for c in agendadas:
        print(f'  {c}')


# ── Loop principal ────────────────────────────────────────────

def executar(hospital):
    """Loop principal do menu interativo."""
    ACOES = {
        '1': fluxo_cadastrar_paciente,
        '2': fluxo_cadastrar_medico,
        '3': fluxo_agendar_consulta,
        '4': fluxo_cancelar_consulta,
        '5': fluxo_realizar_consulta,
        '6': fluxo_listar_medicos,
        '7': fluxo_buscar_paciente,
        '8': fluxo_horarios_disponiveis,
        '9': fluxo_emergencia,
    }

    while True:
        limpar()
        op = menu_principal(hospital)

        if op == '0':
            print('\n  Encerrando sistema. Até logo!\n')
            break
        elif op == 'R':
            menu_relatorios(hospital)
        elif op in ACOES:
            ACOES[op](hospital)
        else:
            print('  ❌ Opção inválida.')

        input('\n  [Enter para continuar]')
