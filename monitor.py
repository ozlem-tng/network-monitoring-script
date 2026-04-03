import os
import time
from datetime import datetime

hosts = ["google.com", "github.com", "stackoverflow.com"]

def ping_host(host):
    response = os.system(f"ping -n 1 {host}")  # Windows
    return response == 0

def log_result(message):
    with open("log.txt", "a") as file:
        file.write(message + "\n")

for i in range(3):  # 3 kez çalışsın
    print(f"\nCheck {i+1}")
    
    for host in hosts:
        start = time.time()
        status = ping_host(host)
        end = time.time()

        latency = (end - start) * 1000
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if status:
            result = f"{timestamp} - {host} UP - {latency:.2f} ms"
        else:
            result = f"{timestamp} - {host} DOWN"

        print(result)
        log_result(result)

    time.sleep(3)