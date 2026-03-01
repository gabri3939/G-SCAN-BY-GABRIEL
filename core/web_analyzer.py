import requests
from utils.display import print_status

def analyze_headers(url):
    print_status("Verificando vulnerabilidades de Headers...", "info")
    try:
        headers = requests.get(url, timeout=5).headers
        sec_headers = ["X-Frame-Options", "Content-Security-Policy", "X-Content-Type-Options"]
        
        for h in sec_headers:
            if h in headers:
                print_status(f"Seguro: Header {h} presente.", "success")
            else:
                print_status(f"VULNERÁVEL: Falta o header {h}!", "error")
    except Exception as e:
        print_status(f"Erro na análise web: {e}", "error")