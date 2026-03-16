import pandas as pd
import random
from datetime import datetime, timedelta

def generate_fake_logs(filename="data/access.log", num_entries=1000):
    ips = ["192.168.1.10", "10.0.0.5", "172.16.0.20"]
    endpoints = ["/home", "/login", "/api/v1/user", "/products", "/contact"]
    methods = ["GET", "POST"]
    
    logs = []
    start_time = datetime.now()

    for i in range(num_entries):
        is_anomaly = random.random() < 0.05  # 5% šance na útok
        timestamp = start_time + timedelta(seconds=i * random.randint(1, 30))
        
        if is_anomaly:
            # Typy útoků
            attack_type = random.choice(["SQLi", "BruteForce", "PathTraversal"])
            if attack_type == "SQLi":
                ip = "66.66.66.66"
                url = "/api/v1/user?id=' OR 1=1 --"
                status = 200
            elif attack_type == "BruteForce":
                ip = "77.77.77.77"
                url = "/login"
                status = 401
            else:
                ip = "88.88.88.88"
                url = "/../../etc/passwd"
                status = 403
        else:
            # Normální provoz
            ip = random.choice(ips)
            url = random.choice(endpoints)
            status = random.choice([200, 200, 200, 404]) # Většinou OK

        method = "POST" if "login" in url else random.choice(methods)
        log_line = f'{ip} - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S")}] "{method} {url} HTTP/1.1" {status} {random.randint(100, 5000)}'
        logs.append(log_line)

    with open(filename, "w") as f:
        f.write("\n".join(logs))
    print(f"✅ Vygenerováno {num_entries} řádků do {filename}")

if __name__ == "__main__":
    generate_fake_logs()
