CREATE TABLE logs (
    id SERIAL PRIMARY KEY,
    timestamp_log TIMESTAMP,
    nivel VARCHAR(20),
    usuario VARCHAR(50),
    ip VARCHAR(45),
    evento TEXT,
    data_evento TIMESTAMP
);