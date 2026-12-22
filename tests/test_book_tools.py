#!/usr/bin/env python3
"""Tests Book Tools against throwaway book projects. Uses only the standard library."""

import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BANK = REPO / "book-writer" / "assets" / "book-memory-bank"

CLEAN = (
    "Tomás carregou a caixa desde o porto antes da chuva. Seu irmão deixara a caminhonete ligada, "
    "gastando o dinheiro que não tinham. Ele alcançou a chave pela janela e desligou o motor. "
    "Ninguém agradeceu. O mercado de peixe já estava fechando, e a mulher da máquina de gelo queria "
    "dinheiro. Tomás pagou com as moedas do bolso e perguntou sobre a entrega de sexta-feira. "
    "Ela riu. Choveu durante uma hora. "
)
SLOP = (
    "Ela ficou à janela — olhando a chuva — quando algo mudou. O silêncio se estendeu entre os dois. "
    "Cerrou os punhos. A raiva cresceu. Era sua maneira de dizer adeus. "
    "Ela entendeu, finalmente, que o luto não acabaria. A sala era um testemunho intrincado da memória. "
    "Aqui está a cena revisada. "
)


class Book:
    def __init__(self):
        self.root = Path(tempfile.mkdtemp())
        (self.root / "Capitulos").mkdir()
        shutil.copytree(BANK, self.root / "Memoria_do_Livro")
        self.script = self.root / "Memoria_do_Livro" / "Producao" / "Scripts" / "book.py"

    def chapter(self, name, text):
        (self.root / "Capitulos" / f"{name}.md").write_text(text, encoding="utf-8")

    def ledger(self, text):
        ledger = self.root / "Memoria_do_Livro" / "Essencial" / "registro_de_continuidade.md"
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(text, encoding="utf-8")

    def run(self, *args):
        return subprocess.run([sys.executable, str(self.script), *args], cwd=str(self.root), text=True,
                              encoding="utf-8", capture_output=True, check=False)

    def rules(self, *chapters):
        data = json.loads(self.run("audit", "--json", *chapters).stdout)
        return {finding["rule"] for chapter in data["chapters"] for finding in chapter["findings"]}

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


class Base(unittest.TestCase):
    def setUp(self):
        self.book = Book()
        self.addCleanup(self.book.close)


