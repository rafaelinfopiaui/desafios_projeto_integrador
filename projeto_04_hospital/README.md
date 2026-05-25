# Desafio 04 - Sistema de Gerenciamento Hospitalar

---
**CENTRO UNIVERSITÁRIO TECNOLÓGICO DE TERESINA — UNI-CET**  
Curso de Bacharelado em Engenharia de Computação com IA  
Disciplina: Projeto Integrador  
Ministrante: Prof. Vinicius Silva Gonçalves  
Aluno: Rafael Sampaio Oliveira — Matrícula 241560003

---

Desafio 4 do Projeto Integrador — aplicação dos pilares de **Programação Orientada a Objetos (POO)** em Python.

## Objetivo

Construir um sistema completo de gerenciamento hospitalar que demonstre na prática os quatro pilares da POO: herança, polimorfismo, encapsulamento e abstração.

## Conceitos Aplicados

| Conceito | Como foi aplicado |
|---|---|
| **Herança** | `Paciente` e `Medico` herdam de `Pessoa` |
| **Polimorfismo** | `exibir_info()` sobrescrito em cada subclasse |
| **Encapsulamento** | CPF mascarado, prontuário e salário com getters/setters |
| **Construtores** | `__init__` definido em todas as classes |
| **Modularização** | Um módulo por responsabilidade |

## Estrutura do Projeto

```
projeto_04_hospital/
├── main.py            # Ponto de entrada — modo demo e menu interativo
├── hospital.py        # Classe Hospital (gerencia tudo)
├── pessoas.py         # Classes Pessoa, Paciente e Medico
├── consulta.py        # Classe Consulta e enum StatusConsulta
├── menu.py            # Menu interativo de terminal
├── relatorio.py       # Geração de relatórios em terminal e .txt
└── dados_iniciais.py  # Dados de exemplo para popular o sistema
```

## Hierarquia de Classes

```
Pessoa (base)
  ├── Paciente   → prontuário gerado automaticamente, histórico médico
  └── Medico     → CRM, especialidade, salário (encapsulado)

Consulta         → ciclo: agendada → realizada / cancelada
Hospital         → agrega tudo + fila de emergência (deque FIFO)
```

## Funcionalidades

- Cadastro de pacientes e médicos com validação de CPF/CRM duplicado
- Agendamento, cancelamento e conclusão de consultas
- Fila de emergência com prioridade FIFO (`collections.deque`)
- Histórico médico por paciente com data/hora de cada registro
- Busca por nome, especialidade, CRM ou prontuário
- Consulta de horários disponíveis de um médico em determinada data
- Relatório completo salvo em `relatorio_hospital.txt`
- Menu interativo de terminal (opcional)

## Como Executar

```bash
python3 main.py
```

Ao iniciar, o sistema pergunta qual modo executar:

```
=================================================================
  SISTEMA HOSPITALAR — Selecione o modo de execução
=================================================================
  [1] Modo Demonstração  (automático, sem input)
  [2] Menu Interativo    (controle manual)
=================================================================

  Opção:
```

| Opção | Descrição |
|---|---|
| `1` | Exibe automaticamente médicos, pacientes, consultas, fila de emergência e gera o relatório `relatorio_hospital.txt` |
| `2` | Abre o menu interativo para cadastrar, buscar, agendar e gerenciar consultas manualmente |

## Requisitos

- Python 3.8+
- Nenhuma biblioteca externa (apenas módulos da biblioteca padrão)
