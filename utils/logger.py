from datetime import datetime

def save_report(target, message):
    with open("scan_report.txt", "a") as f:
        f.write(f"[{datetime.now()}] {target} -> {message}\n")