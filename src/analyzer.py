from collections import defaultdict
from pathlib import Path


class txt:
    """Simple text-file helper with read, write, and append operations."""

    def __init__(self, path):
        self.path = Path(path)

    def read(self):
        if not self.path.exists():
            return ""
        return self.path.read_text(encoding="utf-8")

    def write(self, content):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(content, encoding="utf-8")

    def append(self, content):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as file:
            file.write(content)


print("Analyzer iniciado")

project_root = Path(__file__).resolve().parent.parent
total_events = 0
failed_logins = 0

user_failures = defaultdict(int)
ip_failures = defaultdict(int)

with (project_root / "logs" / "auth.log").open("r", encoding="utf-8") as log_file:
    for line in log_file:
        total_events += 1

        if "LOGIN_FAILED" in line:
            failed_logins += 1

            try:
                user = line.split("usuario=", 1)[1].split()[0]
                ip = line.split("ip=", 1)[1].split()[0]

                user_failures[user] += 1
                ip_failures[ip] += 1

            except IndexError:
                continue

most_failed_user = max(
    user_failures,
    key=user_failures.get,
    default="Nenhum"
)

most_failed_ip = max(
    ip_failures,
    key=ip_failures.get,
    default="Nenhum"
)

report_lines = [
    "===== SECURITY REPORT =====",
    "",
    f"Total de eventos: {total_events}",
    f"Falhas de login: {failed_logins}",
    "",
    "Usuário com mais falhas:",
    f"{most_failed_user} ({user_failures.get(most_failed_user, 0)})",
    "",
    "IP com mais falhas:",
    f"{most_failed_ip} ({ip_failures.get(most_failed_ip, 0)})",
    "",
    "Possíveis ataques:",
]

found_attack = False
for ip, count in ip_failures.items():
    if count >= 10:
        found_attack = True
        report_lines.append(f"ALERTA -> IP {ip} registrou {count} falhas")

if not found_attack:
    report_lines.append("Nenhum ataque detectado.")

report = "\n".join(report_lines) + "\n"
report_file = txt(project_root / "reports" / "report.txt")
report_file.write(report)

print(report)