import ctypes
import logging
import os
import sqlite3
import tempfile
from contextlib import contextmanager
from ctypes import wintypes
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken


_DPAPI_HEADER = b"DPAPI1\x00"
_CRYPTPROTECT_UI_FORBIDDEN = 0x01


class _DataBlob(ctypes.Structure):
    _fields_ = [
        ("cbData", wintypes.DWORD),
        ("pbData", ctypes.POINTER(ctypes.c_ubyte)),
    ]


def _as_data_blob(data: bytes):
    buffer = ctypes.create_string_buffer(data)
    blob = _DataBlob(
        len(data),
        ctypes.cast(buffer, ctypes.POINTER(ctypes.c_ubyte)),
    )
    return blob, buffer


def _dpapi_protect(data: bytes) -> bytes:
    """Protege bytes usando DPAPI na conta atual do Windows."""
    if os.name != "nt":
        raise RuntimeError("A proteção DPAPI está disponível somente no Windows.")

    crypt32 = ctypes.WinDLL("Crypt32.dll", use_last_error=True)
    kernel32 = ctypes.WinDLL("Kernel32.dll", use_last_error=True)
    protect = crypt32.CryptProtectData
    protect.argtypes = [
        ctypes.POINTER(_DataBlob),
        wintypes.LPCWSTR,
        ctypes.POINTER(_DataBlob),
        ctypes.c_void_p,
        ctypes.c_void_p,
        wintypes.DWORD,
        ctypes.POINTER(_DataBlob),
    ]
    protect.restype = wintypes.BOOL
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    kernel32.LocalFree.restype = ctypes.c_void_p

    data_in, data_buffer = _as_data_blob(data)
    data_out = _DataBlob()
    if not protect(
        ctypes.byref(data_in),
        None,
        None,
        None,
        None,
        _CRYPTPROTECT_UI_FORBIDDEN,
        ctypes.byref(data_out),
    ):
        raise ctypes.WinError(ctypes.get_last_error())

    try:
        return ctypes.string_at(data_out.pbData, data_out.cbData)
    finally:
        kernel32.LocalFree(ctypes.cast(data_out.pbData, ctypes.c_void_p))


def _dpapi_unprotect(data: bytes) -> bytes:
    """Desprotege bytes usando DPAPI na conta atual do Windows."""
    if os.name != "nt":
        raise RuntimeError("A proteção DPAPI está disponível somente no Windows.")

    crypt32 = ctypes.WinDLL("Crypt32.dll", use_last_error=True)
    kernel32 = ctypes.WinDLL("Kernel32.dll", use_last_error=True)
    unprotect = crypt32.CryptUnprotectData
    unprotect.argtypes = [
        ctypes.POINTER(_DataBlob),
        ctypes.POINTER(wintypes.LPWSTR),
        ctypes.POINTER(_DataBlob),
        ctypes.c_void_p,
        ctypes.c_void_p,
        wintypes.DWORD,
        ctypes.POINTER(_DataBlob),
    ]
    unprotect.restype = wintypes.BOOL
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    kernel32.LocalFree.restype = ctypes.c_void_p

    data_in, data_buffer = _as_data_blob(data)
    data_out = _DataBlob()
    if not unprotect(
        ctypes.byref(data_in),
        None,
        None,
        None,
        None,
        _CRYPTPROTECT_UI_FORBIDDEN,
        ctypes.byref(data_out),
    ):
        raise ctypes.WinError(ctypes.get_last_error())

    try:
        return ctypes.string_at(data_out.pbData, data_out.cbData)
    finally:
        kernel32.LocalFree(ctypes.cast(data_out.pbData, ctypes.c_void_p))

