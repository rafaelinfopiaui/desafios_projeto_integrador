"""
Módulo de Dados Iniciais.
Popula o sistema com médicos, pacientes e consultas
de exemplo para demonstração do sistema.
"""

from pessoas import Paciente, Medico
from hospital import Hospital


def popular_sistema(hospital: Hospital):
    """Insere dados de demonstração no hospital."""

    # ── Médicos ───────────────────────────────────────────────
    medicos = [
        Medico('Carlos Andrade',   '111.111.111-11', '(86) 99001-0001',
               'CRM-PI-12345', 'Clínica Geral',     15_000.00),
        Medico('Fernanda Lima',    '222.222.222-22', '(86) 99001-0002',
               'CRM-PI-23456', 'Cardiologia',       20_000.00),
        Medico('Marcos Vieira',    '333.333.333-33', '(86) 99001-0003',
               'CRM-PI-34567', 'Ortopedia',         18_000.00),
        Medico('Patrícia Sousa',   '444.444.444-44', '(86) 99001-0004',
               'CRM-PI-45678', 'Pediatria',         17_000.00),
        Medico('Roberto Campos',   '555.555.555-55', '(86) 99001-0005',
               'CRM-PI-56789', 'Neurologia',        22_000.00),
    ]
    for m in medicos:
        hospital.cadastrar_medico(m)

    # ── Pacientes ─────────────────────────────────────────────
    pacientes = [
        Paciente('Ana Beatriz Silva',   '001.001.001-01', '(86) 98001-0001',
                 '15/03/1990', 'Unimed'),
        Paciente('João Pedro Santos',   '002.002.002-02', '(86) 98001-0002',
                 '22/07/1985', 'SulAmérica'),
        Paciente('Maria Clara Oliveira','003.003.003-03', '(86) 98001-0003',
                 '10/11/2000', 'Particular'),
        Paciente('Lucas Henrique Reis', '004.004.004-04', '(86) 98001-0004',
                 '05/02/1978', 'Bradesco Saúde'),
        Paciente('Camila Ferreira',     '005.005.005-05', '(86) 98001-0005',
                 '30/09/1995', 'Unimed'),
        Paciente('Rafael Costa',        '006.006.006-06', '(86) 98001-0006',
                 '18/04/1960', 'Particular'),
        Paciente('Isabela Moura',       '007.007.007-07', '(86) 98001-0007',
                 '25/12/2010', 'Hapvida'),
        Paciente('Thiago Almeida',      '008.008.008-08', '(86) 98001-0008',
                 '09/06/1972', 'SulAmérica'),
    ]
    for p in pacientes:
        hospital.cadastrar_paciente(p)

    # ── Consultas pré-agendadas ───────────────────────────────
    p = pacientes   # atalho
    m = medicos

    # Consultas normais
    hospital.agendar_consulta(p[0], m[0], '26/05/2026 08:00', 'Checkup anual')
    hospital.agendar_consulta(p[1], m[1], '26/05/2026 09:00', 'Dor no peito')
    hospital.agendar_consulta(p[2], m[3], '26/05/2026 10:00', 'Consulta pediátrica')
    hospital.agendar_consulta(p[3], m[2], '26/05/2026 11:00', 'Dor no joelho')
    hospital.agendar_consulta(p[4], m[0], '26/05/2026 14:00', 'Resultado de exames')
    hospital.agendar_consulta(p[5], m[4], '27/05/2026 08:00', 'Enxaqueca crônica')
    hospital.agendar_consulta(p[6], m[3], '27/05/2026 09:00', 'Febre persistente')

    # Consultas urgentes (entram na fila de emergência)
    hospital.agendar_consulta(p[7], m[1], '26/05/2026 08:30',
                              'Dor no peito aguda', urgente=True)
    hospital.agendar_consulta(p[0], m[4], '26/05/2026 09:30',
                              'Convulsão', urgente=True)

    # Uma consulta já realizada (para aparecer no relatório)
    c_realizada = hospital.agendar_consulta(p[1], m[0], '25/05/2026 10:00',
                                            'Gripe forte')
    c_realizada.realizar('Prescrito antiviral e repouso por 5 dias.')
