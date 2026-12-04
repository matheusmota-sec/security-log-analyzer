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