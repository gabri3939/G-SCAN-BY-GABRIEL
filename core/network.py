import socket
import requests
from utils.display import print_status

def check_connectivity(url):
    try:
        # Limpa a URL para extrair o host
        clean_url = url.replace("https://", "").replace("http://", "").split('/')[0]
        print_status(f"Analisando alvo: {clean_url}", "info")
        
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print_status("Alvo Online (HTTP 200).", "success")
            if url.startswith("https"):
                print_status("Criptografia SSL/TLS ativa.", "success")
            else:
                print_status("Atenção: Site sem HTTPS!", "warning")
            return True
    except Exception as e:
        print_status(f"Erro de conexão: {e}", "error")
        return False

def scan_common_ports(host):
    # Portas: FTP, SSH, HTTP, HTTPS, MySQL
    ports = [21, 22, 80, 443, 3306]
    target_ip = socket.gethostbyname(host.replace("https://", "").replace("http://", "").split('/')[0])
    print_status(f"IP Detectado: {target_ip}", "info")
    
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target_ip, port))
        if result == 0:
            print_status(f"Porta {port} (ABERTA)", "warning")
        sock.close()