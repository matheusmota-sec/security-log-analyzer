# 🛡️ Analisador de Logs de Segurança (Security Log Analyzer)

Projeto desenvolvido em **Python** e **SQL** com o objetivo de simular registros de autenticação de sistemas (`auth.log`), automatizar a detecção de atividades maliciosas — como tentativas de ataques de força bruta (*Brute Force*) — e estruturar os dados para análise investigativa em banco de dados relacional.

## 🎯 Objetivo do Projeto

Em ambientes corporativos e de segurança defensiva (*Blue Team* / *SOC*), monitorar arquivos de log manualmente é inviável devido ao grande volume de dados. Este projeto resolve esse problema criando um pipeline completo de dados e segurança: desde a geração de massa de dados realista e detecção automatizada em Python até a conversão estruturada (ETL) para CSV e análise aprofundada via consultas SQL.

## 🛠️ Tecnologias Utilizadas

- **Linguagens:** Python e SQL
- **Bibliotecas Python:** Módulos nativos da biblioteca padrão (`re`, `csv`, `pathlib`, manipulação de arquivos e estruturas de contagem), garantindo execução leve e sem necessidade de dependências externas.
- **Banco de Dados & Análise:** Scripts SQL (`DDL`, carga de dados e consultas analíticas) acompanhados de evidências e relatório técnico.

## 📂 Estrutura do Projeto

```text
security-log-analyzer/
├── logs/
│   ├── auth.log                              # Arquivo gerado contendo os registros de eventos e tentativas de login
│   └── logs_convertidos.csv                  # Base estruturada em CSV gerada a partir do auth.log
├── reports/
│   └── report.txt                            # Relatório consolidado gerado pelo analisador em Python
├── sql/
│   ├── docs/
│   │   ├── images/
│   │   │   ├── 01_importacao_11000_registros.png
│   │   │   ├── 02_validacao_carga.png
│   │   │   ├── 03_top_usuarios.png
│   │   │   ├── 04_eventos_frequentes.png
│   │   │   ├── 05_ip_mais_recorrentes.png
│   │   │   ├── 06_falhas_admin.png
│   │   │   └── 07_eventos_mais_recorrentes_admin.png
│   │   └── relatorio_sql.md                  # Relatório analítico detalhado das consultas SQL
│   ├── README.md                             # Documentação específica do módulo SQL
│   ├── consultas.sql                         # Queries analíticas para investigação de incidentes e métricas
│   ├── create_table.sql                      # Script DDL para criação da estrutura da tabela de logs
│   └── import_logs.sql                       # Script de carga/importação do CSV para o banco de dados
├── src/
│   ├── generate_logs.py                      # Script responsável por simular o tráfego e gerar os logs
│   ├── analyzer.py                           # Script responsável por ler os logs, detectar ataques e gerar o relatório
│   └── converter_logs_csv.py                 # Script ETL que converte auth.log para logs_convertidos.csv
├── .gitignore                                # Arquivos e pastas ignorados pelo controle de versão
├── LICENSE                                   # Licença do projeto
└── README.md                                 # Documentação principal do projeto
```

## ⚙️ Como Funciona

O sistema é dividido em quatro etapas principais:

### 1. Geração de Logs (`src/generate_logs.py`)
Para testar a eficácia da detecção, este script cria um cenário simulado gerando quase **13.000 registros** no arquivo `logs/auth.log`. O arquivo contém:
- **Tráfego Normal:** Acessos legítimos de diferentes usuários e endereços IP.
- **Simulação de Ataques:** Picos concentrados de falhas de autenticação vindos de IPs específicos e direcionados a contas críticas (como `admin`), simulando ataques automatizados de força bruta.

### 2. Análise e Detecção em Python (`src/analyzer.py`)
O analisador processa cada linha do arquivo `logs/auth.log` para extrair métricas de segurança:
- Contabiliza o volume total de eventos registrados.
- Filtra e soma todas as falhas de login.
- Identifica qual usuário sofreu o maior número de tentativas falhas.
- Identifica o endereço IP com maior índice de falhas.
- Aplica uma regra de detecção (*threshold*) para sinalizar possíveis ataques de força bruta, salvando o resultado final em `reports/report.txt`.

