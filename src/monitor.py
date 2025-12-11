#!/usr/bin/env python3
import psutil
import os
import time


def format_bytes(bytes_value):
    """
    Convierte un número de bytes a un formato legible (KB/MB/GB).
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_value < 1024:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024
    return f"{bytes_value:.2f} PB"


def clear_screen():
    """
    Limpia la consola de forma compatible con Windows y Unix.
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def get_root_path():
    """
    Devuelve la ruta raíz del sistema (portable).
    """
    return os.path.abspath(os.sep)


def get_metrics():
    """
    Obtiene las métricas principales del sistema:
    - CPU%
    - Memoria total/uso
    - Procesos activos
    - Disco raíz
    """
    cpu = psutil.cpu_percent(interval=1)  # mide uso durante 1 segundo
    memoria = psutil.virtual_memory()
    procesos_count = len(psutil.pids())
    disco = psutil.disk_usage(get_root_path())

    return {
        "cpu": cpu,
        "memory": memoria,
        "processes": procesos_count,
        "disk": disco
    }


def main():
    """
    Loop principal del monitor.
    Actualiza valores cada segundo hasta Ctrl+C.
    """
    try:
        while True:
            clear_screen()
            metrics = get_metrics()

            print("=== MONITOR BÁSICO DEL SISTEMA ===\n")

            # CPU
            print(f"Uso de CPU:        {metrics['cpu']}%")

            # RAM
            mem = metrics["memory"]
            print(f"Uso de RAM:        {mem.percent}% "
                  f"({format_bytes(mem.used)} / {format_bytes(mem.total)})")

            # Procesos
            print(f"Procesos activos:  {metrics['processes']}")

            # Disco
            disk = metrics["disk"]
            print(f"Uso de disco:      {disk.percent}% "
                  f"({format_bytes(disk.used)} / {format_bytes(disk.total)})")

            print("\nPresiona Ctrl+C para salir.")

    except KeyboardInterrupt:
        print("\nMonitor detenido por el usuario.\n")


if __name__ == "__main__":
    main()
