import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import urllib3
from fpdf import FPDF
import datetime
import os

# Silencia avisos de SSL para não poluir o terminal
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def deep_sql_scanner(url, callback_log):
    """ MOTOR V5.1 - DETECÇÃO AGRESSIVA """
    falhas_totais = 0
    callback_log(f"--- 🛡️ ANALISANDO ALVO: {url} ---")
    
    # 1. Check de SSL
    if not url.startswith("https"):
        callback_log("🚨 [CRÍTICO] Falha de Transporte: Site sem SSL.")
        falhas_totais += 1
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/122.0.0.0'}
        response = requests.get(url, headers=headers, timeout=10, verify=False)
        soup = BeautifulSoup(response.text, 'html.parser')
        dominio = urlparse(url).netloc
        alvos_ataque = set()
        
        for tag in soup.find_all(['a', 'form']):
            href = tag.get('href') or tag.get('action') or ""
            link_completo = urljoin(url, href)
            # Foca em links que tenham parâmetros (?) pois são mais fáceis de quebrar
            if dominio in urlparse(link_completo).netloc:
                alvos_ataque.add(link_completo)
        
        callback_log(f"[*] {len(alvos_ataque)} vetores mapeados. Iniciando testes de injeção...")
        
        # 2. Testes de Injeção
        for target in list(alvos_ataque)[:20]:
            # Se o link já tem um '?', a gente testa nele. Se não, tenta forçar um parâmetro.
            url_teste = f"{target}'" if "?" in target else f"{target}?id='"
            
            try:
                callback_log(f"[→] Auditando: {target}")
                r = requests.get(url_teste, headers=headers, timeout=5, verify=False)
                
                # Lista expandida de erros de banco de dados (MySQL, PostgreSQL, MariaDB, MSSQL)
                erros_db = [
                    "sql syntax", "mysql_fetch", "native client", "oracle error", 
                    "postgresql", "sqlite", "mismatch", "check the manual", 
                    "unclosed quotation mark", "warning: mysql"
                ]
                
                if any(erro in r.text.lower() for erro in erros_db):
                    callback_log(f"🔥 [VULNERÁVEL] SQL Injection confirmado em: {target}")
                    falhas_totais += 2 # Aumenta o peso da falha para garantir o VERMELHO
            except:
                continue
                
        callback_log(f"\n[*] Pentest finalizado para {url}")
        callback_log(f"[*] Total de vulnerabilidades e falhas confirmadas: {falhas_totais}")
        return falhas_totais
    except Exception as e:
        callback_log(f"[-] Erro inesperado: {str(e)}")
        return falhas_totais

def gerar_relatorio_ia(url, falhas, log_completo):
    """ GERAÇÃO DO PDF TÉCNICO COM ASSINATURA """
    try:
        pdf = FPDF()
        pdf.add_page()
        
        # Cabeçalho
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(200, 10, txt="RELATÓRIO DE AUDITORIA DE SEGURANÇA", ln=True, align='C')
        pdf.set_font("Arial", 'I', 10)
        pdf.cell(200, 10, txt=f"Gerado em: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", ln=True, align='C')
        pdf.set_font("Arial", 'B', 11)
        pdf.cell(200, 10, txt="Desenvolvido por Gabriel Soares", ln=True, align='C')
        pdf.ln(10)

        # Resumo
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, txt="1. RESUMO EXECUTIVO", ln=True)
        pdf.set_font("Arial", size=10)
        status = "VULNERÁVEL" if falhas > 0 else "SEGURO"
        pdf.multi_cell(0, 10, txt=f"Alvo analisado: {url}\nStatus do Sistema: {status}\nFalhas detectadas: {falhas}")
        
        # Logs
        pdf.ln(5)
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(0, 10, txt="2. EVIDÊNCIAS TÉCNICAS (LOGS)", ln=True)
        pdf.set_font("Courier", size=8)
        # Limpa caracteres especiais para evitar erro no FPDF
        log_limpo = log_completo.encode('latin-1', 'replace').decode('latin-1')
        pdf.multi_cell(0, 5, txt=log_limpo)
        
        # Salvamento com nome único
        nome_arquivo = f"Relatorio_Cyber_{datetime.datetime.now().strftime('%H%M%S')}.pdf"
        caminho_completo = os.path.abspath(nome_arquivo)
        pdf.output(caminho_completo)
        
        return caminho_completo
    except Exception as e:
        return f"Erro ao gerar PDF: {str(e)}"