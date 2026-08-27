from PySide6.QtWidgets import QMessageBox
from PySide6.QtGui import QIcon


def MessageBox(icon, title: str, text: str, informative: str = ""):
    """Exibe uma caixa de diálogo modal com ícone, título e mensagem.

    Parâmetros
    ----------
    icon : QMessageBox.Icon
        Estilo do ícone (Information, Warning, Critical, etc.).
    title : str
        Título da janela.
    text : str
        Mensagem principal.
    informative : str, opcional
        Texto complementar exibido abaixo da mensagem principal.
    """
    msg = QMessageBox()
    msg.setWindowIcon(QIcon("./interface/icons/warning.svg"))
    msg.setIcon(icon)
    msg.setWindowTitle(title)
    msg.setText(text)
    if informative:
        msg.setInformativeText(informative)
    msg.exec()


def ConfirmBox(title: str, text: str) -> bool:
    """Caixa de confirmação Yes/No — retorna ``True`` se o usuário confirmar."""
    msg = QMessageBox()
    msg.setWindowIcon(QIcon("./interface/icons/warning.svg"))
    msg.setIcon(QMessageBox.Question)
    msg.setWindowTitle(title)
    msg.setText(text)
    msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
    return msg.exec() == QMessageBox.Yes