### 3. Conversão e Estruturação ETL (`src/converter_logs_csv.py`)
Prepara os dados brutos para ingestão em banco de dados:
- Lê o arquivo `logs/auth.log` utilizando expressões regulares (`re`) com grupos nomeados.
- Normaliza a formatação de data/hora (`timestamp_log`) e separa os campos em colunas estruturadas (`timestamp_log`, `nivel`, `usuario`, `ip`, `evento`, `data_evento`).
- Exporta o resultado limpo para `logs/logs_convertidos.csv`.

### 4. Persistência e Análise Investigativa em SQL (`sql/`)
Permite realizar auditorias e cruzamentos avançados diretamente no banco de dados:
- **Modelagem (`sql/create_table.sql`):** Cria a tabela relacional tipada para armazenar os eventos de segurança.
- **Ingestão (`sql/import_logs.sql`):** Realiza a importação dos registros a partir de `logs/logs_convertidos.csv` e valida a integridade da carga.
- **Consultas Analíticas (`sql/consultas.sql`):** Executa queries voltadas à resposta a incidentes, mapeando usuários com maior volume de ocorrências, tipos de eventos mais frequentes, IPs mais recorrentes e análise focada nas falhas e eventos direcionados à conta `admin`.
- **Documentação e Evidências (`sql/README.md` e `sql/docs/`):** Reúne o passo a passo do ambiente SQL, o relatório técnico (`relatorio_sql.md`) e capturas de tela de cada etapa da validação e análise.

## 🚀 Como Executar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/matheusmota-sec/security-log-analyzer.git]
   ```

2. **Gere os logs de autenticação:**
   ```bash
   python src/generate_logs.py
   ```

3. **Execute o analisador de segurança em Python:**
   ```bash
   python src/analyzer.py
   ```

4. **Visualize o relatório gerado em Python:**
   ```bash
   cat reports/report.txt
   ```

5. **Converta os logs para CSV (etapa ETL):**
   ```bash
   python src/converter_logs_csv.py
   ```

6. **Execute a etapa de análise em SQL:**
   No seu SGBD, execute os scripts na seguinte ordem (consulte `sql/README.md` para detalhes):
   1. `sql/create_table.sql` — Criação da tabela.
   2. `sql/import_logs.sql` — Carga dos dados de `logs/logs_convertidos.csv`.
   3. `sql/consultas.sql` — Execução das consultas de auditoria e detecção.

## 📊 Resultados Obtidos

### Relatório Python (`reports/report.txt`)

Abaixo está um exemplo real da saída gerada pelo analisador após processar os logs simulados:

```text
===== SECURITY REPORT =====

Total de eventos: 12968
Falhas de login: 1968

Usuário com mais falhas:
admin (257)

IP com mais falhas:
10.0.0.88 (295)

Possíveis ataques:
ALERTA -> IP 10.0.0.120 registrou 267 falhas
ALERTA -> IP 192.168.1.15 registrou 273 falhas
ALERTA -> IP 192.168.1.20 registrou 291 falhas
ALERTA -> IP 192.168.1.10 registrou 280 falhas
ALERTA -> IP 192.168.1.25 registrou 292 falhas
ALERTA -> IP 10.0.0.50 registrou 255 falhas
ALERTA -> IP 10.0.0.88 registrou 295 falhas
ALERTA -> IP 10.0.0.200 registrou 15 falhas
```

### Análise Relacional (`sql/docs/relatorio_sql.md`)

As consultas em SQL complementam o relatório em Python com visões detalhadas e evidências armazenadas em `sql/docs/images/`, cobrindo:
- Importação e validação de integridade da carga de registros no banco.
- Ranking de usuários mais ativos e distribuição dos eventos mais frequentes.
- Mapeamento dos endereços IP mais recorrentes.
- Investigação específica das tentativas de falha e eventos associados ao usuário privilegiado `admin`.
