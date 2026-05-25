"""
Módulo de Banco de Dados.
Responsável por criar, popular e consultar a tabela de alunos
utilizando SQLite via biblioteca padrão do Python.
"""

import sqlite3
import random
from typing import Optional

# Nome do arquivo do banco de dados
DB_PATH = 'academico.db'

# Dados fictícios para popular o banco
NOMES = [
    'Ana Lima', 'Bruno Souza', 'Carla Mendes', 'Diego Alves', 'Elena Costa',
    'Felipe Rocha', 'Gabriela Nunes', 'Henrique Dias', 'Isabela Ferreira',
    'João Martins', 'Karina Oliveira', 'Lucas Pereira', 'Marina Santos',
    'Nicolas Carvalho', 'Olivia Ribeiro', 'Pedro Gomes', 'Queila Barbosa',
    'Rafael Sampaio', 'Sara Teixeira', 'Thiago Moreira', 'Ursula Lopes',
    'Victor Cardoso', 'Wanderley Cruz', 'Ximena Freitas', 'Yago Pinto',
    'Zara Machado', 'Adriano Farias', 'Beatriz Ramos', 'Caio Vieira',
    'Daniela Castro',
]


def conectar() -> sqlite3.Connection:
    """Cria e retorna uma conexão com o banco de dados."""
    return sqlite3.connect(DB_PATH)


def criar_tabela():
    """Cria a tabela de alunos caso ainda não exista."""
    with conectar() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS alunos (
                id     INTEGER PRIMARY KEY AUTOINCREMENT,
                nome   TEXT    NOT NULL,
                nota1  REAL    NOT NULL,
                nota2  REAL    NOT NULL,
                nota3  REAL    NOT NULL
            )
        ''')
        conn.commit()


def popular_banco():
    """
    Insere 30 alunos com notas aleatórias.
    Distribui propositalmente alguns alunos em risco
    para tornar a análise mais realista.
    """
    with conectar() as conn:
        # Limpa dados antigos para evitar duplicatas em re-execuções
        conn.execute('DELETE FROM alunos')

        registros = []
        for nome in NOMES:
            if nome == 'Rafael Sampaio':
                n1, n2, n3 = 10.0, 10.0, 10.0
            # ~30% de chance de ser um aluno "em risco" (notas mais baixas)
            elif random.random() < 0.30:
                n1 = round(random.uniform(2.0, 5.5), 1)
                n2 = round(random.uniform(2.0, 5.5), 1)
                n3 = round(random.uniform(2.0, 5.5), 1)
            else:
                n1 = round(random.uniform(4.5, 10.0), 1)
                n2 = round(random.uniform(4.5, 10.0), 1)
                n3 = round(random.uniform(4.5, 10.0), 1)
            registros.append((nome, n1, n2, n3))

        conn.executemany(
            'INSERT INTO alunos (nome, nota1, nota2, nota3) VALUES (?, ?, ?, ?)',
            registros,
        )
        conn.commit()


def buscar_todos() -> list:
    """
    Retorna todos os alunos como lista de dicionários,
    já incluindo a média individual calculada.
    """
    with conectar() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.execute('''
            SELECT id, nome, nota1, nota2, nota3,
                   ROUND((nota1 + nota2 + nota3) / 3.0, 2) AS media
            FROM alunos
            ORDER BY nome
        ''')
        return [dict(row) for row in cursor.fetchall()]


def buscar_aluno_por_nome(nome: str) -> Optional[dict]:
    """Busca um aluno específico pelo nome (busca parcial)."""
    with conectar() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.execute('''
            SELECT id, nome, nota1, nota2, nota3,
                   ROUND((nota1 + nota2 + nota3) / 3.0, 2) AS media
            FROM alunos
            WHERE nome LIKE ?
        ''', (f'%{nome}%',))
        row = cursor.fetchone()
        return dict(row) if row else None
