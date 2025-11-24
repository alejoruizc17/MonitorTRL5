import paramiko

def get_linux_metrics(host, username, password, port=22):
    metrics = {}

    try:
        # Crear cliente SSH
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(host, port=port, username=username, password=password)

        # CPU
        stdin, stdout, stderr = ssh.exec_command("grep 'cpu ' /proc/stat")
        cpu_line = stdout.read().decode().strip()
        metrics["cpu_raw"] = cpu_line

        # RAM
        stdin, stdout, stderr = ssh.exec_command("free -m")
        mem_output = stdout.read().decode().strip()
        metrics["memory_raw"] = mem_output

        # DISCO
        stdin, stdout, stderr = ssh.exec_command("df -h /")
        disk_output = stdout.read().decode().strip()
        metrics["disk_raw"] = disk_output

        # UPTIME
        stdin, stdout, stderr = ssh.exec_command("uptime -p")
        uptime_output = stdout.read().decode().strip()
        metrics["uptime"] = uptime_output

        ssh.close()

        return {
            "status": "success",
            "host": host,
            "system": "linux",
            "metrics": metrics
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

