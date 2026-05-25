"""
Sistema Completo de Gerenciamento Hospitalar
Desafio 4 — Programação Orientada a Objetos (POO)

Hierarquia de classes:
  Pessoa (base)
    ├── Paciente   → prontuário, histórico médico
    └── Médico     → CRM, especialidade, salário (encapsulado)

  Consulta         → ciclo agendada → realizada/cancelada
  Hospital         → agrega tudo + fila de emergência (deque)

Conceitos aplicados:
  ✅ Herança         (Paciente e Médico herdam de Pessoa)
  ✅ Polimorfismo    (exibir_info() em cada subclasse)
  ✅ Encapsulamento  (CPF, prontuário, salário com getters/setters)
  ✅ Construtores    (__init__ em todas as classes)
  ✅ Modularização   (um módulo por responsabilidade)
"""

from hospital import Hospital
from dados_iniciais import popular_sistema
from menu import executar
from relatorio import relatorio_completo


def modo_demo(hospital: Hospital):
    """
    Executa uma demonstração automática do sistema
    sem necessidade de input do usuário.
    """
    print('=' * 65)
    print('  MODO DEMONSTRAÇÃO — SISTEMA HOSPITALAR')
    print('=' * 65)

    resumo = hospital.resumo()
    print(f"\n  Hospital     : {hospital.nome}")
    print(f"  Pacientes    : {resumo['pacientes']}")
    print(f"  Médicos      : {resumo['medicos']}")
    print(f"  Consultas    : {resumo['consultas_agendadas']} agendadas, "
          f"{resumo['consultas_realizadas']} realizadas")
    print(f"  Emergências  : {resumo['fila_emergencia']} na fila")

    # Lista médicos (polimorfismo: exibir_info())
    print('\n  ── MÉDICOS ──────────────────────────────────────')
    for m in hospital.listar_medicos():
        print(f'  {m}')

    # Lista pacientes (polimorfismo: exibir_info())
    print('\n  ── PACIENTES ────────────────────────────────────')
    for p in hospital.listar_pacientes():
        print(f'  {p}')

    # Lista consultas
    print('\n  ── CONSULTAS ────────────────────────────────────')
    for c in hospital.listar_consultas():
        print(f'  {c}')

    # Demonstra fila de emergência
    print(f'\n  ── FILA DE EMERGÊNCIA ({hospital.tamanho_fila_emergencia()} pacientes) ──')
    tamanho = hospital.tamanho_fila_emergencia()
    for _ in range(tamanho):
        c = hospital.proximo_emergencia()
        if c:
            print(f'  🚨 Chamando: {c.paciente.nome} — {c.motivo}')

    # Histórico de um paciente
    print('\n  ── HISTÓRICO MÉDICO ─────────────────────────────')
    for p in hospital.listar_pacientes():
        if p.historico:
            print(f'\n  {p.nome} (Prontuário: {p.prontuario}):')
            for r in p.historico:
                print(f"    [{r['data']}] {r['descricao']}")

    # Horários disponíveis para um médico
    med = hospital.listar_medicos()[0]
    disponiveis = hospital.listar_horarios_disponiveis(med, '26/05/2026')
    print(f'\n  ── HORÁRIOS DISPONÍVEIS — Dr(a). {med.nome} (26/05/2026) ──')
    for h in disponiveis:
        print(f'    {h}')

    # Gera relatório completo
    print()
    relatorio_completo(hospital)


def escolher_modo(hospital: Hospital):
    """Pergunta ao usuário qual modo deseja executar."""
    print('=' * 65)
    print('  SISTEMA HOSPITALAR — Selecione o modo de execução')
    print('=' * 65)
    print('  [1] Modo Demonstração  (automático, sem input)')
    print('  [2] Menu Interativo    (controle manual)')
    print('=' * 65)

    opcao = input('\n  Opção: ').strip()

    if opcao == '1':
        print()
        modo_demo(hospital)
    elif opcao == '2':
        executar(hospital)
    else:
        print('  Opção inválida. Encerrando.')


def main():
    hospital = Hospital('Hospital Central de Teresina')
    popular_sistema(hospital)
    escolher_modo(hospital)


if __name__ == '__main__':
    main()
