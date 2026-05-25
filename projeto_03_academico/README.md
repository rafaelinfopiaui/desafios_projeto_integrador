# Desafio 03 - Sistema Inteligente de Análise de Desempenho Acadêmico

---
**CENTRO UNIVERSITÁRIO TECNOLÓGICO DE TERESINA — UNI-CET**  
Curso de Bacharelado em Engenharia de Computação com IA  
Disciplina: Projeto Integrador  
Ministrante: Prof. Vinicius Silva Gonçalves  
Aluno: Rafael Sampaio Oliveira — Matrícula 241560003

---

Sistema que integra banco de dados, estatística e probabilidade para analisar o desempenho de uma turma de 30 alunos, gerando gráficos e um relatório completo automaticamente.

## Funcionalidades

- Criação e população de banco de dados SQLite com 30 alunos e notas aleatórias
- Cálculo de estatísticas da turma (média, mediana, moda, variância, desvio padrão)
- Análise probabilística de aprovação por aluno com detecção de tendência
- Identificação de alunos em risco de reprovação
- Geração de 3 gráficos em PNG
- Relatório completo exportado em `.txt`

## Estrutura do Projeto

```
projeto_03_academico/
├── main.py            # Pipeline principal (orquestra todos os módulos)
├── banco.py           # Criação, população e consulta do banco SQLite
├── estatisticas.py    # Cálculos estatísticos com NumPy, Pandas e statistics
├── probabilidade.py   # Probabilidade de aprovação e análise preditiva
├── graficos.py        # Geração dos gráficos com Matplotlib
├── relatorio.py       # Exportação do relatório em .txt
├── academico.db       # Banco de dados gerado na execução
├── relatorio_academico.txt
├── grafico_medias.png
├── grafico_distribuicao.png
└── grafico_histograma.png
```

## Requisitos

- Python 3.8+
- numpy
- pandas
- matplotlib

Instale as dependências:

```bash
pip install numpy pandas matplotlib
```

## Como Executar

```bash
python main.py
```

O programa executa 6 etapas em sequência:

1. Cria e popula o banco SQLite (`academico.db`)
2. Constrói um DataFrame Pandas com os dados
3. Calcula as estatísticas da turma
4. Calcula probabilidades de aprovação e identifica alunos em risco
5. Gera os 3 gráficos
6. Exporta o relatório (`relatorio_academico.txt`)

## Critérios de Classificação

| Situação     | Média         |
|--------------|---------------|
| Aprovado     | >= 7,0        |
| Recuperação  | 5,0 a 6,9     |
| Reprovado    | < 5,0         |

## Saídas Geradas

| Arquivo                     | Descrição                                      |
|-----------------------------|------------------------------------------------|
| `relatorio_academico.txt`   | Relatório completo com estatísticas e análise  |
| `grafico_medias.png`        | Barras horizontais com as médias individuais   |
| `grafico_distribuicao.png`  | Pizza com distribuição por situação            |
| `grafico_histograma.png`    | Histograma das médias da turma                 |
