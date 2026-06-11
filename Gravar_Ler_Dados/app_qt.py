import sys
import os
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QComboBox, QMessageBox
)

Pasta = r"C:\Banco de Dados"
Arquivo = os.path.join(Pasta, "Clientes.txt")
print(Arquivo)


if not os.path.exists(Pasta):
    os.makedirs(Pasta)

def ler_dados():
    dados = []
    if os.path.exists(Arquivo):
        with open(Arquivo, "r", encoding="utf-8") as f:
            for linha in f:
                partes = linha.strip().split(";")
                if len(partes) == 2:
                    dados.append({"nome": partes[0], "whatsapp": partes[1]})
    return dados

def salvar_dados(lista):
    with open(Arquivo, "w", encoding="utf-8") as f:
        for item in lista:
            f.write(f"{item['nome']};{item['whatsapp']}\n")


class Sistema(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ler e Gravar arquivos no desktop")
        self.setFixedSize(400, 200)

        self.dados = []
        self.init_ui()
        self.carregar_combo()
        self.novo()

    def init_ui(self):
        layout = QVBoxLayout()

        # --- NOME ---
        linha_nome = QHBoxLayout()
        lbl_nome = QLabel("Nome:")
        self.combo_nome = QComboBox()
        self.combo_nome.setEditable(True)
        self.combo_nome.currentTextChanged.connect(self.preencher_dados)

        linha_nome.addWidget(lbl_nome)
        linha_nome.addWidget(self.combo_nome)

        # --- WHATSAPP ---
        linha_wpp = QHBoxLayout()
        lbl_wpp = QLabel("Whatsapp:")
        self.txt_wpp = QLineEdit()

        linha_wpp.addWidget(lbl_wpp)
        linha_wpp.addWidget(self.txt_wpp)

        # --- BOTÕES ---
        linha_botoes = QHBoxLayout()

        btn_novo = QPushButton("Novo")
        btn_salvar = QPushButton("Salvar")
        btn_excluir = QPushButton("Excluir")
        btn_sair = QPushButton("Sair")

        btn_novo.clicked.connect(self.novo)
        btn_salvar.clicked.connect(self.salvar)
        btn_excluir.clicked.connect(self.excluir)
        btn_sair.clicked.connect(self.close)

        linha_botoes.addWidget(btn_novo)
        linha_botoes.addWidget(btn_salvar)
        linha_botoes.addWidget(btn_excluir)
        linha_botoes.addWidget(btn_sair)

        layout.addLayout(linha_nome)
        layout.addLayout(linha_wpp)
        layout.addLayout(linha_botoes)

        self.setLayout(layout)

    # -------- FUNÇÕES --------

    def carregar_combo(self):
        self.dados = ler_dados()
        self.combo_nome.clear()

        for d in self.dados:
            self.combo_nome.addItem(d["nome"])

    def preencher_dados(self, nome):
        for d in self.dados:
            if d["nome"] == nome:
                self.txt_wpp.setText(d["whatsapp"])
                return

    def novo(self):
        self.txt_wpp.clear()
        self.combo_nome.setCurrentIndex(-1)  # limpa seleção
        self.combo_nome.setEditText("")      # limpa texto digitado
        self.txt_wpp.clear()

    def salvar(self):
        nome = self.combo_nome.currentText().strip()
        whatsapp = self.txt_wpp.text().strip()

        if not nome:
            QMessageBox.warning(self, "Erro", "Digite um nome!")
            return

        atualizado = False

        for d in self.dados:
            if d["nome"] == nome:
                d["whatsapp"] = whatsapp
                atualizado = True

        if not atualizado:
            self.dados.append({"nome": nome, "whatsapp": whatsapp})

        salvar_dados(self.dados)
        self.carregar_combo()
        self.novo()

        QMessageBox.information(self, "Sucesso", "Salvo com sucesso!")

    def excluir(self):
        nome = self.combo_nome.currentText().strip()

        self.dados = [d for d in self.dados if d["nome"] != nome]

        salvar_dados(self.dados)
        self.carregar_combo()

        self.novo()

        QMessageBox.information(self, "Sucesso", "Excluído com sucesso!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = Sistema()
    janela.show()
    sys.exit(app.exec())
