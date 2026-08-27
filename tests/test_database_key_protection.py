import unittest
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

from cryptography.fernet import Fernet

from database.database import Database


class DatabaseKeyProtectionTests(unittest.TestCase):
    def test_new_key_is_dpapi_protected_and_password_survives_restart(self):
        with TemporaryDirectory() as temporary:
            database_dir = Path(temporary) / "database"
            database_path = database_dir / "test.db"
            key_path = database_dir / "test.key"

            db = Database(str(database_path), str(key_path))
            try:
                db.conectar()
                db.criar_tabela()
                self.assertTrue(db.inserir_dados("example.com", "user", "Senha-123!"))
            finally:
                db.fechar_conexao()

            self.assertTrue(key_path.read_bytes().startswith(b"DPAPI1\x00"))

            reopened = Database(str(database_path), str(key_path))
            try:
                reopened.conectar()
                self.assertEqual(
                    reopened.select_dados(),
                    [(1, "example.com", "user", "Senha-123!")],
                )
            finally:
                reopened.fechar_conexao()

    def test_legacy_key_is_wrapped_without_losing_existing_passwords(self):
        with TemporaryDirectory() as temporary:
            database_dir = Path(temporary) / "database"
            database_dir.mkdir()
            database_path = database_dir / "test.db"
            key_path = database_dir / "test.key"
            legacy_key = Fernet.generate_key()
            key_path.write_bytes(legacy_key)

            connection = sqlite3.connect(database_path)
            connection.execute(
                "CREATE TABLE gerador_senhas (id INTEGER PRIMARY KEY, site TEXT, login TEXT, senha TEXT)"
            )
            connection.execute(
                "INSERT INTO gerador_senhas VALUES (?, ?, ?, ?)",
                (1, "legacy.example", "user", Fernet(legacy_key).encrypt(b"Senha antiga!").decode()),
            )
            connection.commit()
            connection.close()

            db = Database(str(database_path), str(key_path))
            try:
                db.conectar()
                self.assertEqual(
                    db.select_dados(),
                    [(1, "legacy.example", "user", "Senha antiga!")],
                )
            finally:
                db.fechar_conexao()

            self.assertTrue(key_path.read_bytes().startswith(b"DPAPI1\x00"))


if __name__ == "__main__":
    unittest.main()
