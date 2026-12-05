
import psutil

def get_server_stats():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return {
        "cpu": cpu,
        "ram": memory.percent,
        "ram_available": round(memory.available / (1024 ** 3), 2),
        "disk": disk.percent,
        "disk_free": round(disk.free / (1024 ** 3), 2)
    }

if __name__ == "__main__":
    print("CLOUDWATCH PRO - SERVER MONITORING")
    print(get_server_stats())
