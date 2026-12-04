# Análise SQL dos Logs de Segurança

## Visão Geral

Esta etapa do projeto teve como objetivo estruturar e analisar logs de autenticação utilizando o PostgreSQL.

Os logs gerados pelo sistema foram convertidos para CSV por meio de um script em Python e posteriormente importados para uma base de dados PostgreSQL para análise.

### Fluxo do processo

```text
auth.log
    ↓
Python
    ↓
logs_convertidos.csv
    ↓
PostgreSQL
    ↓
Consultas SQL
    ↓
Análise dos resultados
```

---

## Estrutura

```text
sql/

├── create_table.sql
├── import_logs.sql
├── consultas.sql
└── docs/
 └──images
 └──relatorio_sql.md
```

---

## Modelagem da Tabela

```sql
CREATE TABLE logs (
    id SERIAL PRIMARY KEY,
    timestamp_log TIMESTAMP,
    nivel VARCHAR(20),
    usuario VARCHAR(50),
    ip VARCHAR(45),
    evento TEXT,
    data_evento TIMESTAMP
);
```

---

## Importação dos Dados

Os dados foram carregados utilizando o comando `COPY`.

### Resultado da importação

- 11.000 registros importados com sucesso.

---

## Consultas Realizadas

### Validação da Carga

```sql
SELECT COUNT(*)
FROM logs;
```

**Objetivo:**

Confirmar a quantidade de registros importados.

---

### Top Usuários com Mais Eventos

```sql
SELECT
    usuario,
    COUNT(*) AS total_eventos
FROM logs
GROUP BY usuario
ORDER BY total_eventos DESC;
```

**Objetivo:**

Identificar os usuários que mais geraram logs.

---

### Eventos Mais Frequentes

```sql
SELECT
    evento,
    COUNT(*) AS total
FROM logs
GROUP BY evento
ORDER BY total DESC;
```

**Objetivo:**

Identificar os eventos mais recorrentes do ambiente.

---

### IPs Mais Ativos

```sql
SELECT
    ip,
    COUNT(*) AS total
FROM logs
GROUP BY ip
ORDER BY total DESC;
```

**Objetivo:**

Identificar os endereços IP com maior volume de atividade.

---

### Análise do Usuário Admin

```sql
SELECT
    usuario,
    COUNT(*) AS total_eventos
FROM logs
WHERE*usuario = 'admin'
GROUP BY usuario*
```

**Objetivo:**

Analisar a atividade da conta administrativa.

---

### Eventos Mais Recorrentes do Admin

```sql
SELECT
    evento,
    COUNT(*) AS total
FROM logs
WHERE usuario = 'admin'
GROUP BY evento
ORDER BY total DESC;
```

**Objetivo:**

Identificar as ações mais executadas pela conta administrativa.

---

## Tecnologias Utilizadas

- PostgreSQL
- SQL
- Python
- CSV
- Git
- GitHub

---

## Competências Demonstradas

- Modelagem de dados
- Processamento de logs
- Python
- Importação de dados em PostgreSQL
- Consultas SQL
- Agregação de dados
- Análise exploratória de dados
- Investigação de eventos de segurança

---

## Resultados Obtidos

- Conversão de logs semiestruturados para CSV utilizando Python e Expressões Regulares.
- Importação de aproximadamente 11.000 registros para PostgreSQL.
- Análise dos usuários mais ativos do ambiente.
- Identificação dos eventos mais recorrentes.
- Identificação dos IPs com maior volume de atividades.
- Investigação específica do usuário administrativo.
- Aplicação de consultas SQL utilizando filtros, agregações e ordenação de resultados.