"""
build.py — Gera o executável GeradorSenhas.exe (Windows, onefile, sem console).

USO
---
    pip install pyinstaller
    python build.py

O executável final fica em: dist/GeradorSenhas.exe

O QUE ESTE SCRIPT FAZ
----------------------
- Empacota app.py como um único .exe (--onefile).
- Usa key.ico como ícone do executável.
- Roda sem janela de console (--windowed / console=False).
- Inclui a pasta "interface" (com seus ícones) dentro do executável.
- NÃO inclui a pasta "database" — ela é criada automaticamente pelo
  próprio app na primeira execução, então não precisa ir empacotada.

⚠️ IMPORTANTE — LEIA ANTES DE RODAR
------------------------------------
Como o modo é "onefile", em tempo de execução o Windows extrai os arquivos
empacotados (como a pasta "interface") para uma pasta temporária
(acessível via sys._MEIPASS), e NÃO para a pasta onde o .exe está.

Isso significa que se o seu código hoje acessa ícones assim:

    icone = "interface/icons/algum_icone.png"

Isso vai funcionar rodando com "python app.py", mas PODE QUEBRAR no
executável final, porque esse caminho relativo não existe mais do jeito
que existia antes.

Para funcionar nos dois casos (rodando como script E como .exe), use uma
função auxiliar tipo essa no seu app.py (ou num arquivo utils.py):

    import sys
    import os

    def resource_path(caminho_relativo):
        \"\"\"Retorna o caminho absoluto, funcionando tanto em dev quanto
        no executável empacotado pelo PyInstaller.\"\"\"
        base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
        return os.path.join(base_path, caminho_relativo)

E então trocar os acessos por:

    icone = resource_path("interface/icons/algum_icone.png")

Se seu código já usa caminhos relativos simples para os ícones da pasta
"interface" e você rodar o .exe e os ícones não aparecerem, é
exatamente esse o motivo — volte aqui e ajuste com resource_path().
"""

import os
import shutil
import PyInstaller.__main__


NOME_APP = "GeradorSenhas"
SCRIPT_PRINCIPAL = "app.py"
ICONE = "key.ico"
PASTA_INTERFACE = "interface"


def limpar_builds_antigos():
    """Remove artefatos de build sem apagar dados criados pelo aplicativo."""
    for pasta in ("build", f"{NOME_APP}.spec"):
        if os.path.isdir(pasta):
            shutil.rmtree(pasta)
            print(f"[limpeza] Pasta removida: {pasta}")
        elif os.path.isfile(pasta):
            os.remove(pasta)
            print(f"[limpeza] Arquivo removido: {pasta}")

    executavel_antigo = os.path.join("dist", f"{NOME_APP}.exe")
    if os.path.isfile(executavel_antigo):
        os.remove(executavel_antigo)
        print(f"[limpeza] Arquivo removido: {executavel_antigo}")


def build():
    if not os.path.isfile(SCRIPT_PRINCIPAL):
        raise FileNotFoundError(
            f"Não encontrei '{SCRIPT_PRINCIPAL}' na raiz do projeto. "
            "Rode este script a partir da pasta raiz do projeto."
        )
    if not os.path.isfile(ICONE):
        raise FileNotFoundError(
            f"Não encontrei '{ICONE}' na raiz do projeto."
        )
    if not os.path.isdir(PASTA_INTERFACE):
        raise FileNotFoundError(
            f"Não encontrei a pasta '{PASTA_INTERFACE}' na raiz do projeto."
        )

    # No Windows, --add-data usa ';' como separador origem;destino.
    # No Linux/Mac seria ':'. Como o alvo é .exe, assumimos Windows aqui.
    separador = ";" if os.name == "nt" else ":"
    add_data_interface = f"{PASTA_INTERFACE}{separador}{PASTA_INTERFACE}"

    args = [
        SCRIPT_PRINCIPAL,
        "--name", NOME_APP,
        "--onefile",
        "--windowed",  # equivalente a console=False
        "--icon", ICONE,
        "--add-data", add_data_interface,
        # cryptography às vezes precisa desse hook explícito em alguns
        # ambientes — não faz mal incluir mesmo se não for necessário.
        "--hidden-import", "cryptography",
        "--noconfirm",
    ]

    print("Rodando PyInstaller com os argumentos:")
    print(" ", " ".join(args))
    PyInstaller.__main__.run(args)

    print("\nBuild concluído.")
    print(f"Executável gerado em: dist/{NOME_APP}.exe")


if __name__ == "__main__":
    limpar_builds_antigos()
    build()
