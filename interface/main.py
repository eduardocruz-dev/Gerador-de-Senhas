# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QFrame, QGroupBox,
    QHBoxLayout, QHeaderView, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QSpacerItem,
    QStatusBar, QTabWidget, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(780, 700)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.tabWidget = QTabWidget(self.frame)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.tabWidget.setTabPosition(QTabWidget.TabPosition.North)
        self.tabWidget.setTabShape(QTabWidget.TabShape.Rounded)
        self.tabWidget.setElideMode(Qt.TextElideMode.ElideNone)
        self.tabWidget.setDocumentMode(False)
        self.tabWidget.setTabsClosable(False)
        self.tabWidget.setMovable(False)
        self.tabWidget.setTabBarAutoHide(False)
        self.tab_gerador = QWidget()
        self.tab_gerador.setObjectName(u"tab_gerador")
        self.tab_gerador.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.verticalLayout_7 = QVBoxLayout(self.tab_gerador)
        self.verticalLayout_7.setSpacing(9)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.groupBox = QGroupBox(self.tab_gerador)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout_6 = QVBoxLayout(self.groupBox)
        self.verticalLayout_6.setSpacing(9)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(-1, 9, -1, 20)
        self.txt_site = QLineEdit(self.groupBox)
        self.txt_site.setObjectName(u"txt_site")
        self.txt_site.setMinimumSize(QSize(0, 25))
        self.txt_site.setMaximumSize(QSize(16777215, 25))
        font = QFont()
        font.setPointSize(12)
        self.txt_site.setFont(font)
        self.txt_site.setFrame(False)
        self.txt_site.setClearButtonEnabled(True)

        self.verticalLayout_6.addWidget(self.txt_site)


        self.verticalLayout_7.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.tab_gerador)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_4 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, -1, -1, 20)
        self.txt_login = QLineEdit(self.groupBox_2)
        self.txt_login.setObjectName(u"txt_login")
        self.txt_login.setMinimumSize(QSize(0, 25))
        self.txt_login.setMaximumSize(QSize(16777215, 25))
        self.txt_login.setFont(font)
        self.txt_login.setFrame(False)
        self.txt_login.setClearButtonEnabled(True)

        self.verticalLayout_4.addWidget(self.txt_login)


        self.verticalLayout_7.addWidget(self.groupBox_2)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, -1, -1, 20)
        self.groupBox_4 = QGroupBox(self.tab_gerador)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.verticalLayout_5 = QVBoxLayout(self.groupBox_4)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.txt_n_caracteres = QLineEdit(self.groupBox_4)
        self.txt_n_caracteres.setObjectName(u"txt_n_caracteres")
        self.txt_n_caracteres.setMinimumSize(QSize(0, 25))
        self.txt_n_caracteres.setMaximumSize(QSize(16777215, 25))
        self.txt_n_caracteres.setFont(font)
        self.txt_n_caracteres.setFrame(False)
        self.txt_n_caracteres.setClearButtonEnabled(True)

        self.verticalLayout_5.addWidget(self.txt_n_caracteres)


        self.horizontalLayout.addWidget(self.groupBox_4)

        self.groupBox_5 = QGroupBox(self.tab_gerador)
        self.groupBox_5.setObjectName(u"groupBox_5")
        self.horizontalLayout_3 = QHBoxLayout(self.groupBox_5)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.checkBox_sim_ce = QCheckBox(self.groupBox_5)
        self.checkBox_sim_ce.setObjectName(u"checkBox_sim_ce")

        self.horizontalLayout_3.addWidget(self.checkBox_sim_ce, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout.addWidget(self.groupBox_5)

        self.groupBox_6 = QGroupBox(self.tab_gerador)
        self.groupBox_6.setObjectName(u"groupBox_6")
        self.horizontalLayout_4 = QHBoxLayout(self.groupBox_6)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.checkBox_sim_lm = QCheckBox(self.groupBox_6)
        self.checkBox_sim_lm.setObjectName(u"checkBox_sim_lm")

        self.horizontalLayout_4.addWidget(self.checkBox_sim_lm, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout.addWidget(self.groupBox_6)


        self.verticalLayout_7.addLayout(self.horizontalLayout)

        self.groupBox_3 = QGroupBox(self.tab_gerador)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.verticalLayout_3 = QVBoxLayout(self.groupBox_3)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(-1, -1, -1, 20)
        self.txt_senha_gerada = QLineEdit(self.groupBox_3)
        self.txt_senha_gerada.setObjectName(u"txt_senha_gerada")
        self.txt_senha_gerada.setMinimumSize(QSize(0, 25))
        self.txt_senha_gerada.setMaximumSize(QSize(16777215, 25))
        self.txt_senha_gerada.setFont(font)
        self.txt_senha_gerada.setFrame(False)
        self.txt_senha_gerada.setClearButtonEnabled(True)

        self.verticalLayout_3.addWidget(self.txt_senha_gerada)


        self.verticalLayout_7.addWidget(self.groupBox_3)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(-1, -1, -1, 20)
        self.btn_gerar_senha = QPushButton(self.tab_gerador)
        self.btn_gerar_senha.setObjectName(u"btn_gerar_senha")
        self.btn_gerar_senha.setMinimumSize(QSize(0, 35))
        self.btn_gerar_senha.setMaximumSize(QSize(16777215, 35))
        self.btn_gerar_senha.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.btn_gerar_senha)

        self.btn_salvar = QPushButton(self.tab_gerador)
        self.btn_salvar.setObjectName(u"btn_salvar")
        self.btn_salvar.setMinimumSize(QSize(0, 35))
        self.btn_salvar.setMaximumSize(QSize(16777215, 35))
        self.btn_salvar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.btn_salvar)

        self.btn_limpar_campos = QPushButton(self.tab_gerador)
        self.btn_limpar_campos.setObjectName(u"btn_limpar_campos")
        self.btn_limpar_campos.setMinimumSize(QSize(0, 35))
        self.btn_limpar_campos.setMaximumSize(QSize(16777215, 35))
        self.btn_limpar_campos.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.btn_limpar_campos)

        self.btn_sair = QPushButton(self.tab_gerador)
        self.btn_sair.setObjectName(u"btn_sair")
        self.btn_sair.setMinimumSize(QSize(0, 35))
        self.btn_sair.setMaximumSize(QSize(16777215, 35))
        self.btn_sair.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.btn_sair)


        self.verticalLayout_7.addLayout(self.horizontalLayout_2)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer)

        icon = QIcon()
        icon.addFile(u"./interface/icons/password.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.tabWidget.addTab(self.tab_gerador, icon, "")
        self.tab_senha_cadastradas = QWidget()
        self.tab_senha_cadastradas.setObjectName(u"tab_senha_cadastradas")
        self.verticalLayout_9 = QVBoxLayout(self.tab_senha_cadastradas)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.groupBox_7 = QGroupBox(self.tab_senha_cadastradas)
        self.groupBox_7.setObjectName(u"groupBox_7")
        self.verticalLayout_8 = QVBoxLayout(self.groupBox_7)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.txt_pesquisar = QLineEdit(self.groupBox_7)
        self.txt_pesquisar.setObjectName(u"txt_pesquisar")
        self.txt_pesquisar.setMinimumSize(QSize(0, 25))
        self.txt_pesquisar.setMaximumSize(QSize(16777215, 25))
        self.txt_pesquisar.setFont(font)
        self.txt_pesquisar.setFrame(False)
        self.txt_pesquisar.setClearButtonEnabled(True)

        self.verticalLayout_8.addWidget(self.txt_pesquisar)


        self.verticalLayout_9.addWidget(self.groupBox_7)

        self.tableWidget = QTableWidget(self.tab_senha_cadastradas)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(100)

        self.verticalLayout_9.addWidget(self.tableWidget)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setSpacing(30)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.btn_atualizar = QPushButton(self.tab_senha_cadastradas)
        self.btn_atualizar.setObjectName(u"btn_atualizar")
        self.btn_atualizar.setMinimumSize(QSize(0, 35))
        self.btn_atualizar.setMaximumSize(QSize(16777215, 35))
        self.btn_atualizar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_5.addWidget(self.btn_atualizar)

        self.btn_copiar_senha = QPushButton(self.tab_senha_cadastradas)
        self.btn_copiar_senha.setObjectName(u"btn_copiar_senha")
        self.btn_copiar_senha.setMinimumSize(QSize(0, 35))
        self.btn_copiar_senha.setMaximumSize(QSize(16777215, 35))
        self.btn_copiar_senha.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_5.addWidget(self.btn_copiar_senha)

        self.btn_deletar = QPushButton(self.tab_senha_cadastradas)
        self.btn_deletar.setObjectName(u"btn_deletar")
        self.btn_deletar.setMinimumSize(QSize(0, 35))
        self.btn_deletar.setMaximumSize(QSize(16777215, 35))
        self.btn_deletar.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_5.addWidget(self.btn_deletar)

        self.btn_sair_2 = QPushButton(self.tab_senha_cadastradas)
        self.btn_sair_2.setObjectName(u"btn_sair_2")
        self.btn_sair_2.setMinimumSize(QSize(0, 35))
        self.btn_sair_2.setMaximumSize(QSize(16777215, 35))
        self.btn_sair_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_5.addWidget(self.btn_sair_2)


        self.verticalLayout_9.addLayout(self.horizontalLayout_5)

        icon1 = QIcon()
        icon1.addFile(u"./interface/icons/database.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.tabWidget.addTab(self.tab_senha_cadastradas, icon1, "")

        self.verticalLayout_2.addWidget(self.tabWidget)


        self.verticalLayout.addWidget(self.frame)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 676, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Site", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"Login", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("MainWindow", u"N\u00ba de Caracteres", None))
        self.groupBox_5.setTitle(QCoreApplication.translate("MainWindow", u"Caracteres Especiais", None))
        self.checkBox_sim_ce.setText(QCoreApplication.translate("MainWindow", u"Sim", None))
        self.groupBox_6.setTitle(QCoreApplication.translate("MainWindow", u"Letra Maiuscula", None))
        self.checkBox_sim_lm.setText(QCoreApplication.translate("MainWindow", u"Sim", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"Senha Gerada", None))
        self.btn_gerar_senha.setText(QCoreApplication.translate("MainWindow", u"Gerar Senha", None))
        self.btn_salvar.setText(QCoreApplication.translate("MainWindow", u"Salvar", None))
        self.btn_limpar_campos.setText(QCoreApplication.translate("MainWindow", u"Limpar Campos", None))
        self.btn_sair.setText(QCoreApplication.translate("MainWindow", u"Sair", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_gerador), QCoreApplication.translate("MainWindow", u"Gerador de Senhas", None))
        self.groupBox_7.setTitle(QCoreApplication.translate("MainWindow", u"Pesquisar", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Site", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Login", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Senha", None));
        self.btn_atualizar.setText(QCoreApplication.translate("MainWindow", u"Salvar", None))
        self.btn_copiar_senha.setText(QCoreApplication.translate("MainWindow", u"Copiar Senha", None))
        self.btn_deletar.setText(QCoreApplication.translate("MainWindow", u"Deletar", None))
        self.btn_sair_2.setText(QCoreApplication.translate("MainWindow", u"Sair", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_senha_cadastradas), QCoreApplication.translate("MainWindow", u"Senhas Cadastradas", None))
    # retranslateUi
