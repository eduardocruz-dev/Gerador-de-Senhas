import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import build


class BuildCleanupTests(unittest.TestCase):
    def test_cleanup_preserves_runtime_data_in_dist(self):
        with TemporaryDirectory() as temporary:
            previous_directory = os.getcwd()
            os.chdir(temporary)
            try:
                runtime_database = Path("dist/database/gerador_senhas.db")
                runtime_key = Path("dist/database/gerador_senhas.key")
                runtime_database.parent.mkdir(parents=True)
                runtime_database.write_bytes(b"database")
                runtime_key.write_bytes(b"protected-key")
                Path("dist/GeradorSenhas.exe").write_bytes(b"old-exe")
                Path("build/old-build-file").parent.mkdir()
                Path("build/old-build-file").write_bytes(b"old-build")
                Path("GeradorSenhas.spec").write_text("old-spec", encoding="utf-8")

                build.limpar_builds_antigos()

                self.assertTrue(runtime_database.exists())
                self.assertTrue(runtime_key.exists())
                self.assertFalse(Path("dist/GeradorSenhas.exe").exists())
                self.assertFalse(Path("build").exists())
                self.assertFalse(Path("GeradorSenhas.spec").exists())
            finally:
                os.chdir(previous_directory)


if __name__ == "__main__":
    unittest.main()
