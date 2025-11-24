from apscheduler.schedulers.asyncio import AsyncIOScheduler
from collectors.linux import get_linux_metrics
from collectors.windows import get_windows_metrics
from database.db import SessionLocal, Server, Credential, save_metric, save_alert
import re


def check_alerts(result):
    print("\n==================== ALERT DEBUG ====================")

    host = result.get("host")
    system = result.get("system")

    # MUY IMPORTANTE:
    metrics = result.get("metrics", result)

    print("[DEBUG] Host:", host)
    print("[DEBUG] System:", system)
    print("[DEBUG] Metrics dict:", metrics)

    # CPU WINDOWS
    if system == "windows":
        try:
            cpu_raw = metrics.get("cpu")
            print("[DEBUG RAW CPU WINDOWS]:", cpu_raw)
            cpu_vals = re.findall(r"\d+", cpu_raw)
            cpu = int(cpu_vals[0]) if cpu_vals else 0

            print("[DEBUG CPU WINDOWS PARSED]:", cpu)

            if cpu > 2:
                save_alert(host, system, "cpu_high", f"CPU at {cpu}%", "critical")
                print("[ALERT] CPU HIGH Windows")
        except Exception as e:
            print("[ERROR WINDOWS CPU]:", e)

    # CPU LINUX
    if system == "linux":
        try:
            cpu_raw = metrics.get("cpu_raw") or metrics.get("cpu")
            print("[DEBUG RAW CPU LINUX]:", cpu_raw)
            parts = cpu_raw.split()
            idle = int(parts[4])
            total = sum(int(x) for x in parts[1:])
            cpu_usage = 100 - (idle * 100 / total)
            print("[DEBUG CPU LINUX PARSED]:", cpu_usage)

            if cpu_usage > 2:
                save_alert(host, system, "cpu_high", f"CPU at {cpu_usage:.1f}%", "critical")
                print("[ALERT] CPU HIGH Linux")
        except Exception as e:
            print("[ERROR LINUX CPU]:", e)

    # RAM WINDOWS
    if system == "windows":
        try:
            ram_raw = metrics.get("ram")
            nums = re.findall(r"\d+", ram_raw)
            free, total = int(nums[0]), int(nums[1])
            used_pct = 100 - (free * 100 / total)
            print("[DEBUG RAM WINDOWS]:", used_pct)

            if used_pct > 2:
                save_alert(host, system, "ram_high", f"RAM usage {used_pct:.1f}%", "critical")
                print("[ALERT] RAM Windows")
        except Exception as e:
            print("[ERROR WINDOWS RAM]:", e)

    # RAM LINUX
    if system == "linux":
        try:
            mem_raw = metrics.get("memory_raw") or metrics.get("memory")
            lines = mem_raw.splitlines()
            parts = lines[1].split()
            total = int(parts[1])
            used = int(parts[2])
            used_pct = used * 100 / total
            print("[DEBUG RAM LINUX]:", used_pct)

            if used_pct > 2:
                save_alert(host, system, "ram_high", f"RAM usage {used_pct:.1f}%", "critical")
                print("[ALERT] RAM Linux")
        except Exception as e:
            print("[ERROR LINUX RAM]:", e)

    # DISK WINDOWS
    if system == "windows":
        try:
            disk_raw = metrics.get("disk")
            nums = re.findall(r"\d+", disk_raw)
            free, total = int(nums[1]), int(nums[2])
            free_pct = free * 100 / total
            print("[DEBUG DISK WINDOWS]:", free_pct)

            if free_pct < 98:
                save_alert(host, system, "disk_low", f"Disk free {free_pct:.1f}%", "critical")
                print("[ALERT] DISK Windows")
        except Exception as e:
            print("[ERROR WINDOWS DISK]:", e)

    # DISK LINUX
    if system == "linux":
        try:
            disk_raw = metrics.get("disk_raw") or metrics.get("disk")
            cols = disk_raw.split()
            size = float(cols[1].replace("G", ""))
            free = float(cols[3].replace("G", ""))
            free_pct = free * 100 / size
            print("[DEBUG DISK LINUX]:", free_pct)

            if free_pct < 98:
                save_alert(host, system, "disk_low", f"Disk free {free_pct:.1f}%", "critical")
                print("[ALERT] DISK Linux")
        except Exception as e:
            print("[ERROR LINUX DISK]:", e)

    print("==================== END ALERT DEBUG ====================\n")


async def run_monitoring():
    print("[DEBUG] run_monitoring() ejecutándose…")

    session = SessionLocal()
    servers = session.query(Server).all()

    for srv in servers:
        cred = session.query(Credential).filter(Credential.id == srv.cred_id).first()

        if not cred:
            print(f"[ERROR] No credential for server {srv.hostname}")
            continue

        try:
            if srv.system == "linux":
                result = get_linux_metrics(srv.ip_address, cred.username, cred.password)
            else:
                result = get_windows_metrics(srv.ip_address, cred.username, cred.password)

            if result["status"] == "success":
                save_metric(result)
                check_alerts(result)
                print(f"[OK] Metrics saved for {srv.hostname}")
            else:
                print(f"[ERROR] Failed to collect from {srv.hostname}: {result}")

        except Exception as e:
            print(f"[ERROR] Exception with server {srv.hostname}: {e}")

    session.close()
    print("[DEBUG] run_monitoring() terminó.")


def start_scheduler():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(run_monitoring, "interval", seconds=20)
    scheduler.start()
    print("[SCHEDULER] Scheduler AsyncIO iniciado cada 20 segundos")
