import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock


SCRIPT = Path(__file__).resolve().parent.parent / "book-writer" / "scripts" / "baixar_transcricao.py"
spec = importlib.util.spec_from_file_location("baixar_transcricao", SCRIPT)
transcricao = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transcricao)


class ErroDaApi(Exception):
    pass


class SemTranscricao(ErroDaApi):
    pass


class LegendasDesativadas(ErroDaApi):
    pass


class VideoIndisponivel(ErroDaApi):
    pass


class RequisicaoBloqueada(ErroDaApi):
    pass


class ErroDeRede(Exception):
    pass


def modulos_falsos(api):
    return {
        "youtube_transcript_api": types.SimpleNamespace(
            YouTubeTranscriptApi=lambda: api, YouTubeTranscriptApiException=ErroDaApi,
            NoTranscriptFound=SemTranscricao, TranscriptsDisabled=LegendasDesativadas,
            VideoUnavailable=VideoIndisponivel, RequestBlocked=RequisicaoBloqueada,
        ),
        "requests.exceptions": types.SimpleNamespace(RequestException=ErroDeRede),
    }


class TranscricaoTests(unittest.TestCase):
    def test_argumentos_invalidos_em_portugues(self):
        for args in ([], ["https://exemplo.invalid/video"]):
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], text=True,
                                        encoding="utf-8", capture_output=True, check=False)
                self.assertEqual(result.returncode, 2)
                self.assertIn("uso:", result.stderr.lower())
                self.assertIn("erro:", result.stderr.lower())
                self.assertNotIn("usage:", result.stderr.lower())
                self.assertNotIn("error:", result.stderr.lower())
                self.assertNotIn("Traceback", result.stderr)

    def test_ajuda_em_portugues(self):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), "--help"], text=True,
                                encoding="utf-8", capture_output=True, check=False)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Uso:", result.stdout)
        self.assertIn("mostrar esta ajuda", result.stdout)
        self.assertNotIn("usage:", result.stdout)

    def test_salva_em_pesquisa_sem_sobrescrever(self):
        api = mock.Mock()
        api.fetch.return_value = [types.SimpleNamespace(text="Primeiro trecho"), types.SimpleNamespace(text="Segundo trecho")]
        with tempfile.TemporaryDirectory() as projeto:
            anterior = os.getcwd()
            try:
                os.chdir(projeto)
                with mock.patch.dict(sys.modules, modulos_falsos(api)), \
                     mock.patch.object(transcricao, "obter_metadados", return_value=("Canal Águas", "História: 1")), \
                     mock.patch.object(sys, "argv", ["baixar_transcricao.py", "https://youtu.be/abcdefghijk"]), \
                     contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as erros:
                    transcricao.main()
                    destino = Path(projeto) / "Pesquisa" / "Transcricoes" / "Canal Águas - História- 1.txt"
                    self.assertEqual(destino.read_text(encoding="utf-8"), "Primeiro trecho\nSegundo trecho\n")
                    api.fetch.assert_called_with("abcdefghijk", languages=["pt", "pt-BR"])
                    self.assertFalse((Path(projeto) / "Research").exists())
                    destino.write_text("Conteúdo anterior", encoding="utf-8")
                    with self.assertRaises(SystemExit) as saida:
                        transcricao.main()
                    self.assertEqual(saida.exception.code, 1)
                    self.assertIn("já existe", erros.getvalue())
                    self.assertEqual(destino.read_text(encoding="utf-8"), "Conteúdo anterior")
            finally:
                os.chdir(anterior)

    def test_erros_da_api_sao_explicados_em_portugues(self):
        casos = (
            (SemTranscricao(), "legendas em português"),
            (LegendasDesativadas(), "legendas"),
            (VideoIndisponivel(), "vídeo"),
            (RequisicaoBloqueada(), "bloque"),
            (ErroDeRede("rede indisponível"), "conexão"),
            (ErroDaApi("erro técnico"), "ErroDaApi"),
        )
        for erro, mensagem in casos:
            with self.subTest(erro=type(erro).__name__):
                api = mock.Mock()
                api.fetch.side_effect = erro
                with mock.patch.dict(sys.modules, modulos_falsos(api)), \
                     mock.patch.object(transcricao, "obter_metadados", return_value=("Canal", "Título")), \
                     mock.patch.object(sys, "argv", ["baixar_transcricao.py", "https://youtu.be/abcdefghijk"]), \
                     contextlib.redirect_stderr(io.StringIO()) as erros:
                    with self.assertRaises(SystemExit) as saida:
                        transcricao.main()
                self.assertEqual(saida.exception.code, 1)
                self.assertIn(mensagem, erros.getvalue().lower() if mensagem.islower() else erros.getvalue())

    def test_erro_ao_obter_metadados_e_explicado(self):
        api = mock.Mock()
        with mock.patch.dict(sys.modules, modulos_falsos(api)), \
             mock.patch.object(transcricao, "obter_metadados", side_effect=transcricao.URLError("rede indisponível")), \
             mock.patch.object(sys, "argv", ["baixar_transcricao.py", "https://youtu.be/abcdefghijk"]), \
             contextlib.redirect_stderr(io.StringIO()) as erros:
            with self.assertRaises(SystemExit) as saida:
                transcricao.main()
        self.assertEqual(saida.exception.code, 1)
        self.assertIn("metadados", erros.getvalue().lower())

    def test_permissao_negada_e_explicada(self):
        api = mock.Mock()
        api.fetch.return_value = [types.SimpleNamespace(text="Trecho")]
        with mock.patch.dict(sys.modules, modulos_falsos(api)), \
             mock.patch.object(transcricao, "obter_metadados", return_value=("Canal", "Título")), \
             mock.patch.object(Path, "mkdir", side_effect=PermissionError("acesso negado")), \
             mock.patch.object(sys, "argv", ["baixar_transcricao.py", "https://youtu.be/abcdefghijk"]), \
             contextlib.redirect_stderr(io.StringIO()) as erros:
            with self.assertRaises(SystemExit) as saida:
                transcricao.main()
        self.assertEqual(saida.exception.code, 1)
        self.assertIn("permissão", erros.getvalue())


if __name__ == "__main__":
    unittest.main()
