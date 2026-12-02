import logging
import random
from datetime import datetime, timedelta

logger = logging.getLogger("AUTH")
logger.setLevel(logging.INFO)

# Configure logging
handler = logging.FileHandler(
    "logs/auth.log",
    mode="w",
    encoding="utf-8"
)
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

# Usuários
users = [
    "admin", 
    "suporte.n1",
     "analista",
     "financeiro01", 
     "financeiro02",
     "rh01", 
     "diretoria",
     "usuario01", 
     "usuario02"
]

# IPs Internos
internal_ips = [
    "192.168.1.10",
    "192.168.1.15",
    "192.168.1.20",
    "192.168.1.25",
    "10.0.0.50",
    "10.0.0.88",
    "10.0.0.120",
]

eventos_normais = [
    "Login bem-sucedido",
    "Senha resetada com sucesso",
    "privilégio concedido",
    "privilégio revogado",
    ]

TOTAL_LOGS = 10000

print("Gerando logs de autenticação...")
for _ in range(TOTAL_LOGS):
    # Escolher um usuário aleatório
    user = random.choice(users)

    # Escolher um IP aleatório
    ip = random.choice(internal_ips)

    # Escolher um evento aleatório
    evento = random.choice(eventos_normais)

    # Gerar uma data e hora aleatória dentro do último mês
    start_date = datetime.now() - timedelta(days=30)
    random_date = start_date + timedelta(
        seconds=random.randint(0, int((datetime.now() - start_date).total_seconds()))
    )

    # Registrar o log
    logger.info(f"Usuário: {user}, IP: {ip}, Evento: {evento}, Data/Hora: {random_date.strftime('%Y-%m-%d %H:%M:%S')}")

    ## Adicionar eventos de falha de autenticação aleatoriamente
    if random.random() < 0.1:  # 10% de chance de falha
        failed_event = "Falha de autenticação"
        logger.warning(f"Usuário: {user}, IP: {ip}, Evento: {failed_event}, Data/Hora: {random_date.strftime('%Y-%m-%d %H:%M:%S')}")

        #Simular tentativas de login suspeitas
        for _ in range(random.randint(1, 3)):
         logger.warning(
             "LOGIN_FAILED usuario=%s ip=%s tentativa_suspeita=%s",
             user,
             ip,
             random.randint(1, 3),
         )
       
    print("Simulando ataque brute force...")

for _ in range(15):
    logger.warning(
        "LOGIN_FAILED usuario=admin ip=10.0.0.200"
    )


print("Logs gerados com sucesso!")