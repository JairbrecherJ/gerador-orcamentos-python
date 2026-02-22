import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from datetime import datetime, timedelta

# Configuração visual do Sistema
ctk.set_appearance_mode("dark")  # Opções: "dark", "light"
ctk.set_default_color_theme("blue") # Opções: "blue", "green", "dark-blue"

class Orcamento:
    def __init__(self, cliente, servico, valor, pagamento):
        self.cliente = cliente
        self.servico = servico
        self.valor = valor
        self.pagamento = pagamento
        self.data = datetime.now().strftime("%d/%m/%Y")
        self.validade = (datetime.now() + timedelta(days=7)).strftime("%d/%m/%Y")

class PDFGerador(FPDF):
    def header(self):
        self.set_fill_color(44, 62, 80) # Azul Petróleo Escuro
        self.rect(0, 0, 210, 40, 'F')
        self.set_font("helvetica", "B", 22)
        self.set_text_color(255, 255, 255)
        self.set_y(15)
        self.cell(0, 10, "ORÇAMENTO DE SERVIÇOS", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def criar_layout(self, orcamento):
        self.add_page()
        self.set_text_color(0, 0, 0)
        self.ln(20)
        
        # Blocos com visual limpo
        sections = [
            ("DADOS DO CLIENTE", f"Cliente: {orcamento.cliente}\nEmissão: {orcamento.data}\nValidade: {orcamento.validade}"),
            ("DESCRIÇÃO", orcamento.servico),
            ("PAGAMENTO E GARANTIA", f"Forma: {orcamento.pagamento}\nGarantia: 90 dias.")
        ]

        for title, content in sections:
            self.set_font("helvetica", "B", 11)
            self.set_fill_color(230, 230, 230)
            self.cell(0, 10, f" {title}", fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.ln(2)
            self.set_font("helvetica", "", 11)
            self.multi_cell(0, 7, content, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.ln(8)

        self.set_font("helvetica", "B", 16)
        self.set_text_color(44, 62, 80)
        self.cell(0, 15, f"VALOR TOTAL: R$ {orcamento.valor}", border="T", align="R")

# --- Interface Gráfica Moderna ---
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Gerador Pro - São Leopoldo")
        self.geometry("500x600")

        self.label_titulo = ctk.CTkLabel(self, text="GERADOR DE ORÇAMENTOS", font=("Roboto", 20, "bold"))
        self.label_titulo.pack(pady=20)

        self.entry_cliente = ctk.CTkEntry(self, placeholder_text="Nome do Cliente", width=400, height=40)
        self.entry_cliente.pack(pady=10)

        self.text_servico = ctk.CTkTextbox(self, width=400, height=150, border_width=2)
        self.text_servico.insert("0.0", "Descrição detalhada do serviço...")
        self.text_servico.pack(pady=10)

        self.entry_pagamento = ctk.CTkEntry(self, placeholder_text="Forma de Pagamento (ex: Pix)", width=400, height=40)
        self.entry_pagamento.pack(pady=10)

        self.entry_valor = ctk.CTkEntry(self, placeholder_text="Valor (Ex: 250.00)", width=400, height=40)
        self.entry_valor.pack(pady=10)

        self.btn_gerar = ctk.CTkButton(self, text="GERAR PDF", command=self.gerar_pdf, 
                                       font=("Roboto", 14, "bold"), height=50, fg_color="#2c3e50", hover_color="#34495e")
        self.btn_gerar.pack(pady=30)

    def gerar_pdf(self):
        c = self.entry_cliente.get()
        s = self.text_servico.get("1.0", tk.END).strip()
        p = self.entry_pagamento.get()
        v = self.entry_valor.get()

        if not c or "Descrição" in s or not v:
            messagebox.showwarning("Aviso", "Por favor, preencha os campos corretamente.")
            return

        try:
            dados = Orcamento(c, s, v, p)
            pdf = PDFGerador()
            pdf.criar_layout(dados)
            pdf.output(f"Orçamento_{c}.pdf")
            messagebox.showinfo("Sucesso", "PDF Gerado com Sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

if __name__ == "__main__":
    app = App()
    app.mainloop()