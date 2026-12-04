-- =========================================
-- 01 - Importação dos Dados
-- =========================================
-- Importação realizada através do comando
-- COPY presente no arquivo import_logs.sql.



-- =========================================
-- 02 - Validação da Carga
-- =========================================
-- Objetivo:
-- Confirmar que os 11.000 registros foram
-- carregados corretamente.

SELECT COUNT(*)
FROM logs;



-- =========================================
-- 03 - Top Usuários com Mais Logs
-- =========================================
-- Objetivo:
-- Identificar os usuários que mais
-- geraram eventos no ambiente.

SELECT
    usuario,
    COUNT(*) AS total_eventos
FROM logs
GROUP BY usuario
ORDER BY total_eventos DESC;



-- =========================================
-- 04 - Eventos Mais Frequentes
-- =========================================
-- Objetivo:
-- Identificar quais eventos ocorreram
-- com maior frequência.

SELECT
    evento,
    COUNT(*) AS total
FROM logs
GROUP BY evento
ORDER BY total DESC;



-- =========================================
-- 05 - IPs Mais Ativos
-- =========================================
-- Objetivo:
-- Identificar os endereços IP com maior
-- volume de eventos registrados.

SELECT
    ip,
    COUNT(*) AS total
FROM logs
GROUP BY ip
ORDER BY total DESC;



-- =========================================
-- 06 - Total de Eventos do Usuário Admin
-- =========================================
-- Objetivo:
-- Verificar quantos eventos foram
-- registrados para o usuário admin.

SELECT
    usuario,
    COUNT(*) AS total_eventos
FROM logs
WHERE usuario = 'admin'
GROUP BY usuario;



-- =========================================
-- 07 - Eventos Mais Recorrentes do Admin
-- =========================================
-- Objetivo:
-- Identificar quais atividades foram mais
-- executadas pela conta administrativa.

SELECT
    evento,
    COUNT(*) AS total
FROM logs
WHERE usuario = 'admin'
GROUP BY evento
ORDER BY total DESC;