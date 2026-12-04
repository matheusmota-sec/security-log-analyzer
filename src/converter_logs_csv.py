import csv
import re

print("SCRIPT INICIADO")

arquivo_log = "logs/auth.log"
arquivo_csv = "logs/logs_convertidos.csv"

padrao = re.compile(
    r"^(?P<timestamp_log>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2},\d{3})\s+-\s+"
    r"(?P<nivel>[A-Z]+)\s+-\s+"
    r"Usuário:\s*(?P<usuario>[^,]+),\s*"
    r"IP:\s*(?P<ip>[^,]+),\s*"
    r"Evento:\s*(?P<evento>.*?),\s*"
    r"Data/Hora:\s*(?P<data_evento>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})$"
)

colunas = [
    "timestamp_log",
    "nivel",
    "usuario",
    "ip",
    "evento",
    "data_evento"
]

total_registros = 0

with open(arquivo_log, "r", encoding="utf-8") as f_log, \
     open(arquivo_csv, "w", newline="", encoding="utf-8") as f_csv:

    escritor = csv.DictWriter(
        f_csv,
        fieldnames=colunas,
        delimiter=","
    )

    escritor.writeheader()

    for num_linha, linha in enumerate(f_log, start=1):
        linha = linha.strip()

        if not linha:
            continue

        match = padrao.match(linha)

        if match:
            dados = match.groupdict()

            dados["timestamp_log"] = (
                dados["timestamp_log"]
                .replace(",", ".")
            )

            escritor.writerow(dados)
            total_registros += 1

        else:
            print(
                f"Aviso: linha {num_linha} ignorada "
                f"(fora do padrão): {linha}"
            )

print("Conversão concluída!")
print(f"Registros convertidos: {total_registros}")
print(f"Arquivo gerado: {arquivo_csv}")