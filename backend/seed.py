from database.db import create_credential, create_server

print("===== Cargando datos iniciales =====")

# Credenciales para Linux
linux_cred = create_credential(
    username="monitor",
    password="monitor2025",
    type="linux",
    description="Credencial de prueba para Linux (WSL)"
)
print(f"Credencial Linux creada con ID: {linux_cred['cred_id']}")

# Credenciales para Windows
windows_cred = create_credential(
    username="arc",
    password="alejoruizc17}",
    type="windows",
    description="Credencial de prueba para Windows VM"
)
print(f"Credencial Windows creada con ID: {windows_cred['cred_id']}")

# Servidor Linux
server_linux = create_server(
    hostname="ubuntu-wsl",
    ip_address="172.24.245.67",
    system="linux",
    cred_id=linux_cred["cred_id"]
)
print(f"Servidor Linux registrado con ID: {server_linux['server_id']}")

# Servidor Windows
server_windows = create_server(
    hostname="windows-vm",
    ip_address="192.168.20.93",
    system="windows",
    cred_id=windows_cred["cred_id"]
)
print(f"Servidor Windows registrado con ID: {server_windows['server_id']}")

print("===== Seed completado =====")

