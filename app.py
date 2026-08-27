"""Ponto de entrada do aplicativo Gerador de Senhas."""

import sys
from PySide6.QtWidgets import QApplication
from view.gerador import Gerador_Senhas
from database.database import Database


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Prepara o ambiente: pasta + schema do banco de dados.
    win = Gerador_Senhas()
    win.criar_pasta_db()

    db = Database()
    db.conectar()
    db.criar_tabela()
    db.fechar_conexao()

    win.show()
    sys.exit(app.exec())