class AuditTests(Base):
    def test_clean_prose_has_no_audit_findings(self):
        self.book.chapter("Capitulo01", "# Capítulo 1\n\n" + CLEAN * 4)
        data = json.loads(self.book.run("audit", "--json").stdout)
        self.assertEqual(data["chapters"][0]["findings"], [])

    def test_finds_ai_patterns(self):
        self.book.chapter("Capitulo01", "# Capítulo 1\n\n" + SLOP)
        found = self.book.rules()
        for rule in ("em_dash", "beat_cliche", "silence_cliche", "body_cliche", "explained_subtext",
                     "theme_statement", "label_on_cue", "ai_vocabulary", "chatbot"):
            self.assertIn(rule, found)
        data = json.loads(self.book.run("audit", "--json").stdout)
        self.assertTrue(all(finding["level"] == "REVIEW" for finding in data["chapters"][0]["findings"]))
        report = self.book.run("audit").stdout
        self.assertIn("AVALIAR", report)
        self.assertNotIn("REVIEW", report)

    def test_audit_never_changes_chapter(self):
        self.book.chapter("Capitulo01", SLOP)
        path = self.book.root / "Capitulos" / "Capitulo01.md"
        before = path.read_bytes()
        self.book.run("check")
        self.book.run("audit", "--save")
        self.assertEqual(before, path.read_bytes())

    def test_interrupted_dialogue_dash_is_allowed(self):
        self.book.chapter("Capitulo01", CLEAN * 2 + '\n\n"Eu nunca disse que iria—"\n\n"Pare", disse ele.\n')
        found = self.book.rules()
        self.assertNotIn("dialogue_dash", found)
        self.assertNotIn("em_dash", found)

    def test_dialogue_voice_not_flagged_as_narration(self):
        self.book.chapter("Capitulo01", CLEAN * 2 + '\n\n"Este testemunho intrincado é essencial", disse ela.\n')
        self.assertNotIn("ai_vocabulary", self.book.rules())

    def test_portuguese_dialogue_dashes_are_not_narration(self):
        self.book.chapter("Capitulo01", CLEAN + "\n\n— Se a chuva parar — disse Ana —, sairemos.\n\n"
                          "— O testemunho intrincado está aqui — respondeu Tomás.\n")
        found = self.book.rules()
        self.assertNotIn("em_dash", found)
        self.assertNotIn("ai_vocabulary", found)

    def test_dialogue_suggestion_does_not_flag_dash(self):
        self.book.chapter("Capitulo01", CLEAN + "\n\n— Como você sabe, chegamos ontem — disse Ana.\n")
        found = self.book.rules()
        self.assertIn("as_you_know", found)
        self.assertNotIn("em_dash", found)

    def test_scene_break_and_code_are_not_em_dashes(self):
        self.book.chapter("Capitulo01", CLEAN + "\n\n---\n\n" + CLEAN + "\n\n```\nisto — é código\n```\n")
        self.assertNotIn("em_dash", self.book.rules())

    def test_nested_code_fence_is_not_prose(self):
        self.book.chapter("Capitulo01", CLEAN + "\n\n~~~~\n~~~\nisto — é código\n~~~~\n\n" + CLEAN)
        self.assertNotIn("em_dash", self.book.rules())
        self.book.chapter("Capitulo01", CLEAN + "\n\n~~~~\ncódigo\n~~~~\n\nA porta — aberta — esperava.\n")
        self.assertIn("em_dash", self.book.rules())

    def test_wisdom_closer_only_at_scene_end(self):
        self.book.chapter("Capitulo01", CLEAN + "Teria que ser suficiente.\n\n---\n\n" + CLEAN)
        self.assertIn("wisdom_closer", self.book.rules())

    def test_author_baseline_protects_their_dashes(self):
        sample = self.book.root / "sample.md"
        sample.write_text(("Ele correu — depressa — até a porta e bateu. " + CLEAN) * 12, encoding="utf-8")
        self.book.chapter("Capitulo01", ("Ele correu — depressa — até a porta e bateu. " + CLEAN) * 4)
        self.assertIn("em_dash", self.book.rules())
        self.assertEqual(self.book.run("voice", "sample.md").returncode, 0)
        self.assertNotIn("em_dash", self.book.rules())

    def test_short_voice_sample_rejected(self):
        (self.book.root / "tiny.md").write_text("Texto curto.", encoding="utf-8")
        result = self.book.run("voice", "tiny.md")
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("Traceback", result.stderr)

    def test_old_voice_profile_requires_new_sample(self):
        profile = self.book.root / "Memoria_do_Livro" / "Estilo" / "perfil_de_voz.json"
        profile.write_text(json.dumps({"version": 1, "rates": {}}), encoding="utf-8")
        self.book.chapter("Capitulo01", CLEAN)
        result = self.book.run("audit")
        self.assertEqual(result.returncode, 1)
        self.assertIn("versão anterior", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        (self.book.root / "amostra.md").write_text(CLEAN * 12, encoding="utf-8")
        self.assertEqual(self.book.run("voice", "amostra.md").returncode, 0)
        self.assertEqual(self.book.run("audit").returncode, 0)

    def test_ignore_file(self):
        self.book.chapter("Capitulo01", SLOP)
        ignore = self.book.root / "Memoria_do_Livro" / "Estilo" / "ignorar_na_auditoria.txt"
        ignore.parent.mkdir(parents=True, exist_ok=True)
        ignore.write_text("em_dash\n", encoding="utf-8")
        self.assertNotIn("em_dash", self.book.rules())

    def test_select_single_chapter(self):
        self.book.chapter("Capitulo01", CLEAN)
        self.book.chapter("Capitulo02", SLOP)
        self.assertFalse(self.book.rules("1"))
        self.assertTrue(self.book.rules("2"))

    def test_unknown_chapter_is_friendly(self):
        self.book.chapter("Capitulo01", CLEAN)
        result = self.book.run("audit", "9")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Não foi possível encontrar", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_no_chapters_is_friendly(self):
        result = self.book.run("audit")
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("Traceback", result.stderr)

    def test_repeated_phrase_across_chapters(self):
        openings = ("A balsa chegou tarde.", "A neve fechou a passagem.", "Sua prima vendeu o barco.")
        for number, opening in enumerate(openings, 1):
            self.book.chapter(f"Capitulo0{number}", f"{opening} A cicatriz sobre sua sobrancelha brilhou na luz.")
        self.assertIn("sobrancelha", self.book.run("audit").stdout)


LEDGER = """# Registro de continuidade

## Personagens

| Nome | Apelidos | Morre no capítulo | Observações |
|---|---|---|---|
| [Nome completo] | [Apelido] | [Capítulo N] | |
| Helena | | Cap 2 | |
| Marina | | | |

## Promessas

| Promessa | Palavras-chave | Introduzida no capítulo | Resolvida no capítulo | Observações |
|---|---|---|---|---|
| A chave de bronze | chave de bronze | Cap 3 | Cap 2 | |
| A carta | carta | Cap 1 | | |

## Segredos

| Segredo | Palavras-chave | Personagem | Descobre no capítulo |
|---|---|---|---|
| O testamento falsificado | falsificado | Marina | Cap 3 |

## Fatos

| Sujeito | Atributo | Valor | Desde o capítulo |
|---|---|---|---|
| Marina | olhos | verde | |
| Marina | idade | 40 | Cap 1 |
| Marina | idade | 41 | Cap 1 |
"""


class ContinuityTests(Base):
    def test_continuity_requires_recognized_chapters(self):
        for ledger_present in (True, False):
            with self.subTest(ledger_present=ledger_present):
                ledger = self.book.root / "Memoria_do_Livro" / "Essencial" / "registro_de_continuidade.md"
                if not ledger_present:
                    ledger.unlink()
                result = self.book.run("continuity")
                self.assertEqual(result.returncode, 1)
                self.assertIn("Nenhum capítulo reconhecido", result.stderr)
                self.assertIn("continuidade não foi verificada", result.stderr)
                self.assertNotIn("Tudo no registro concorda", result.stdout)

    def test_continuity_reports_ignored_chapter_and_cannot_succeed(self):
        self.book.chapter("Chapter01", "Ana entrou na sala.")
        for command in ("continuity", "check"):
            with self.subTest(command=command):
                result = self.book.run(command)
                self.assertEqual(result.returncode, 1)
                self.assertIn("Ignorando Chapter01.md", result.stderr)
                self.assertIn("continuidade não foi verificada", result.stderr)
                self.assertNotIn("Tudo no registro concorda", result.stdout)

    def test_continuity_reports_missing_chapter_folder(self):
        (self.book.root / "Capitulos").rmdir()
        result = self.book.run("continuity")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Pasta de capítulos não encontrada", result.stderr)
        self.assertIn("continuidade não foi verificada", result.stderr)

    def test_continuity_reports_missing_ledger_with_chapters(self):
        ledger = self.book.root / "Memoria_do_Livro" / "Essencial" / "registro_de_continuidade.md"
        ledger.unlink()
        self.book.chapter("Capitulo01", "Ana entrou na sala.")
        result = self.book.run("continuity")
        self.assertIn("Registro de continuidade não encontrado", result.stdout)
        self.assertIn("continuidade não foi verificada", result.stdout)
        self.assertNotIn("Tudo no registro concorda", result.stdout)

    def test_english_sections_and_headers_are_rejected(self):
        ledgers = (
            "## Characters\n\n| Name | Dies in |\n|---|---|\n| Ana | Cap 1 |\n",
            "## Promises\n\n| Promise |\n|---|\n| A carta |\n",
            "## Secrets\n\n| Secret |\n|---|\n| O testamento |\n",
            "## Facts\n\n| Subject | Attribute | Value |\n|---|---|---|\n| Ana | olhos | verde |\n",
            "## Personagens\n\n| Nome | Dies in |\n|---|---|\n| Ana | Cap 1 |\n",
            "## Personagens\n\n| Name | Morre no capítulo |\n|---|---|\n| Ana | Cap 1 |\n",
        )
        self.book.chapter("Capitulo01", "Ana partiu.")
        for ledger in ledgers:
            with self.subTest(ledger=ledger):
                self.book.ledger(ledger)
                result = self.book.run("continuity")
                self.assertEqual(result.returncode, 1)
                self.assertIn("português", result.stderr)
                self.assertNotIn("Tudo no registro concorda", result.stdout)

    def test_english_chapter_reference_is_rejected(self):
        self.book.chapter("Capitulo01", "Ana partiu.")
        for reference in ("Chapter 1", "Ch. 1", "Prologue", "Interlude 1", "Epilogue"):
            with self.subTest(reference=reference):
                self.book.ledger("## Personagens\n\n| Nome | Morre no capítulo |\n|---|---|\n"
                                 f"| Ana | {reference} |\n")
                result = self.book.run("continuity")
                self.assertEqual(result.returncode, 1)
                self.assertIn(f"não foi possível ler o capítulo '{reference}'", result.stdout)

    def test_english_chapter_files_are_ignored_with_warning(self):
        for name in ("Prólogo", "Capítulo01", "Interlúdio01", "Epílogo"):
            self.book.chapter(name, CLEAN)
        for name in ("Chapter02", "Prologue", "Interlude01", "Epilogue"):
            self.book.chapter(name, CLEAN)
        result = self.book.run("audit", "--json")
        self.assertEqual(result.returncode, 0)
        self.assertEqual([item["chapter"] for item in json.loads(result.stdout)["chapters"]],
                         ["Prólogo", "Capítulo 1", "Interlúdio 1", "Epílogo"])
        for name in ("Chapter02", "Prologue", "Interlude01", "Epilogue"):
            self.assertIn(f"Ignorando {name}.md", result.stderr)

    def test_death_header_with_and_without_accent(self):
        self.book.chapter("Capitulo01", "Ana partiu.")
        self.book.chapter("Capitulo02", "Ana entrou na sala.")
        for header in ("Morre no capítulo", "Morre no capitulo"):
            with self.subTest(header=header):
                self.book.ledger(f"## Personagens\n\n| Nome | {header} |\n|---|---|\n| Ana | Cap 1 |\n")
                result = self.book.run("continuity")
                self.assertEqual(result.returncode, 0)
                self.assertIn("Ana", result.stdout)
                self.assertIn("Capítulo 2", result.stdout)
                self.assertNotIn("Tudo no registro concorda", result.stdout)

    def test_finds_contradictions(self):
        self.book.ledger(LEDGER)
        self.book.chapter("Capitulo01", "Marina sabia que o testamento era falsificado. A carta estava na mesa. Marena acenou.")
        self.book.chapter("Capitulo02", "Marina tinha olhos de cor azul.")
        self.book.chapter("Capitulo03", "Helena entrou na sala com a chave de bronze.")
        result = self.book.run("continuity")
        self.assertEqual(result.returncode, 1)
        for text in ("aparece após morrer", "antes de ser introduzida", "antes de descobrir", "deveria ser 'verde'",
                     "grafia incorreta", "mesmo ponto da história", "ainda não tem resolução"):
            self.assertIn(text, result.stdout)

    def test_accented_name_spelling_suggestions(self):
        cases = (
            ("Júlia", "Júla abriu a porta.", "'Júla' pode ser uma grafia incorreta de 'Júlia'"),
            ("João", "Joao abriu a porta.", "'Joao' pode ser uma grafia incorreta de 'João'"),
            ("Álvaro", "Alvaro abriu a porta.", "'Alvaro' pode ser uma grafia incorreta de 'Álvaro'"),
            ("A\u0301lvaro", "Alvaro abriu a porta.", "'Alvaro' pode ser uma grafia incorreta de 'Álvaro'"),
            ("Júlia", "Júlia abriu a porta.", None),
            ("Júlia", "Ju\u0301lia abriu a porta.", None),
            ("Mártin", "Mártir era uma palavra. Ele era mártir.", None),
        )
        for name, chapter, suggestion in cases:
            with self.subTest(name=name, chapter=chapter):
                self.book.ledger("## Personagens\n\n| Nome | Apelidos |\n|---|---|\n"
                                 f"| {name} | |\n")
                self.book.chapter("Capitulo01", chapter)
                result = self.book.run("continuity")
                self.assertEqual(result.returncode, 0)
                if suggestion:
                    self.assertIn(suggestion, result.stdout)
                else:
                    self.assertNotIn("grafia incorreta", result.stdout)

    def test_template_ledger_is_quiet(self):
        self.book.chapter("Capitulo01", CLEAN)
        result = self.book.run("continuity")
        self.assertEqual(result.returncode, 0)
        self.assertIn("concorda", result.stdout)

    def test_fact_can_change_over_time(self):
        self.book.ledger("## Fatos\n\n| Sujeito | Atributo | Valor | Desde o capítulo |\n|---|---|---|---|\n"
                         "| Marina | cabelo | preto | |\n| Marina | cabelo | branco | Cap 2 |\n")
        self.book.chapter("Capitulo01", "Marina prendeu o cabelo preto.")
        self.book.chapter("Capitulo02", "Marina prendeu o cabelo branco.")
        result = self.book.run("continuity")
        self.assertEqual(result.returncode, 0)
        self.assertNotIn("deveria ser", result.stdout)

    def test_color_agreement_in_singular_and_plural(self):
        cases = (
            ("verde", "azuis", True),
            ("verdes", "azul", True),
            ("verde", "verdes", False),
            ("verdes", "verde", False),
            ("azul", "azuis", False),
            ("azul", "verdes", True),
            ("castanha", "castanhos", False),
            ("azul", "castanhas", True),
            ("azul", "castanhos", True),
            ("marrom", "marrons", False),
            ("verde", "marrons", True),
            ("brancos", "pretos", True),
            ("azul", "cinzentos", True),
            ("verde", "azuladas", True),
            ("gray", "grey", False),
        )
        for registered, described, warning in cases:
            with self.subTest(registered=registered, described=described):
                self.book.ledger("## Fatos\n\n| Sujeito | Atributo | Valor | Desde o capítulo |\n"
                                 "|---|---|---|---|\n"
                                 f"| Marina | olhos | {registered} | |\n")
                self.book.chapter("Capitulo01", f"Marina tinha olhos {described}.")
                result = self.book.run("continuity")
                self.assertEqual(result.returncode, 0)
                self.assertEqual("deveria ser" in result.stdout, warning, result.stdout)


@unittest.skipUnless(shutil.which("vale"), "vale not found")
class ValeTests(Base):
    def test_portuguese_rules_and_dialogue_dash(self):
        self.book.chapter("Capitulo01", "— A chuva vai passar — disse Ana.\n\n"
                          "O silêncio se estendeu. Era um plano intrincado.\n")
        chapter = self.book.root / "Capitulos" / "Capitulo01.md"
        config = self.book.root / "Memoria_do_Livro" / "Producao" / "Vale" / "vale.ini"
        result = subprocess.run(["vale", f"--config={config}", "--output=JSON", "--no-exit", str(chapter)],
                                cwd=str(self.book.root), text=True, encoding="utf-8", capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        findings = [item for entries in json.loads(result.stdout).values() for item in entries]
        checks = {item["Check"] for item in findings}
        self.assertIn("BookWriter.StockPhrases", checks)
        self.assertIn("BookWriter.AIWords", checks)
        self.assertNotIn("BookWriter.EmDash", checks)
        lint = self.book.run("lint")
        self.assertEqual(lint.returncode, 0, lint.stderr)
        self.assertIn("silêncio", lint.stdout)
        self.assertIn("intrincado", lint.stdout)


@unittest.skipUnless(shutil.which("pandoc"), "pandoc not found")
class ExportTests(Base):
    def test_epub_and_docx(self):
        self.book.chapter("Prologo", "# Prólogo\n\n" + CLEAN)
        self.book.chapter("Capitulo01", "# Capítulo 1\n\n" + CLEAN)
        brief = self.book.root / "Memoria_do_Livro" / "Essencial" / "resumo_do_projeto.md"
        brief.parent.mkdir(parents=True, exist_ok=True)
        brief.write_text("**Título**: O Porto da Saudade\n\n**Autor**: Ágata Silva\n\n**Idioma**: pt-BR\n", encoding="utf-8")
        cover = self.book.root / "Manuscrito" / "capa.png"
        cover.parent.mkdir(parents=True, exist_ok=True)
        cover.write_bytes(base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jwj8AAAAASUVORK5CYII="
        ))
        result = self.book.run("export", "all")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Documento Word pronto", result.stdout)
        self.assertIn("Manuscrito concluído", result.stdout)
        self.assertIn("EPUB pronto", result.stdout)
        manuscript = self.book.root / "Manuscrito"
        self.assertTrue((manuscript / "LIVRO.docx").is_file())
        with zipfile.ZipFile(manuscript / "LIVRO.epub") as archive:
            opf = next(name for name in archive.namelist() if name.endswith(".opf"))
            metadata = archive.read(opf).decode("utf-8")
            self.assertIn("EPUB/text/cover.xhtml", archive.namelist())
            self.assertTrue(any(name.startswith("EPUB/media/") and name.endswith(".png")
                                for name in archive.namelist()))
        self.assertIn("O Porto da Saudade", metadata)
        self.assertIn("Ágata Silva", metadata)
        self.assertIn("pt-BR", metadata)

        brief.write_text("**Title**: Legacy title\n\n**Author**: Legacy author\n\n**Language**: en\n",
                         encoding="utf-8")
        result = self.book.run("export", "epub")
        self.assertEqual(result.returncode, 0, result.stderr)
        with zipfile.ZipFile(manuscript / "LIVRO.epub") as archive:
            opf = next(name for name in archive.namelist() if name.endswith(".opf"))
            metadata = archive.read(opf).decode("utf-8")
        self.assertIn(self.book.root.name, metadata)
        self.assertIn("pt-BR", metadata)
        self.assertNotIn("Legacy title", metadata)
        self.assertNotIn("Legacy author", metadata)
        self.assertEqual([p.name for p in manuscript.iterdir() if p.name.startswith(".")], [])

    def test_flags_block_final_but_not_draft(self):
        self.book.chapter("Capitulo01", CLEAN + "[PESQUISA NECESSARIA: data]")
        manuscript = self.book.root / "Manuscrito"
        manuscript.mkdir()
        (manuscript / "LIVRO.epub").write_text("PREVIOUS", encoding="utf-8")
        self.assertEqual(self.book.run("export", "epub").returncode, 1)
        self.assertEqual((manuscript / "LIVRO.epub").read_text(encoding="utf-8"), "PREVIOUS")
        self.assertEqual(self.book.run("export", "epub", "--draft").returncode, 0)
        self.assertTrue((manuscript / "LIVRO_RASCUNHO.epub").is_file())


class MiscTests(Base):
    def test_help_and_argument_errors_are_in_portuguese(self):
        help_result = self.book.run("--help")
        self.assertEqual(help_result.returncode, 0)
        for text in ("Uso:", "argumentos posicionais:", "opções:", "mostrar esta ajuda"):
            self.assertIn(text, help_result.stdout)

        for args, message in ((("voice",), "argumentos são obrigatórios"),
                              (("export", "pdf"), "opção inválida"),
                              (("doctor", "--inexistente"), "argumentos não reconhecidos")):
            with self.subTest(args=args):
                result = self.book.run(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn(message, result.stderr)

    def test_doctor_runs_without_optional_tools(self):
        env = dict(os.environ, PATH="")
        result = subprocess.run([sys.executable, str(self.book.script), "doctor"], text=True, encoding="utf-8",
                                capture_output=True, env=env, check=False)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Ferramentas opcionais", result.stdout)

    def test_export_without_pandoc_is_friendly(self):
        self.book.chapter("Capitulo01", CLEAN)
        env = dict(os.environ, PATH="")
        result = subprocess.run([sys.executable, str(self.book.script), "export"], text=True, encoding="utf-8",
                                capture_output=True, env=env, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Pandoc", result.stderr)


@unittest.skipUnless(os.name == "nt", "Windows only")
class WindowsMessageTests(Base):
    def test_combine_reports_gap_and_empty_chapter(self):
        self.book.chapter("Capitulo01", CLEAN)
        self.book.chapter("Capitulo03", "")
        script = self.book.script.parent / "combine_chapters.ps1"
        result = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)],
                                cwd=str(self.book.root), text=True, encoding="utf-8", capture_output=True, check=False)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Números de capítulo ausentes: 2-2", result.stderr)
        self.assertIn("Capitulo03.md (o arquivo está vazio)", result.stderr)
        self.assertIn("Manuscrito concluído", result.stdout)

    def test_batch_unknown_option_is_in_portuguese(self):
        script = self.book.script.parent / "generate_docx.bat"
        result = subprocess.run([os.environ["COMSPEC"], "/c", str(script), "--no-open", "--inexistente"],
                                cwd=str(self.book.root), text=True, encoding="utf-8", capture_output=True, check=False)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Opção desconhecida: --inexistente", result.stdout)


if __name__ == "__main__":
    unittest.main()