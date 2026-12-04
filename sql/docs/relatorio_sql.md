
# Relatório SQL - Security Log Analyzer

## 1. Importação dos Dados
Os logs convertidos para CSV foram carregados no PostgreSQL utilizando o comando COPY.

Consulta:
```text
COPY logs (
    timestamp_log,
    nivel,
    usuario,
    ip,
    evento,
    data_evento
)
FROM 'C:/Users/mathe/OneDrive/Desktop/security-log-analyzer/logs/logs_convertidos.csv'
DELIMITER ','
CSV HEADER;
```
Imagem:

![Importação](images/01_importacao_11000_registros.png)
### Resultado observado

- Aproximadamente 11.000 registros foram carregados com sucesso para o PostgreSQL.
- O processo de importação foi realizado utilizando o comando COPY.
- Os dados ficaram disponíveis para consultas e análises posteriores.

---
## 2. Validação da Carga
Consulta:
```text
SELECT COUNT(*)
FROM logs;
```
Imagem:

![Validação da carga](images/02_validacao_carga.png)

### Resultado observado

- A consulta confirmou a presença de 11.000 registros na tabela.
- A validação garantiu a integridade da carga realizada.
- Os dados estavam prontos para a etapa de análise exploratória.
---

## 3. Top Usuários com Mais Logs
Consulta:
```text
SELECT
    usuario,
    COUNT(*) AS total_eventos
FROM logs
GROUP BY usuario
ORDER BY total_eventos DESC;
```
Imagem:

![TopUsuarios](images/03_top_usuarios.png)

### Resultado observado

- O usuário admin apresentou o maior volume de eventos.
- Os demais usuários apresentaram distribuição relativamente equilibrada.
- A consulta permitiu identificar as contas mais ativas do ambiente.
---

# 04. Eventos Mais Frequentes
Consulta:

```text
SELECT
    evento,
    COUNT(*) AS total
FROM logs
GROUP BY evento
ORDER BY total DESC;
```
Imagem:

![EventosFrequentes](images/04_eventos_frequentes.png)

### Resultado observado

- Foi possível identificar os eventos mais recorrentes registrados no ambiente.
- Operações relacionadas à autenticação e gerenciamento de privilégios apresentaram alta frequência.
- A consulta auxiliou na compreensão dos padrões gerais de utilização do sistema.
---

# 05 - IPs Mais Recorrentes
Consulta:
```text
SELECT
    ip,
    COUNT(*) AS total
FROM logs
GROUP BY ip
ORDER BY total DESC;
```

Imagem:

![IPs Mais Recorrentes](images/05_ip_mais_recorrentes.png)

### Resultado observado

- Foi possível identificar os endereços IP que geraram o maior volume de eventos no ambiente.
- A consulta permitiu visualizar padrões de atividade concentrados em determinados IPs.
- Os IPs mais frequentes podem indicar estações, servidores ou contas com maior utilização.
- Este tipo de análise é útil para monitoramento, auditoria e investigação de eventos de segurança.
---

# 06 - Falhas do Usuário Admin
Consulta:
```text
SELECT
    usuario,
    COUNT(*) AS total_eventos
FROM logs
WHERE usuario = 'admin'
GROUP BY usuario;
```

Imagem:

![](images/06_falhas_admin.png)

### Resultado observado

- Foram identificados eventos de falha associados à conta administrativa.
- A consulta permitiu localizar ocorrências relevantes para análise de segurança.
- Os registros podem ser utilizados como ponto de partida para investigações mais detalhadas.
---

# 07 - Eventos Mais Recorrentes do Usuário Admin
Consulta:
```text
SELECT
    evento,
    COUNT(*) AS total
FROM logs
WHERE usuario = 'admin'
GROUP BY evento
ORDER BY total DESC;
```

Imagem:

![](images/07_eventos_mais_recorrentes_admin.png)

### Resultado observado

- Foi possível identificar quais atividades foram executadas com maior frequência pelo usuário admin.
- A consulta revelou o comportamento predominante da conta administrativa.
- O resultado auxilia na priorização de eventos para monitoramento e auditoria.

---

# Conclusão

O projeto demonstrou um fluxo completo de análise de logs de segurança:

```text
auth.log
    ↓
Python 
    ↓
CSV
    ↓
PostgreSQL
    ↓
Consultas SQL
    ↓
Análise dos resultados
```

### Competências aplicadas

- Python
- PostgreSQL
- SQL
- Análise exploratória de dados
- Processamento de logs
- Investigação de eventos de segurança