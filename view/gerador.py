"""Módulo da interface principal — Gerador de Senhas.

Este módulo contém a classe ``Gerador_Senhas`` que estende ``QMainWindow``
e coordena toda a interação com o usuário: geração, exibição, salvamento,
pesquisa, atualização e exclusão de senhas.
"""

from PySide6.QtWidgets import QMainWindow, QLineEdit, QCheckBox, QMessageBox, QTableWidgetItem, QApplication
from PySide6.QtGui import QIcon, QIntValidator
from PySide6.QtCore import Qt
from interface.main import Ui_MainWindow
from database.database import Database
from components.components import MessageBox, ConfirmBox
from secrets import choice as secure_choice
import string
import os, sys


# Caracteres especiais permitidos — subconjunto seguro compatível
# com a maioria dos sites e serviços.
CARACTERES_ESPECIAIS = "!@#$%?&"

def resource_path(caminho_relativo: str) -> str:
    """Retorna o caminho absoluto de um recurso, funcionando tanto em
    dev quanto no executável gerado pelo PyInstaller."""
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, caminho_relativo)


class Gerador_Senhas(QMainWindow):
    """Janela principal do aplicativo Gerador de Senhas.

    Gerencia duas *tabs*:
        1. **Gerador de Senhas** — gera e salva credenciais.
        2. **Senhas Cadastradas** — lista, pesquisa, edita e remove registros.
    """

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Corrige os ícones das abas, que o arquivo gerado (interface/main.py)
        # referencia com caminho relativo — quebra no .exe onefile.
        self.ui.tabWidget.setTabIcon(0, QIcon(resource_path("interface/icons/password.svg")))
        self.ui.tabWidget.setTabIcon(1, QIcon(resource_path("interface/icons/database.svg")))

        # --- Aparência ---
        self.setWindowIcon(QIcon(resource_path("interface/icons/key.svg")))
        self.setWindowTitle("Gerador de Senhas")
        self.ui.tabWidget.setCurrentIndex(0)

        # --- Validação: aceita apenas inteiros entre 4 e 128 ---
        self.ui.txt_n_caracteres.setValidator(QIntValidator(4, 128))

        # --- Carrega a tabela na inicialização ---
        self.listar_senhas()

        # ================================================================
        #  Conexões de sinais — Tab Gerador
        # ================================================================
        self.ui.btn_gerar_senha.clicked.connect(self.gerar_senha)
        self.ui.btn_limpar_campos.clicked.connect(self.clear_inputs)
        self.ui.btn_salvar.clicked.connect(self.salvar_senha)
        self.ui.btn_sair.clicked.connect(self.close)

        # ================================================================
        #  Conexões de sinais — Tab Senhas Cadastradas
        # ================================================================
        self.ui.btn_atualizar.clicked.connect(self.atualizar_senha)
        self.ui.btn_copiar_senha.clicked.connect(self.copiar_senha)
        self.ui.txt_pesquisar.textChanged.connect(self.pesquisar_senha)
        self.ui.btn_deletar.clicked.connect(self.apagar_senha)
        self.ui.btn_sair_2.clicked.connect(self.close)

    # ------------------------------------------------------------------
    #  Preparação do ambiente
    # ------------------------------------------------------------------

    def criar_pasta_db(self) -> None:
        """Cria o diretório ``database/`` caso não exista."""
        pasta = "database"
        if not os.path.exists(pasta):
            os.makedirs(pasta)
            print(f"Pasta '{pasta}' criada com sucesso!")

    # ------------------------------------------------------------------
    #  Geração de senhas (criptograficamente segura)
    # ------------------------------------------------------------------

    def _gerar_senha_interna(
        self,
        qtd_caracteres: QLineEdit,
        incluir_maiusculas: QCheckBox,
        incluir_especiais: QCheckBox,
    ) -> str:
        """Retorna uma senha aleatória segura baseada nas opções informadas.

        Usa ``secrets.choice`` — função projetada para produzir valores
        imprevisíveis, ao contrário de ``random.choice`` (Mersenne Twister),
        que é determinístico e portanto inseguro para senhas.

        Parâmetros
        ----------
        qtd_caracteres : QLineEdit
            Campo com a quantidade desejada de caracteres.
        incluir_maiusculas : QCheckBox
            Se marcado, soma letras maiúsculas ao conjunto.
        incluir_especiais : QCheckBox
            Se marcado, soma ``CARACTERES_ESPECIAIS`` ao conjunto.
        """
        # Quantidade padrão = 12 quando o campo estiver vazio ou inválido.
        try:
            tamanho = int(qtd_caracteres.text())
            if tamanho < 4:
                tamanho = 12
        except ValueError:
            tamanho = 12

        # Conjunto mínimo: minúsculas + dígitos.
        caracteres = string.ascii_lowercase + string.digits

        if incluir_maiusculas.isChecked():
            caracteres += string.ascii_uppercase

        if incluir_especiais.isChecked():
            caracteres += CARACTERES_ESPECIAIS

        # ``secrets.choice`` garante imprevisibilidade criptográfica.
        return "".join(secure_choice(caracteres) for _ in range(tamanho))

    def gerar_senha(self) -> None:
        """Gera uma senha e a exibe no campo ``txt_senha_gerada``."""
        senha = self._gerar_senha_interna(
            self.ui.txt_n_caracteres,
            self.ui.checkBox_sim_lm,
            self.ui.checkBox_sim_ce,
        )
        self.ui.txt_senha_gerada.setText(senha)
        self.ui.txt_senha_gerada.setFocus()

    # ------------------------------------------------------------------
    #  Utilitários de UI
    # ------------------------------------------------------------------

    def clear_inputs(self) -> None:
        """Limpa todos os campos da aba Gerador e devolve o foco ao campo Site."""
        self.ui.txt_login.clear()
        self.ui.txt_n_caracteres.clear()
        self.ui.txt_senha_gerada.clear()
        self.ui.txt_site.clear()
        self.ui.checkBox_sim_ce.setChecked(False)
        self.ui.checkBox_sim_lm.setChecked(False)
        self.ui.txt_site.setFocus()

    def _render_tabela(self, dados: list) -> None:
        """Preenche o ``tableWidget`` com uma lista de tuplas ``(id, site, login, senha)``.

        Centraliza o conteúdo e impede edição da coluna **Site** (índice 1).
        """
        self.ui.tableWidget.setRowCount(len(dados))

        for row, registro in enumerate(dados):
            for col, valor in enumerate(registro):
                item = QTableWidgetItem(str(valor))
                item.setTextAlignment(Qt.AlignCenter)

                # Coluna 1 = "Site" — somente leitura.
                if col == 1:
                    item.setFlags(item.flags() & ~Qt.ItemIsEditable)

                self.ui.tableWidget.setItem(row, col, item)

        self.ui.tableWidget.resizeColumnsToContents()

    # ------------------------------------------------------------------
    #  CRUD — operações com o banco
    # ------------------------------------------------------------------

    def salvar_senha(self) -> None:
        """Valida os campos e insere o registro no banco."""
        site = self.ui.txt_site.text().strip()
        login = self.ui.txt_login.text().strip().lower()
        senha = self.ui.txt_senha_gerada.text()

        if not site or not login or not senha:
            MessageBox(QMessageBox.Information, "Aviso", "Todos os campos são obrigatórios!")
            return

        try:
            db = Database()
            db.conectar()
            db.criar_tabela()

            if not db.inserir_dados(site, login, senha):
                MessageBox(
                    QMessageBox.Critical,
                    "Erro",
                    "Falha ao salvar a senha!\nContate o administrador do sistema.",
                )
                return

            self.clear_inputs()
            MessageBox(QMessageBox.Information, "Aviso", "Login/Senha salvo com sucesso!")
            self.listar_senhas()
        except Exception as e:
            print(f"Erro ao salvar senha: {e}")
        finally:
            db.fechar_conexao()

    def listar_senhas(self) -> None:
        """Busca todos os registros do banco e os exibe na tabela."""
        try:
            db = Database()
            db.conectar()
            senhas = db.select_dados()
            self._render_tabela(senhas)
        except Exception as e:
            print(f"Erro ao listar senhas: {e}")
        finally:
            db.fechar_conexao()

    def atualizar_senha(self) -> None:
        """Atualiza a linha selecionada na tabela com os valores editados."""
        linha = self.ui.tableWidget.currentRow()
        if linha == -1:
            MessageBox(QMessageBox.Information, "Aviso", "Nenhuma linha selecionada!")
            return

        id_selecionado = self.ui.tableWidget.item(linha, 0).text()
        site_editado = self.ui.tableWidget.item(linha, 1).text()
        login_editado = self.ui.tableWidget.item(linha, 2).text()
        senha_editada = self.ui.tableWidget.item(linha, 3).text()

        try:
            db = Database()
            db.conectar()
            db.update_dados(id_selecionado, site_editado, login_editado, senha_editada)
            self.listar_senhas()
            MessageBox(QMessageBox.Information, "Aviso", "Login/Senha atualizado com sucesso!")
        except Exception as e:
            print(f"Erro ao atualizar senha: {e}")
        finally:
            db.fechar_conexao()

    def copiar_senha(self) -> None:
        """Copia a senha da linha selecionada na tabela para a área de transferência (clipboard)."""
        linha = self.ui.tableWidget.currentRow()
        if linha == -1:
            MessageBox(QMessageBox.Information, "Aviso", "Nenhuma linha selecionada!")
            return

        senha = self.ui.tableWidget.item(linha, 3).text()
        QApplication.clipboard().setText(senha)
        MessageBox(QMessageBox.Information, "Aviso", "Senha copiada para a área de transferência!")

    def apagar_senha(self) -> None:
        """Exclui o registro selecionado após confirmação do usuário."""
        linha = self.ui.tableWidget.currentRow()
        if linha == -1:
            MessageBox(QMessageBox.Information, "Aviso", "Nenhuma linha selecionada!")
            return

        id_selecionado = self.ui.tableWidget.item(linha, 0).text()

        if ConfirmBox("Confirmar exclusão", f"ID: {id_selecionado} será apagado!\nTem certeza?"):
            try:
                db = Database()
                db.conectar()
                db.delete_dados(id_selecionado)
                self.listar_senhas()
                MessageBox(QMessageBox.Information, "Aviso", "Login/Senha apagado com sucesso!")
            except Exception as e:
                print(f"Erro ao apagar senha: {e}")
            finally:
                db.fechar_conexao()

    def pesquisar_senha(self) -> None:
        """Filtra a tabela enquanto o usuário digita no campo de pesquisa.

        Se o campo estiver vazio, recarrega todos os registros.
        """
        termo = self.ui.txt_pesquisar.text()

        if not termo:
            self.listar_senhas()
            return

        try:
            db = Database()
            db.conectar()
            resultados = db.pesquisar_site(termo)
            self._render_tabela(resultados)
        except Exception as e:
            print(f"Erro ao pesquisar senha: {e}")
        finally:
            db.fechar_conexao()