# Configuração de log — substitui os prints espalhados pelo código.
# Em produção (PyInstaller com console=False) os logs vão apenas para arquivo,
# evitando poluir o console e facilitando diagnóstico de erros.
#
# O FileHandler é configurado com encoding="utf-8" explicitamente para evitar
# caracteres corrompidos (á, é, ç etc.) no Windows, que usa cp1252 por padrão.
logger = logging.getLogger(__name__)
_handler = logging.FileHandler("gerador_senhas.log", encoding="utf-8")
_handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))

# Remove handlers anteriores (evita duplicação se o módulo for importado múltiplas vezes).
logger.handlers.clear()
logger.addHandler(_handler)
logger.setLevel(logging.INFO)


class Database:
    """Gerencia o banco de dados SQLite com criptografia de senhas via Fernet.

    Todas as senhas são criptografadas antes de serem inseridas no banco
    e descriptografadas no momento da leitura. A chave é gerada
    automaticamente na primeira execução e persistida em ``gerador_senhas.key``.
    """

    def __init__(
        self,
        nome_banco: str = "database/gerador_senhas.db",
        nome_chave: str = "database/gerador_senhas.key",
    ):
        self.nome_banco = nome_banco
        self.nome_chave = nome_chave
        self.conexao = None
        self.criptografia = Fernet(self._carregar_ou_criar_chave())

    # ------------------------------------------------------------------
    # Criptografia
    # ------------------------------------------------------------------

    def _carregar_ou_criar_chave(self) -> bytes:
        """Carrega a chave de criptografia do disco ou cria uma nova.

        A chave Fernet é salva protegida pelo DPAPI do Windows. Chaves Fernet
        antigas em texto puro são migradas automaticamente sem trocar a chave
        usada pelos registros existentes.
        """
        caminho = Path(self.nome_chave)
        try:
            dados = caminho.read_bytes()
        except FileNotFoundError:
            if os.name != "nt":
                raise RuntimeError(
                    "A proteção DPAPI exige Windows para criar a chave do banco."
                )

            key = Fernet.generate_key()
            try:
                self._salvar_chave_protegida(key)
            except FileExistsError:
                dados = caminho.read_bytes()
                return self._interpretar_chave(dados)
            logger.info("Nova chave Fernet gerada e protegida com DPAPI.")
            return key

        return self._interpretar_chave(dados)

    def _interpretar_chave(self, dados: bytes) -> bytes:
        """Lê uma chave DPAPI ou migra uma chave Fernet legada."""
        if dados.startswith(_DPAPI_HEADER):
            key = _dpapi_unprotect(dados[len(_DPAPI_HEADER) :])
            Fernet(key)
            logger.info("Chave Fernet protegida com DPAPI carregada.")
            return key

        try:
            Fernet(dados)
        except (TypeError, ValueError) as exc:
            raise ValueError("Arquivo de chave Fernet inválido ou corrompido.") from exc

        if os.name != "nt":
            logger.warning(
                "Chave Fernet legada mantida sem migração: DPAPI exige Windows."
            )
            return dados

        self._salvar_chave_protegida(dados, substituir=True)
        logger.info("Chave Fernet legada migrada e protegida com DPAPI.")
        return dados

    def _salvar_chave_protegida(self, key: bytes, substituir: bool = False) -> None:
        """Salva a chave Fernet como blob DPAPI, sem deixar gravação parcial."""
        caminho = Path(self.nome_chave)
        caminho.parent.mkdir(parents=True, exist_ok=True)
        conteudo = _DPAPI_HEADER + _dpapi_protect(key)

        if not substituir:
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
            flags |= getattr(os, "O_BINARY", 0)
            descritor = os.open(str(caminho), flags, 0o600)
            with os.fdopen(descritor, "wb") as arquivo:
                arquivo.write(conteudo)
                arquivo.flush()
                os.fsync(arquivo.fileno())
            return

        descritor, temporario = tempfile.mkstemp(
            prefix=f".{caminho.name}.",
            suffix=".tmp",
            dir=caminho.parent,
        )
        try:
            with os.fdopen(descritor, "wb") as arquivo:
                arquivo.write(conteudo)
                arquivo.flush()
                os.fsync(arquivo.fileno())
            os.replace(temporario, caminho)
        finally:
            if os.path.exists(temporario):
                os.unlink(temporario)

    def _criptografar(self, texto: str) -> str:
        """Retorna *texto* criptografado como string codificada em base64."""
        return self.criptografia.encrypt(texto.encode()).decode()

    def _descriptografar(self, texto_cifrado: str) -> str:
        """Retorna *texto_cifrado* de volta como string em texto puro.

        Se a descriptografia falhar com ``InvalidToken``, tenta interpretar
        o valor como texto puro (migração de bases antigas). Caso não seja
        texto puro, retorna a string original para o usuário perceber o erro.
        """
        # Tenta descriptografar como Fernet (formato novo).
        try:
            return self.criptografia.decrypt(texto_cifrado.encode()).decode()
        except InvalidToken:
            pass

        # Fallback: se não começa com ``gAAAAA``, é texto puro → migração.
        if not texto_cifrado.startswith("gAAAAA"):
            logger.warning(
                "Dado em texto puro detectado — re-criptografando no próximo update."
            )
            return texto_cifrado

        # Começa com ``gAAAAA`` mas falhou → chave trocada, dado corrompido.
        logger.error(
            "Dado criptografado com outra chave. Impossível recuperar a senha."
        )
        return "ERRO_CRIPTOGRAFIA"

    # ------------------------------------------------------------------
    # Conexão / Context Manager
    # ------------------------------------------------------------------

    def conectar(self):
        """Abre uma conexão com o banco de dados."""
        try:
            self.conexao = sqlite3.connect(self.nome_banco)
            logger.info("Conexão com o banco de dados estabelecida.")
        except sqlite3.Error as e:
            logger.error("Erro ao conectar ao banco de dados: %s", e)

    def fechar_conexao(self):
        """Fecha a conexão, se houver."""
        if self.conexao:
            self.conexao.close()
            self.conexao = None
            logger.info("Conexão com o banco de dados fechada.")

    @contextmanager
    def conexao_context(self):
        """Context manager que abre, faz commit em sucesso e fecha a conexão.

        Uso
        -----
        >>> with db.conexao_context():
        ...     db.inserir_dados(site, login, senha)
        """
        self.conectar()
        try:
            yield self.conexao
            self.conexao.commit()
        except Exception as e:
            self.conexao.rollback()
            logger.error("Transação revertida: %s", e)
            raise
        finally:
            self.fechar_conexao()

    # ------------------------------------------------------------------
    # Schema
    # ------------------------------------------------------------------

    def criar_tabela(self):
        """Cria a tabela ``gerador_senhas`` caso ainda não exista."""
        if self.conexao:
            try:
                cursor = self.conexao.cursor()
                cursor.execute(
                    """
                    CREATE TABLE IF NOT EXISTS gerador_senhas (
                        id     INTEGER PRIMARY KEY AUTOINCREMENT,
                        site   TEXT NOT NULL,
                        login  TEXT NOT NULL,
                        senha  TEXT NOT NULL
                    )
                    """
                )
                self.conexao.commit()
                logger.info("Tabela 'gerador_senhas' verificada/criada.")
            except sqlite3.Error as e:
                logger.error("Erro ao criar tabela: %s", e)
        else:
            logger.warning(
                "Conexão inativa — chame 'conectar()' antes de 'criar_tabela()'."
            )

    # ------------------------------------------------------------------
    # CRUD
    # ------------------------------------------------------------------

    def inserir_dados(self, site: str, login: str, senha: str) -> bool:
        """Insere um registro com a **senha criptografada** no banco.

        Retorna ``True`` em caso de sucesso, ``False`` caso contrário.
        """
        if self.conexao:
            try:
                cursor = self.conexao.cursor()
                senha_cifrada = self._criptografar(senha)
                cursor.execute(
                    """
                    INSERT INTO gerador_senhas (site, login, senha)
                    VALUES (?, ?, ?)
                    """,
                    (site, login, senha_cifrada),
                )
                self.conexao.commit()
                logger.info("Dados inseridos com sucesso para o site '%s'.", site)
                return True
            except sqlite3.Error as e:
                logger.error("Erro ao inserir dados: %s", e)
                return False
        else:
            logger.warning(
                "Conexão inativa — chame 'conectar()' antes de 'inserir_dados()'."
            )
            return False

    def select_dados(self) -> list:
        """Retorna todos os registros com as senhas **descriptografadas**."""
        if self.conexao:
            try:
                cursor = self.conexao.cursor()
                cursor.execute(
                    "SELECT id, site, login, senha FROM gerador_senhas ORDER BY site ASC"
                )
                resultados = cursor.fetchall()
                # Descriptografa a senha (coluna 3) de cada registro.
                return [
                    (r[0], r[1], r[2], self._descriptografar(r[3]))
                    for r in resultados
                ]
            except sqlite3.Error as e:
                logger.error("Erro ao selecionar dados: %s", e)
                return []
        else:
            logger.warning(
                "Conexão inativa — chame 'conectar()' antes de 'select_dados()'."
            )
            return []

    def update_dados(self, id_: str, novo_site: str, novo_login: str, nova_senha: str):
        """Atualiza um registro inteiro (senha é **criptografada** antes de salvar)."""
        if self.conexao:
            try:
                cursor = self.conexao.cursor()
                senha_cifrada = self._criptografar(nova_senha)
                cursor.execute(
                    """
                    UPDATE gerador_senhas
                    SET site = ?, login = ?, senha = ?
                    WHERE id = ?
                    """,
                    (novo_site, novo_login, senha_cifrada, int(id_)),
                )
                self.conexao.commit()
                if cursor.rowcount > 0:
                    logger.info("Registro ID %s atualizado.", id_)
                else:
                    logger.warning("Nenhum registro encontrado para o ID '%s'.", id_)
            except sqlite3.Error as e:
                logger.error("Erro ao atualizar registro ID %s: %s", id_, e)
        else:
            logger.warning(
                "Conexão inativa — chame 'conectar()' antes de 'update_dados()'."
            )

    def delete_dados(self, id_: str):
        """Remove o registro pelo ID. *id_* é convertido para ``int``."""
        if self.conexao:
            try:
                cursor = self.conexao.cursor()
                cursor.execute("DELETE FROM gerador_senhas WHERE id = ?", (int(id_),))
                self.conexao.commit()
                logger.info("Registro ID %s deletado.", id_)
            except sqlite3.Error as e:
                logger.error("Erro ao deletar registro ID %s: %s", id_, e)
        else:
            logger.warning(
                "Conexão inativa — chame 'conectar()' antes de 'delete_dados()'."
            )

    def pesquisar_site(self, termo: str) -> list:
        """Retorna registros cujo ``site`` contenha *termo* (case-insensitive)."""
        if self.conexao:
            try:
                cursor = self.conexao.cursor()
                cursor.execute(
                    """
                    SELECT id, site, login, senha FROM gerador_senhas
                    WHERE site LIKE ? ORDER BY site ASC
                    """,
                    (f"%{termo}%",),
                )
                resultados = cursor.fetchall()
                return [
                    (r[0], r[1], r[2], self._descriptografar(r[3]))
                    for r in resultados
                ]
            except sqlite3.Error as e:
                logger.error("Erro ao pesquisar por '%s': %s", termo, e)
                return []
        else:
            logger.warning(
                "Conexão inativa — chame 'conectar()' antes de 'pesquisar_site()'."
            )
            return []


if __name__ == "__main__":
    db = Database()
    db.conectar()
    db.criar_tabela()
    db.fechar_conexao()
