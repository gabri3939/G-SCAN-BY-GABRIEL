import sys
from colorama import Fore, Style
# Importações corrigidas e padronizadas
from utils.display import print_banner, print_status
from core.network import check_connectivity, scan_common_ports
from core.web_analyzer import analyze_headers
from core.scanners import check_sql_injection

def main():
    print_banner()
    target = input(f"{Fore.YELLOW}Insira a URL (ex: https://google.com): {Style.RESET_ALL}").strip()
    
    if not target.startswith("http"):
        print_status("URL inválida! Comece com http:// ou https://", "error")
        return

    if check_connectivity(target):
        print("\n" + "="*40)
        print_status("Iniciando varredura completa...", "info")
        
        # Executa as funções dos módulos
        scan_common_ports(target)
        analyze_headers(target)
        check_sql_injection(target)
        
        print("="*40)
        print_status("Varredura finalizada com sucesso!", "success")

if __name__ == "__main__":
    main()