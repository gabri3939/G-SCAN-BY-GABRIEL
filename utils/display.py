from colorama import Fore, Style, init

# Inicializa o colorama
init(autoreset=True)

def print_banner():
    print(f"{Fore.CYAN}####################################################")
    print(f"{Fore.GREEN}           G-SCANNER: VULN DETECTOR PRO          ")
    print(f"{Fore.CYAN}####################################################")
    print(f"{Style.BRIGHT}{Fore.WHITE} Status: Online | Desenvolvedor: Gabriel | v1.0\n")

def print_status(message, type="info"):
    if type == "info":
        print(f"{Fore.BLUE}[*] {Fore.WHITE}{message}")
    elif type == "success":
        print(f"{Fore.GREEN}[+] {Fore.WHITE}{message}")
    elif type == "warning":
        print(f"{Fore.YELLOW}[!] {Fore.WHITE}{message}")
    elif type == "error":
        print(f"{Fore.RED}[-] {Fore.WHITE}{message}")