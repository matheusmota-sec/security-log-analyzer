# 🛡️ Analisador de Logs de Segurança (Security Log Analyzer)

Projeto desenvolvido em **Python** com o objetivo de simular registros de autenticação de sistemas (`auth.log`) e automatizar a detecção de atividades maliciosas, como tentativas de ataques de força bruta (*Brute Force*).

## 🎯 Objetivo do Projeto

Em ambientes corporativos e de segurança defensiva (*Blue Team* / *SOC*), monitorar arquivos de log manualmente é inviável devido ao grande volume de dados. Este projeto resolve esse problema criando um fluxo completo em Python: desde a geração de massa de dados realista até o processamento, identificação de anomalias e geração de relatórios de incidentes.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Bibliotecas:** Módulos nativos da biblioteca padrão do Python (manipulação de arquivos, expressões regulares/strings e estruturas de contagem), garantindo execução leve e sem necessidade de dependências externas.

## 📂 Estrutura do Projeto

~~~text
security-log-analyzer/
├── logs/
│   └── auth.log          # Arquivo gerado contendo os registros de eventos e tentativas de login
├── reports/
│   └── report.txt        # Relatório consolidado gerado após a análise dos logs
├── src/
│   ├── generate_logs.py  # Script responsável por simular o tráfego e gerar os logs
│   └── analyzer.py       # Script responsável por ler os logs, detectar ataques e gerar o relatório
├── .gitignore            # Arquivos e pastas ignorados pelo controle de versão
└── LICENSE               # Licença do projeto
~~~

## ⚙️ Como Funciona

O sistema é dividido em duas etapas principais:

### 1. Geração de Logs (`src/generate_logs.py`)
Para testar a eficácia da detecção, este script cria um cenário simulado gerando quase **13.000 registros** no arquivo `logs/auth.log`. O arquivo contém:
* **Tráfego Normal:** Acessos legítimos de diferentes usuários e endereços IP.
* **Simulação de Ataques:** Picos concentrados de falhas de autenticação vindos de IPs específicos e direcionados a contas críticas (como `admin`), simulando ataques automatizados de força bruta.

### 2. Análise e Detecção (`src/analyzer.py`)
O analisador processa cada linha do arquivo `logs/auth.log` para extrair métricas de segurança:
* Contabiliza o volume total de eventos registrados.
* Filtra e soma todas as falhas de login.
* Identifica qual usuário sofreu o maior número de tentativas falhas.
* Identifica o endereço IP com maior índice de falhas.
* Aplica uma regra de detecção (*threshold*) para sinalizar possíveis ataques de força bruta, salvando o resultado final em `reports/report.txt`.

## 🚀 Como Executar

1. **Clone o repositório:**
   ~~~bash
   git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
   cd seu-repositorio
   ~~~

2. **Gere os logs de autenticação:**
   ~~~bash
   python src/generate_logs.py
   ~~~

3. **Execute o analisador de segurança:**
   ~~~bash
   python src/analyzer.py
   ~~~

4. **Visualize o relatório gerado:**
   Abra o arquivo `reports/report.txt` ou visualize pelo terminal:
   ~~~bash
   cat reports/report.txt
   ~~~

## 📊 Resultado Obtido (`reports/report.txt`)

Abaixo está um exemplo real da saída gerada pelo analisador após processar os logs simulados:

~~~text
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
~~~

## 📄 Licença

Este projeto está sob a licença especificada no arquivo `LICENSE`.
