import customtkinter as ctk
import os
from core.scanners import deep_sql_scanner, gerar_relatorio_ia

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Analise de Vulnerabilidades - G-SCANNER")
        self.geometry("750x780")
        self.pdf_gerado = None

        # Título Estilizado
        self.label = ctk.CTkLabel(self, text=" G-SCANNER PRO", font=("Arial", 30, "bold"), text_color="#1f538d")
        self.label.pack(pady=20)

        # Entrada de URL
        self.url_entry = ctk.CTkEntry(self, placeholder_text="Digite a URL do alvo (ex: http://alvo.com)", width=550, height=45)
        self.url_entry.pack(pady=10)

        # Frame de Ações
        self.frame_btns = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_btns.pack(pady=15)

        self.btn_run = ctk.CTkButton(self.frame_btns, text="INICIAR PENTEST", fg_color="#cc0000", hover_color="#880000", width=220, height=45, font=("Arial", 15, "bold"), command=self.start_scan)
        self.btn_run.grid(row=0, column=0, padx=15)

        self.btn_pdf = ctk.CTkButton(self.frame_btns, text=" ABRIR RELATÓRIO", fg_color="gray", state="disabled", width=220, height=45, font=("Arial", 15, "bold"), command=self.baixar_pdf)
        self.btn_pdf.grid(row=0, column=1, padx=15)

        # Badge de Status de Segurança
        self.status_indicator = ctk.CTkLabel(self, text="AGUARDANDO COMANDO...", font=("Arial", 18, "bold"), text_color="yellow")
        self.status_indicator.pack(pady=10)

        # Console de Logs
        self.log_area = ctk.CTkTextbox(self, width=710, height=380, font=("Consolas", 12), border_width=2, border_color="#1f538d")
        self.log_area.pack(pady=10)

        # Rodapé de Autoria
        self.footer = ctk.CTkLabel(self, text="Desenvolvido por Gabriel Soares | ", font=("Arial", 12, "italic"), text_color="#555555")
        self.footer.pack(side="bottom", pady=15)

    def write_log(self, mensagem):
        self.log_area.insert("end", mensagem + "\n")
        self.log_area.see("end")
        self.update_idletasks()

    def baixar_pdf(self):
        """ Abre o PDF gerado no leitor padrão do Windows """
        if self.pdf_gerado and os.path.exists(self.pdf_gerado):
            os.startfile(self.pdf_gerado)
        else:
            self.write_log(" ERRO: Arquivo PDF não localizado no sistema.")

    def start_scan(self):
        url = self.url_entry.get()
        if not url: 
            self.write_log(" Por favor, insira uma URL válida.")
            return
        
        # Reset de Interface
        self.log_area.delete("0.0", "end")
        self.btn_pdf.configure(state="disabled", fg_color="gray")
        self.status_indicator.configure(text=" ANALISANDO VETORES...", text_color="yellow")
        
        # Executa o Motor de Scan
        falhas = deep_sql_scanner(url, self.write_log)
        
        # Lógica de Cores de Segurança
        if falhas == 0:
            self.status_indicator.configure(text=" STATUS: SEGURO", text_color="#00ff00")
        elif 1 <= falhas <= 2:
            self.status_indicator.configure(text=" STATUS: PRECISA DE ANÁLISE", text_color="#ffcc00") # Amarelo/Laranja
        else:
            self.status_indicator.configure(text=" STATUS: NÃO SEGURO / VULNERÁVEL", text_color="#ff0000")

        # Geração do Relatório
        self.write_log("\n[🧠] PROCESSANDO RELATÓRIO FINAL...")
        log_txt = self.log_area.get("1.0", "end")
        resultado_caminho = gerar_relatorio_ia(url, falhas, log_txt)
        
        # Verifica se o PDF foi criado com sucesso
        if os.path.exists(resultado_caminho):
            self.pdf_gerado = resultado_caminho
            self.write_log(f" RELATÓRIO GERADO COM SUCESSO!")
            self.btn_pdf.configure(state="normal", fg_color="#2ecc71") # Botão fica verde
        else:
            self.write_log(f"❌ FALHA NA GERAÇÃO DO PDF: {resultado_caminho}")

if __name__ == "__main__":
    app = App()
    app.mainloop()