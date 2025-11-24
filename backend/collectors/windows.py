import winrm

def get_windows_metrics(host, username, password):
    try:
        session = winrm.Session(
            f'http://{host}:5985/wsman',
            auth=(username, password)
        )

        # CPU
        cpu = session.run_cmd("wmic cpu get loadpercentage").std_out.decode().strip()

        # RAM
        ram = session.run_cmd("wmic OS get FreePhysicalMemory,TotalVisibleMemorySize").std_out.decode().strip()

        # DISK
        disk = session.run_cmd("wmic logicaldisk get caption,freespace,size").std_out.decode().strip()

        # UPTIME
        uptime = session.run_cmd("wmic os get lastbootuptime").std_out.decode().strip()

        # ESTRUCTURA CONSISTENTE
        return {
            "status": "success",
            "host": host,
            "system": "windows",
            "metrics": {
                "cpu": cpu,
                "ram": ram,
                "disk": disk,
                "uptime_raw": uptime
            }
        }

    except Exception as e:
        return {
            "status": "error",
            "host": host,
            "system": "windows",
            "message": str(e)
        }
