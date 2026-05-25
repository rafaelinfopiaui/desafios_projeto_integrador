# Desafio 01 - Sistema de Análise de Comentários — PLN

---
**CENTRO UNIVERSITÁRIO TECNOLÓGICO DE TERESINA — UNI-CET**  
Curso de Bacharelado em Engenharia de Computação com IA  
Disciplina: Projeto Integrador  
Ministrante: Prof. Vinicius Silva Gonçalves  
Aluno: Rafael Sampaio Oliveira — Matrícula 241560003

---

Projeto do Desafio 1 do Projeto Integrador, focado em **Processamento de Linguagem Natural (PLN)**. O sistema lê comentários de clientes, aplica um pipeline de NLP para classificar o sentimento de cada comentário e gera um relatório estatístico completo.

## Funcionalidades

- Leitura de comentários a partir de arquivo `.txt`
- Limpeza e pré-processamento de texto (minúsculas, remoção de pontuação, números e stopwords)
- Tokenização usando NLTK com suporte ao português
- Classificação de sentimento (Positivo, Negativo, Neutro) por contagem de palavras-chave
- Nível de satisfação em 7 graus (de "Muito Insatisfeito" a "Muito Satisfeito")
- Estatísticas agregadas: palavras mais usadas, score médio, % de satisfação e principais reclamações
- Relatório completo salvo em `resultados.txt`

## Estrutura do Projeto

```
projeto_pln/
├── main.py           # Orquestrador do pipeline
├── limpeza.py        # Pré-processamento e tokenização
├── sentimento.py     # Classificação de sentimento e nível de satisfação
├── estatisticas.py   # Cálculo de métricas textuais
├── relatorio.py      # Geração do relatório em arquivo .txt
├── comentarios.txt   # Arquivo de entrada com os comentários
└── resultados.txt    # Relatório gerado (criado ao executar)
```

## Requisitos

- Python 3.8+
- [NLTK](https://www.nltk.org/)

### Instalação das dependências

```bash
pip install nltk
```

Baixe os recursos do NLTK necessários (execute uma vez):

```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')
```

## Como Usar

1. Adicione os comentários no arquivo `comentarios.txt` (um por linha).
2. Execute o script principal:

```bash
python main.py
```

O terminal exibirá a análise individual de cada comentário e um resumo estatístico. O relatório completo será salvo em `resultados.txt`.

## Exemplo de Saída

```
============================================================
  SISTEMA DE ANÁLISE DE COMENTÁRIOS — PLN
============================================================

[1/4] Lendo comentários...
      35 comentários carregados.
[2/4] Processando (limpeza + tokenização + sentimento)...
[3/4] Calculando estatísticas...
[4/4] Gerando relatório em "resultados.txt"...

  ANÁLISE INDIVIDUAL DOS COMENTÁRIOS
────────────────────────────────────────────────────────────

  [01] Gostei muito do atendimento, fui muito bem tratado
       ✅ Positivo | Nível: Levemente Satisfeito | Score: +1

  [02] O sistema travou várias vezes durante o uso
       ❌ Negativo | Nível: Levemente Insatisfeito | Score: -1

  ...

  ESTATÍSTICAS FINAIS
============================================================
  Total de comentários : 35
  ✅ Positivos          : 20
  ❌ Negativos          : 13
  ➖ Neutros            : 2
  📊 Satisfação geral   : 57.1%
  📈 Score médio        : 0.54
```

## Pipeline de PLN

```
Comentário bruto
      │
      ▼
  limpeza.py ── minúsculas → remove pontuação → remove números → remove stopwords
      │
      ▼
  sentimento.py ── conta palavras positivas/negativas → score → classificação + nível
      │
      ▼
  estatisticas.py ── top palavras, % satisfação, score médio, principais reclamações
      │
      ▼
  relatorio.py ── gera resultados.txt
```

## Classificação de Sentimento

O score é calculado como `(palavras positivas) - (palavras negativas)` nos tokens do comentário:

| Score  | Nível              |
|--------|--------------------|
| ≥ 3    | Muito Satisfeito   |
| 2      | Satisfeito         |
| 1      | Levemente Satisfeito |
| 0      | Indiferente        |
| -1     | Levemente Insatisfeito |
| -2     | Insatisfeito       |
| ≤ -3   | Muito Insatisfeito |
