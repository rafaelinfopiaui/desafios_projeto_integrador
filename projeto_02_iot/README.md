# Desafio 02 - Sistema Inteligente de Monitoramento de Ambiente — IoT

---
**CENTRO UNIVERSITÁRIO TECNOLÓGICO DE TERESINA — UNI-CET**  
Curso de Bacharelado em Engenharia de Computação com IA  
Disciplina: Projeto Integrador  
Ministrante: Prof. Vinicius Silva Gonçalves  
Aluno: Rafael Sampaio Oliveira — Matrícula 241560003

---

**Desafio 2 — Sistemas Embarcados e IoT**

Simulação de um sistema IoT que monitora continuamente temperatura, umidade e luminosidade de um ambiente, exibindo um dashboard em tempo real no terminal, registrando alertas e gerando relatório e gráfico ao final.

---

## Funcionalidades

- Leituras simuladas em loop de 50 ciclos
- Dashboard atualizado a cada ciclo com status de cada sensor
- Alertas automáticos quando um sensor ultrapassa os limites críticos
- Geração de gráfico PNG com o histórico das leituras
- Geração de relatório TXT com estatísticas e taxa de alertas

---

## Arquitetura

```
Sensor (base)
  ├── SensorTemperatura
  ├── SensorUmidade
  └── SensorLuminosidade

Ambiente      → agrega os três sensores
Monitoramento → executa o loop de simulação
relatorio.py  → gera gráfico (matplotlib) e relatório .txt
main.py       → ponto de entrada
```

### Sensores e limites críticos

| Sensor        | Faixa física   | Limite mín. | Limite máx. |
|---------------|----------------|-------------|-------------|
| Temperatura   | 10 °C – 45 °C  | 15 °C       | 35 °C       |
| Umidade       | 20 % – 100 %   | 30 %        | 85 %        |
| Luminosidade  | 0 – 1000 lux   | 50 lux      | 900 lux     |

### Conceitos de POO aplicados

- **Herança** — `SensorTemperatura`, `SensorUmidade` e `SensorLuminosidade` herdam de `Sensor`
- **Encapsulamento** — atributos com prefixo `_` e acesso via `@property`
- **Polimorfismo** — `mensagem_alerta()` sobrescrita em cada subclasse
- **Composição** — `Ambiente` contém uma lista de sensores; `Monitoramento` contém um `Ambiente`

---

## Estrutura de arquivos

```
projeto_02_iot/
├── main.py            # ponto de entrada
├── sensores.py        # classes Sensor, SensorTemperatura, SensorUmidade, SensorLuminosidade
├── ambiente.py        # classe Ambiente
├── monitoramento.py   # classe Monitoramento (loop de simulação)
├── relatorio.py       # funções gerar_grafico() e gerar_relatorio()
├── grafico_sensores.png   # gerado na execução
└── relatorio_iot.txt      # gerado na execução
```

---

## Requisitos

- Python 3.8+
- matplotlib

```bash
pip install matplotlib
```

---

## Como executar

```bash
cd projeto_02_iot
python main.py
```

### Saída esperada

1. Dashboard no terminal atualizado a cada ciclo, com alertas sinalizados por `⚠`
2. `grafico_sensores.png` — gráfico de linhas com as leituras dos três sensores e linhas de limite crítico
3. `relatorio_iot.txt` — relatório com média, máximo, mínimo, contagem de alertas por sensor e conclusão automática

---

## Configurações (main.py)

| Constante            | Padrão              | Descrição                        |
|----------------------|---------------------|----------------------------------|
| `TOTAL_LEITURAS`     | `50`                | Número de ciclos de leitura      |
| `INTERVALO_SEGUNDOS` | `0.05`              | Pausa entre leituras (segundos)  |
| `ARQUIVO_RELATORIO`  | `relatorio_iot.txt` | Caminho do relatório gerado      |
| `ARQUIVO_GRAFICO`    | `grafico_sensores.png` | Caminho do gráfico gerado     |
