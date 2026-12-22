#!/usr/bin/env python3
"""Ferramentas para verificar e exportar um livro.

    python3 Memoria_do_Livro/Producao/Scripts/book.py check

Comandos:
    doctor               Mostra a configuração e as ferramentas opcionais
    check                Verifica prosa, continuidade e pesquisa pendente
    audit [capítulos]    Examina padrões de prosa (por exemplo: audit 3 7)
    voice ARQUIVO        Cria um perfil a partir da escrita do autor
    continuity           Compara a história com o registro de continuidade
    lint                 Executa Vale e Harper quando instalados
    export [docx|epub|all] [--draft]   Exporta o livro

Requer Python 3.8 ou superior. As verificações não alteram capítulos.
As listas de padrões foram adaptadas dos projetos citados em THIRD_PARTY_NOTICES.md.
"""

import argparse
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import unicodedata
from collections import defaultdict
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT = SCRIPT_DIR.parents[2]
CHAPTERS = PROJECT / "Capitulos"
BANK = PROJECT / "Memoria_do_Livro"
MANUSCRIPT = PROJECT / "Manuscrito"
RESEARCH = PROJECT / "Pesquisa"
BASELINE = BANK / "Estilo" / "perfil_de_voz.json"
IGNORE = BANK / "Estilo" / "ignorar_na_auditoria.txt"
LEDGER = BANK / "Essencial" / "registro_de_continuidade.md"
FLAG = "[PESQUISA NECESSARIA"
MIN_SAMPLE_WORDS = 300
GOOD_SAMPLE_WORDS = 1500

WORD = re.compile(r"[^\W\d_]+(?:['’-][^\W\d_]+)*")
ABBREVIATIONS = re.compile(r"\b(Sr|Sra|Srta|Dr|Dra|Prof|Profa|Eng|Jr|etc)\.", re.IGNORECASE)


# ---------------------------------------------------------------- Chapters

RETIRED = re.compile(r"^(antigo|rascunho|backup|copia|copy|bak|draft|old|reserva|arquivo|anterior|prev|previous|archive|wip|v\d+|rev\d*)([\s_.-]*\d+)?$")


class BookError(Exception):
    """A problem the author can fix, reported without a traceback."""


class PortugueseHelpFormatter(argparse.RawDescriptionHelpFormatter):
    def start_section(self, heading):
        names = {"positional arguments": "argumentos posicionais", "options": "opções", "optional arguments": "opções"}
        super().start_section(names.get(heading, heading))

    def _format_usage(self, usage, actions, groups, prefix):
        return super()._format_usage(usage, actions, groups, "Uso: " if prefix is None else prefix)


class BookArgumentParser(argparse.ArgumentParser):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("formatter_class", PortugueseHelpFormatter)
        kwargs.setdefault("add_help", False)
        super().__init__(*args, **kwargs)
        self.add_argument("-h", "--help", action="help", help="mostrar esta ajuda e sair")

    def error(self, message):
        translations = (
            ("the following arguments are required:", "os seguintes argumentos são obrigatórios:"),
            ("unrecognized arguments:", "argumentos não reconhecidos:"),
            ("invalid choice:", "opção inválida:"),
            ("(choose from ", "(escolha entre "),
            ("expected at least one argument", "espera pelo menos um argumento"),
            ("expected one argument", "espera um argumento"),
            ("ignored explicit argument", "argumento explícito ignorado"),
            ("argument ", "argumento "),
        )
        for original, translated in translations:
            message = message.replace(original, translated)
        self.print_usage(sys.stderr)
        self.exit(2, f"{self.prog}: erro: {message}\n")


def chapter_key(stem):
    name = stem.lower()
    match = re.match(r"^pr(?:o|ó)logo(.*)$", name)
    if match:
        key, rest = (0, 0, 0), match.group(1)
    else:
        match = re.match(r"^cap(?:i|í)tulo[\s_.-]*(\d+)(.*)$", name)
        if match:
            key, rest = (1, int(match.group(1)), 0), match.group(2)
        else:
            match = re.match(r"^interl(?:u|ú)dio[\s_.-]*(\d+)(.*)$", name)
            if match:
                key, rest = (1, int(match.group(1)), 1), match.group(2)
            else:
                match = re.match(r"^ep(?:i|í)logo(.*)$", name)
                if not match:
                    return None
                key, rest = (2, 0, 0), match.group(1)
    rest = re.sub(r"[()]", " ", rest).strip(" \t_.-")
    return "retired" if RETIRED.match(rest) else key


def label(key):
    section, number, order = key
    if section == 0:
        return "Prólogo"
    if section == 2:
        return "Epílogo"
    return f"Interlúdio {number}" if order else f"Capítulo {number}"


def parse_reference(text):
    text = (text or "").strip().lower().strip("*")
    if not text or text in {"-", "—", "–", "none", "n/a", "tbd", "open"}:
        return None
    if text.startswith("prólogo") or text.startswith("prologo"):
        return (0, 0, 0)
    if text.startswith("epílogo") or text.startswith("epilogo"):
        return (2, 0, 0)
    match = re.match(r"^interl(?:u|ú)dio\s*(\d+)", text)
    if match:
        return (1, int(match.group(1)), 1)
    match = re.match(r"^(?:cap(?:i|í)tulo|cap\.?|cáp\.?)?\s*(\d+)", text)
    if match:
        return (1, int(match.group(1)), 0)
    return None


def book_chapters():
    if not CHAPTERS.is_dir():
        raise BookError(f"Pasta de capítulos não encontrada em {CHAPTERS}")
    found = {}
    for path in sorted(CHAPTERS.glob("*.md")):
        key = chapter_key(path.stem)
        if key is None:
            print(f"Aviso: Ignorando {path.name} (o nome não corresponde a prólogo, capítulo, interlúdio ou epílogo)", file=sys.stderr)
            continue
        if key == "retired":
            continue
        if key in found:
            raise BookError(f"Dois arquivos correspondem a {label(key)}: {found[key].name} e {path.name}")
        found[key] = path
    return dict(sorted(found.items()))


def read_text(path):
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise BookError(f"{path.name} não está em UTF-8. Salve o arquivo em UTF-8 e tente novamente.")
    except OSError as error:
        raise BookError(f"Não foi possível ler {path}: {error.strerror}")


def select_chapters(requests):
    chapters = book_chapters()
    if not requests:
        return chapters
    chosen = {}
    for request in requests:
        key = parse_reference(request)
        if key not in chapters:
            raise BookError(f"Não foi possível encontrar o capítulo '{request}'")
        chosen[key] = chapters[key]
    return dict(sorted(chosen.items()))


# ---------------------------------------------------------------- Parsing prose


class Paragraph:
    def __init__(self, line, text, ends_scene=False):
        self.line = line
        self.text = text
        self.ends_scene = ends_scene
        self.narration, self.dialogue = split_dialogue(text)

    def line_at(self, position):
        return self.line + self.text.count("\n", 0, position)


def split_dialogue(text):
    """Returns narration and dialogue as same-length strings, blanking the other."""
    spans = []
    start = None
    for index, char in enumerate(text):
        if start is None and char in '“"':
            start = index
        elif start is not None and char in '”"':
            spans.append((start, index + 1))
            start = None
    if start is not None:
        spans.append((start, len(text)))
    for match in re.finditer(r"(?m)^[ \t]*[—–][^\n]*(?:\n|$)", text):
        spans.append(match.span())
    spans = sorted(set(spans))
    merged = []
    for begin, end in spans:
        if merged and begin <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((begin, end))
    spans = merged
    if not spans:
        pattern = r"(?:(?<=^)|(?<=[\s(]))[‘'](?=\S).+?[’'](?=[\s.,!?;:)]|$)"
        spans = [match.span() for match in re.finditer(pattern, text, flags=re.S)]

    def blank(segment):
        return re.sub(r"[^\n]", " ", segment)

    narration, dialogue, cursor = [], [], 0
    for begin, end in spans:
        narration += [text[cursor:begin], blank(text[begin:end])]
        dialogue += [blank(text[cursor:begin]), text[begin:end]]
        cursor = end
    narration.append(text[cursor:])
    dialogue.append(blank(text[cursor:]))
    return "".join(narration), "".join(dialogue)


def parse_prose(text):
    text = re.sub(r"<!--.*?-->", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    lines = text.splitlines()
    index = 0
    if lines and lines[0].strip() == "---" and len(lines) > 1 and re.match(r"^[\w-]+:", lines[1]):
        index = 1
        while index < len(lines) and lines[index].strip() not in {"---", "..."}:
            index += 1
        index += 1

    paragraphs, buffer, start, fence = [], [], 0, None

    def flush(ends_scene=False):
        nonlocal buffer
        if buffer:
            body = "\n".join(buffer)
            body = re.sub(r"\*", " ", body)
            body = re.sub(r"(?<!\w)_|_(?!\w)", " ", body)
            paragraphs.append(Paragraph(start, body))
            buffer = []
        if ends_scene and paragraphs:
            paragraphs[-1].ends_scene = True

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        number = index + 1
        index += 1
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence) and not marker.group(2).strip():
                fence = None
        elif marker:
            flush()
            fence = marker.group(1)
        elif re.fullmatch(r"-{3,}|\*{3,}|_{3,}", stripped):
            flush(ends_scene=True)
        elif not stripped or stripped.startswith(("#", "|", "<")):
            flush()
        else:
            if not buffer:
                start = number
            buffer.append(re.sub(r"^\s*>\s?", "", line))
    flush(ends_scene=True)
    return paragraphs


def word_count(text):
    return len(WORD.findall(text))


def sentences(text):
    protected = ABBREVIATIONS.sub(lambda m: m.group(1) + "·", text)
    found = re.findall(r"[^.!?…]+(?:[.!?…]+[\"”’')]*|$)", protected)
    return [item.strip().replace("·", ".") for item in found if WORD.search(item)]


def snippet(text, begin, end, width=42):
    left = max(0, begin - width)
    right = min(len(text), end + width)
    body = re.sub(r"\s+", " ", text[left:right]).strip()
    return ("..." if left else "") + body + ("..." if right < len(text) else "")


# ---------------------------------------------------------------- Audit rules


class Rule:
    def __init__(self, id, title, pattern, scope, limit, fix):
        self.id, self.title, self.scope, self.limit, self.fix = id, title, scope, limit, fix
        self.regex = re.compile(pattern, re.IGNORECASE | re.MULTILINE)


# Counted per 1,000 words, then compared with the author's own rate when known.
RATE_RULES = [
    Rule("em_dash", "Travessões na narração", r"—|(?<=\w)--(?=\w)|\s--\s|(?<=\w) – (?=\w)", "narration", 4,
         "Avalie a frequência em contexto; incisos e interrupções podem ser intencionais."),
    Rule("not_x_but_y", "Construções com 'não ... mas'",
         r"\bnão\b[^.!?\n]{1,45},\s*mas\b", "narration", 1.5,
         "Verifique se a repetição contribui para o sentido e o ritmo."),
    Rule("body_cliche", "Reações corporais recorrentes",
         r"\b(?:cerrou os punhos|apertou os punhos|o coração disparou|o estômago revirou|um arrepio percorreu)\b",
         "narration", 2, "Observe se as reações se repetem sem distinguir os personagens."),
    Rule("silence_cliche", "Expressões sobre silêncio",
         r"\b(?:o silêncio se estendeu|o silêncio pairou|pairou no ar)\b",
         "narration", 0.5, "Avalie se a expressão funciona na cena ou se está se repetindo."),
    Rule("beat_cliche", "Pausas e mudanças recorrentes",
         r"\b(?:algo mudou|soltou o ar|um instante se passou)\b",
         "narration", 0.5, "Examine a função da expressão antes de alterá-la."),
    Rule("ai_vocabulary", "Vocabulário a examinar",
         r"\b(?:intrincad[oa]s?|intrínsec[oa]s?|meticulos[oa]s?|testemunho)\b",
         "narration", 0.5, "A palavra não é um erro; avalie a adequação e a repetição."),
    Rule("filter_words", "Verbos de percepção",
         r"\b(?:percebeu|notou|observou|sentiu|parecia)\b", "narration", 8,
         "Verifique se a percepção é necessária ao ponto de vista."),
    Rule("intensifiers", "Intensificadores recorrentes",
         r"\b(?:muito|extremamente|incrivelmente|realmente|totalmente)\b", "narration", 8,
         "Avalie a frequência sem eliminar usos que contribuam para a voz."),
]

# Worth reading every time they appear.
ALWAYS_RULES = [
    Rule("chatbot", "Possível comentário de assistente",
         r"\b(?:espero que isso ajude|aqui está (?:a cena|o capítulo|o texto) revisad[oa]|como (?:uma )?inteligência artificial)\b",
         "narration", 0, "Confira se o trecho pertence ao manuscrito."),
    Rule("scaffolding", "Possível nota de planejamento",
         r"\[(?:inserir[^\]]*|terminar aqui|nota de revisão[^\]]*)\]",
         "narration", 0, "Confira se a nota deve permanecer no manuscrito."),
    Rule("explained_subtext", "Possível explicação de subtexto",
         r"\b(?:era (?:a |o )?(?:sua |seu )?maneira de|o que (?:ela|ele) queria dizer era)\b",
         "narration", 0, "Avalie se a explicação contribui para a cena."),
    Rule("theme_statement", "Possível explicação de tema",
         r"\b(?:ela|ele) (?:entendeu|compreendeu|percebeu),? (?:enfim,? |finalmente,? )?que\b[^.!?\n]{0,80}\b(?:amor|luto|perda|esperança|memória)\b",
         "narration", 0, "Considere se a reflexão é adequada à voz e ao momento."),
    Rule("label_on_cue", "Reação seguida de emoção nomeada",
         r"\b(?:coração|peito|estômago|punhos)\b[^.\n]{0,60}\.\s+[^.\n]{0,40}\b(?:medo|raiva|pânico|alívio|vergonha)\b",
         "narration", 0, "Avalie se a reação e a emoção cumprem funções distintas."),
    Rule("as_you_know", "Possível exposição no diálogo",
         r"\b(?:como você (?:sabe|lembra)|como vocês (?:sabem|lembram))\b",
         "dialogue", 0, "Verifique se a fala combina com a relação entre os personagens."),
]

WISDOM_CLOSER = re.compile(
    r"\b(?:teria que ser suficiente|teria de ser suficiente|e isso bastava|era um começo)\b[.!?\"”]*\s*$",
    re.IGNORECASE,
)
STOPWORDS = set(
    "a ao aos as o os um uma uns umas e ou mas se que com de da das do dos em no na nos nas por para sobre "
    "como quando enquanto porque sem seu sua seus suas ele ela eles elas meu minha meus minhas nosso nossa "
    "nossos nossas isto isso aquilo lhe lhes foi são era eram será seria foi ter tenha têm tinha tinham "
    "muito pouca pouco mais menos já ainda não nem aqui ali entre depois antes então".split()
)
def audit_ignores():
    if not IGNORE.is_file():
        return set()
    entries = set()
    for line in read_text(IGNORE).splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            entries.add(line.lower())
    return entries


def load_baseline():
    if not BASELINE.is_file():
        return None
    try:
        data = json.loads(read_text(BASELINE))
    except ValueError:
        raise BookError(f"{BASELINE.name} está danificado. Execute o comando voice novamente.")
    if not isinstance(data, dict) or data.get("version") != 2 or not isinstance(data.get("rates"), dict):
        raise BookError("O perfil de voz é de uma versão anterior. Gere outro com o comando voice e uma amostra do autor.")
    return data


def rate_limit(rule, baseline):
    if not baseline or rule.id not in baseline["rates"]:
        return rule.limit
    author = baseline["rates"][rule.id] * 1.25
    return round(max(author, rule.limit * 0.5), 2)


def scoped(paragraph, scope):
    return {"narration": paragraph.narration, "dialogue": paragraph.dialogue, "all": paragraph.text}[scope]


def collect(rule, paragraphs):
    hits = []
    for paragraph in paragraphs:
        text = scoped(paragraph, rule.scope)
        for match in rule.regex.finditer(text):
            hits.append({"line": paragraph.line_at(match.start()),
                         "quote": snippet(paragraph.text, match.start(), match.end())})
    return hits


def measure_rates(paragraphs):
    words = sum(word_count(item.text) for item in paragraphs) or 1
    return {rule.id: round(len(collect(rule, paragraphs)) * 1000 / words, 2) for rule in RATE_RULES}


def sentence_variation(paragraphs):
    lengths = [word_count(item) for paragraph in paragraphs for item in sentences(paragraph.text)]
    if len(lengths) < 20 or not statistics.mean(lengths):
        return None
    return round(statistics.pstdev(lengths) / statistics.mean(lengths), 2)


def audit_chapter(key, path, baseline, ignores):
    paragraphs = parse_prose(read_text(path))
    words = sum(word_count(item.text) for item in paragraphs)
    findings = []
    per_thousand = 1000 / (words or 1)

    def add(rule_id, level, title, count, detail, fix, hits):
        if rule_id not in ignores:
            findings.append({"rule": rule_id, "level": level, "title": title, "count": count,
                             "detail": detail, "fix": fix, "hits": hits})

    for rule in ALWAYS_RULES:
        hits = collect(rule, paragraphs)
        if hits:
            add(rule.id, "REVIEW", rule.title, len(hits), f"{len(hits)} ocorrência(s)", rule.fix, hits)

    for rule in RATE_RULES:
        hits = collect(rule, paragraphs)
        if not hits:
            continue
        rate = len(hits) * per_thousand
        limit = rate_limit(rule, baseline)
        if rate <= limit:
            continue
        source = "referência do autor" if baseline and rule.id in baseline["rates"] else "referência inicial"
        add(rule.id, "REVIEW", rule.title, len(hits), f"{rate:.1f} por 1.000 palavras ({source}: {limit:g})", rule.fix, hits)

    closers = []
    for paragraph in paragraphs:
        if paragraph.ends_scene and WISDOM_CLOSER.search(paragraph.narration.rstrip()):
            last = len(paragraph.text.rstrip())
            closers.append({"line": paragraph.line_at(max(last - 1, 0)), "quote": snippet(paragraph.text, max(last - 40, 0), last)})
    if closers:
        add("wisdom_closer", "REVIEW", "Possível conclusão explicativa", len(closers), f"{len(closers)} ocorrência(s)",
            "Avalie se o encerramento corresponde à intenção da cena.", closers)

    variation = sentence_variation(paragraphs)
    floor = 0.35
    if baseline and baseline.get("sentence_variation"):
        floor = round(min(baseline["sentence_variation"] * 0.75, 0.45), 2)
    if variation is not None and variation < floor:
        add("rhythm", "REVIEW", "Frases com extensão semelhante", 1, f"variação {variation} (referência: {floor})",
            "Leia o ritmo em contexto; a regularidade pode ser intencional.", [])

    runs = []
    openers = []
    for paragraph in paragraphs:
        for item in sentences(paragraph.text):
            tokens = [word.lower() for word in WORD.findall(item)]
            openers.append((" ".join(tokens[:2]), paragraph.line))
    index = 0
    while index + 2 < len(openers):
        if openers[index][0] and openers[index][0] == openers[index + 1][0] == openers[index + 2][0]:
            runs.append({"line": openers[index][1], "quote": f"Três frases começam com '{openers[index][0]}'"})
            index += 3
        else:
            index += 1
    if len(runs) > 1:
        add("anaphora", "REVIEW", "Inícios de frase repetidos", len(runs), f"{len(runs)} sequência(s)",
            "Avalie se a repetição é intencional.", runs)

    return {"chapter": label(key), "words": words, "findings": findings, "paragraphs": paragraphs}


def repeated_phrases(chapters, ignores, size=5, min_chapters=3):
    if "repeated_phrase" in ignores:
        return []
    seen = defaultdict(set)
    for result in chapters:
        for paragraph in result["paragraphs"]:
            for sentence in sentences(paragraph.narration):
                tokens = [word.lower() for word in WORD.findall(sentence)]
                for index in range(len(tokens) - size + 1):
                    phrase = tokens[index:index + size]
                    if sum(word not in STOPWORDS for word in phrase) >= 3:
                        seen[" ".join(phrase)].add(result["chapter"])
    repeated = {phrase: names for phrase, names in seen.items() if len(names) >= min_chapters}
    kept = []
    for phrase in sorted(repeated, key=lambda item: (-len(repeated[item]), item)):
        if not any(len(set(phrase.split()) & set(other.split())) >= 3 for other in kept):
            kept.append(phrase)
    return [(phrase, len(repeated[phrase])) for phrase in kept[:5]]


def book_findings(results, ignores):
    notes = []
    if len(results) >= 4:
        lengths = [item["words"] for item in results]
        if statistics.mean(lengths):
            variation = statistics.pstdev(lengths) / statistics.mean(lengths)
            if variation < 0.2 and "chapter_length" not in ignores:
                notes.append("Os capítulos têm extensões semelhantes; avalie se isso favorece o ritmo do livro.")
        one_line = 0
        for item in results:
            if item["paragraphs"] and len(sentences(item["paragraphs"][-1].text)) == 1:
                one_line += 1
        if one_line / len(results) > 0.5 and "chapter_endings" not in ignores:
            notes.append(f"{one_line} de {len(results)} capítulos terminam com um parágrafo de uma frase; avalie o efeito.")
    for phrase, count in repeated_phrases(results, ignores):
        notes.append(f"'{phrase}' aparece em {count} capítulos; avalie a repetição em contexto.")
    return notes


def run_audit(requests, empty_message="Nenhum capítulo encontrado. Adicione um arquivo como Capitulos/Capitulo01.md."):
    chapters = select_chapters(requests)
    if not chapters:
        raise BookError(empty_message)
    baseline = load_baseline()
    ignores = audit_ignores()
    results = [audit_chapter(key, path, baseline, ignores) for key, path in chapters.items()]
    return results, book_findings(results, ignores), baseline


def render_audit(results, notes, baseline, show_all=False):
    words = sum(item["words"] for item in results)
    reviews = sum(1 for item in results for finding in item["findings"] if finding["level"] == "REVIEW")
    out = [f"Auditoria de prosa: {len(results)} capítulo(s), {words:,} palavras",
           "São sugestões para leitura em contexto, não erros nem prova de texto feito por IA. Nada foi alterado."]
    out.append("Comparação com a escrita do autor." if baseline else "Limites padrão. Use o comando voice com uma amostra da própria escrita.")
    out.append("As regras são limitadas e não substituem revisão humana ou correção gramatical.")
    out.append(f"\nResumo: {reviews} ponto(s) para avaliar")
    for item in results:
        if not item["findings"]:
            continue
        out.append(f"\n{item['chapter']} ({item['words']:,} palavras)")
        for finding in sorted(item["findings"], key=lambda entry: entry["level"]):
            level = {"REVIEW": "AVALIAR", "FIX": "CORRIGIR"}.get(finding["level"], finding["level"])
            out.append(f"  {level:<8} {finding['title']}: {finding['detail']}")
            out.append(f"         {finding['fix']}")
            hits = finding["hits"] if show_all else finding["hits"][:3]
            for hit in hits:
                out.append(f"         linha {hit['line']}: {hit['quote']}")
            if len(finding["hits"]) > len(hits):
                out.append(f"         e mais {len(finding['hits']) - len(hits)} (use --all)")
    if notes:
        out.append("\nLivro completo")
        out += [f"  - {note}" for note in notes]
    if not reviews and not notes:
        out.append("\nNenhum padrão dessas regras foi encontrado.")
    return "\n".join(out)


def command_audit(args):
    results, notes, baseline = run_audit(args.chapters)
    if args.json:
        payload = {"chapters": [{key: value for key, value in item.items() if key != "paragraphs"} for item in results],
                   "book": notes, "uses_author_baseline": bool(baseline)}
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0
    report = render_audit(results, notes, baseline, args.all)
    print(report)
    if args.save:
        RESEARCH.mkdir(exist_ok=True)
        target = RESEARCH / "auditoria_de_prosa.md"
        write_atomic(target, "# Auditoria de prosa\n\n```text\n" + render_audit(results, notes, baseline, True) + "\n```\n")
        print(f"\nSalvo em {target}")
    return 0


# ---------------------------------------------------------------- Voice


def command_voice(args):
    paragraphs = []
    names = []
    for item in args.files:
        path = Path(item)
        if not path.is_absolute():
            path = Path.cwd() / path
        if not path.is_file():
            raise BookError(f"Amostra não encontrada: {item}")
        paragraphs += parse_prose(read_text(path))
        names.append(path.name)
    words = sum(word_count(item.text) for item in paragraphs)
    if words < MIN_SAMPLE_WORDS:
        raise BookError(f"A amostra tem {words} palavras. Use pelo menos {MIN_SAMPLE_WORDS}, idealmente {GOOD_SAMPLE_WORDS} ou mais.")
    baseline = {"version": 2, "sample_words": words, "samples": names,
                "sentence_variation": sentence_variation(paragraphs), "rates": measure_rates(paragraphs)}
    write_atomic(BASELINE, json.dumps(baseline, indent=2) + "\n")
    print(f"Perfil criado a partir de {words:,} palavras em {BASELINE.relative_to(PROJECT)}.")
    if words < GOOD_SAMPLE_WORDS:
        print(f"Uma amostra de {GOOD_SAMPLE_WORDS:,} palavras ou mais dá uma referência mais confiável.")
    print(f"Travessões na narração: {baseline['rates']['em_dash']} por 1.000 palavras.")
    print("O perfil mede apenas alguns padrões; examine a voz do autor também em contexto.")
    return 0


# ---------------------------------------------------------------- Continuity

COLOR_GROUPS = (
    "âmbar ambar âmbares ambares", "preto preta pretos pretas", "loiro loira loiros loiras",
    "azul azuis", "marrom marrons", "castanho castanha castanhos castanhas", "cobre",
    "dourado dourada dourados douradas", "cinza cinzas", "cinzento cinzenta cinzentos cinzentas",
    "ouro", "verde verdes", "azulado azulada azulados azuladas",
    "avermelhado avermelhada avermelhados avermelhadas", "vermelho vermelha vermelhos vermelhas",
    "violeta violetas", "roxo roxa roxos roxas", "prata", "branco branca brancos brancas",
    "mel", "avelã", "amber", "black", "blond", "blonde", "blue", "brown", "chestnut",
    "copper", "dark", "gold", "golden", "gray grey", "green", "hazel", "red", "silver",
    "violet", "white",
)
COLORS = {form: group.split()[0] for group in COLOR_GROUPS for form in group.split()}
NOT_NAMES = set(
    "sobre depois novamente também sempre outro antes sendo ambos poderia durante cada mesmo cada primeiro "
    "ter aqui apenas última depois como muitos mais muito nunca próximo nada uma vez somente outro talvez "
    "mesmo desde alguns ainda tal que seus então lá estes estes aquela essas aqueles através sob até muito "
    "eram o que quando onde qual enquanto com seria capítulo prólogo prologo epílogo epilogo interlúdio interludio "
    "segunda terça quarta quinta sexta sábado domingo segunda-feira".split()
)


def parse_tables(text):
    tables, section, header = defaultdict(list), None, None
    section_names = {"personagens", "promessas", "segredos", "fatos"}
    unsupported_sections = {"characters", "promises", "secrets", "facts"}
    header_names = {
        "nome": "name",
        "apelidos": "aliases",
        "morre no capítulo": "dies in", "morre no capitulo": "dies in",
        "observações": "notes", "observacoes": "notes",
        "promessa": "promise",
        "palavras-chave": "keywords", "palavras chave": "keywords",
        "introduzida no capítulo": "planted in", "introduzida no capitulo": "planted in",
        "resolvida no capítulo": "pays off in", "resolvida no capitulo": "pays off in",
        "segredo": "secret",
        "personagem": "character",
        "descobre no capítulo": "learns in", "descobre no capitulo": "learns in",
        "sujeito": "subject",
        "atributo": "attribute",
        "valor": "value",
        "desde o capítulo": "since", "desde o capitulo": "since",
    }
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            title = stripped[3:].strip()
            if title.lower() in unsupported_sections:
                raise BookError(f"A seção '{title}' não é aceita no registro de continuidade. Use os títulos em português do modelo.")
            section, header = (title.lower() if title.lower() in section_names else None), None
        elif section and stripped.startswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if header is None:
                for cell in cells:
                    if cell.lower() in header_names.values():
                        raise BookError(f"A coluna '{cell}' não é aceita no registro de continuidade. Use os títulos em português do modelo.")
                header = [header_names.get(cell.lower()) for cell in cells]
            elif not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                row = {key: cell for key, cell in zip(header, cells) if key is not None}
                first = cells[0] if cells else ""
                if first and not first.startswith("["):
                    tables[section].append(row)
        else:
            header = None
    return tables


def split_list(text):
    return [item.strip() for item in (text or "").split(",") if item.strip() and not item.strip().startswith("[")]


def contains(term, text):
    return re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.IGNORECASE)


def edit_distance(first, second):
    previous = list(range(len(second) + 1))
    for row, left in enumerate(first, 1):
        current = [row]
        for column, right in enumerate(second, 1):
            current.append(min(previous[column] + 1, current[-1] + 1, previous[column - 1] + (left != right)))
        previous = current
    return previous[-1]


def check_continuity():
    """Returns (errors, warnings, notes). Uses the ledger as the source of truth."""
    errors, warnings, notes = [], [], []
    if not CHAPTERS.is_dir():
        raise BookError(f"Pasta de capítulos não encontrada em {CHAPTERS}. A continuidade não foi verificada.")
    chapter_paths = book_chapters()
    if not chapter_paths:
        raise BookError("Nenhum capítulo reconhecido. A continuidade não foi verificada.")
    if not LEDGER.is_file():
        return errors, warnings, ["Registro de continuidade não encontrado; a continuidade não foi verificada."]
    tables = parse_tables(read_text(LEDGER))
    chapters = {key: parse_prose(read_text(path)) for key, path in chapter_paths.items()}
    full = {key: "\n".join(item.text for item in value) for key, value in chapters.items()}

    def reference(row, column, owner):
        raw = row.get(column, "")
        if not raw or raw.startswith("["):
            return None
        key = parse_reference(raw)
        if key is None and raw.strip().lower() not in {"-", "—", "–", "none", "n/a", "tbd", "open"}:
            columns = {
                "dies in": "Morre no capítulo",
                "planted in": "Introduzida no capítulo",
                "pays off in": "Resolvida no capítulo",
                "learns in": "Descobre no capítulo",
                "since": "Desde o capítulo",
            }
            errors.append(f"{owner}: não foi possível ler o capítulo '{raw}' em '{columns[column]}'. Use, por exemplo, 'Cap 3'.")
        return key

    known = set()
    for row in tables.get("personagens", []):
        name = row.get("name", "")
        aliases = split_list(row.get("aliases"))
        terms = [name] + aliases
        for term in terms:
            known.update(token.lower() for token in WORD.findall(unicodedata.normalize("NFC", term)))
        death = reference(row, "dies in", name)
        if death is None:
            continue
        for key, paragraphs in chapters.items():
            if key <= death:
                continue
            for paragraph in paragraphs:
                match = next((found for found in (contains(term, paragraph.narration) for term in terms) if found), None)
                if match:
                    line = paragraph.line_at(match.start())
                    warnings.append(f"{label(key)}, linha {line}: {name} aparece após morrer no {label(death)}. É uma lembrança ou retorno ao passado?")
                    break

    for row in tables.get("promessas", []):
        title = row.get("promise", "")
        planted, paid = reference(row, "planted in", title), reference(row, "pays off in", title)
        if planted and paid and paid < planted:
            errors.append(f"A promessa '{title}' é resolvida no {label(paid)} antes de ser introduzida no {label(planted)}.")
        if planted is None:
            warnings.append(f"A promessa '{title}' não tem capítulo de introdução.")
        if paid is None:
            notes.append(f"A promessa '{title}' ainda não tem resolução.")
        keywords = split_list(row.get("keywords"))
        for where, key in (("introduzida", planted), ("resolvida", paid)):
            if key in full and keywords and not any(contains(word, full[key]) for word in keywords):
                warnings.append(f"A promessa '{title}' deveria ser {where} no {label(key)}, mas suas palavras-chave não aparecem nele.")

    for row in tables.get("segredos", []):
        title, person = row.get("secret", ""), row.get("character", "")
        learned = reference(row, "learns in", f"{title} ({person})")
        keywords = split_list(row.get("keywords"))
        if learned is None or not person or not keywords:
            continue
        for key, text in full.items():
            if key >= learned:
                continue
            for sentence in sentences(text):
                if contains(person, sentence) and any(contains(word, sentence) for word in keywords):
                    warnings.append(f"{label(key)}: {person} está relacionado a '{title}' antes de descobrir o segredo no {label(learned)}: {sentence[:90]}")
                    break

    grouped = defaultdict(list)
    for row in tables.get("fatos", []):
        subject, attribute = row.get("subject", ""), row.get("attribute", "")
        since = reference(row, "since", f"{subject} {attribute}") or (0, 0, 0)
        grouped[(subject, attribute.lower())].append((since, row.get("value", "")))
    for (subject, attribute), values in grouped.items():
        values.sort(key=lambda item: item[0])
        for (first, one), (second, two) in zip(values, values[1:]):
            if first == second and one.lower() != two.lower():
                errors.append(f"O atributo '{attribute}' de {subject} tem os valores '{one}' e '{two}' a partir do mesmo ponto da história.")
        noun = {
            "olhos": r"olhos?", "cor dos olhos": r"olhos?",
            "cabelo": r"cabelos?", "eyes": r"eyes?", "eye color": r"eyes?",
            "eye colour": r"eyes?", "hair": r"hair",
        }.get(attribute)
        if not noun:
            continue
        for key, text in full.items():
            current = next((value for since, value in reversed(values) if since <= key), None)
            canon = {COLORS[word.lower()] for word in WORD.findall(current or "") if word.lower() in COLORS}
            if not canon:
                continue
            for sentence in sentences(text):
                if not contains(subject, sentence) or not re.search(rf"\b{noun}\b", sentence, re.IGNORECASE):
                    continue
                stated = {COLORS[word.lower()] for word in WORD.findall(sentence) if word.lower() in COLORS}
                if stated and not stated & canon:
                    warnings.append(f"{label(key)}: o atributo '{attribute}' de {subject} deveria ser '{current}': {sentence[:90]}")

    if known:
        texts = {key: unicodedata.normalize("NFC", text) for key, text in full.items()}
        lower_words = {word for text in texts.values() for word in WORD.findall(text) if word.islower() and len(word) > 1}
        suspects = {}
        for key, text in texts.items():
            for token in re.findall(r"\b[^\W\d_]{4,}\b", text):
                if not token[0].isupper() or not token[1:].islower():
                    continue
                word = token.lower()
                if word in known or word in lower_words or word in NOT_NAMES or word in suspects:
                    continue
                allowed = 2 if len(word) >= 8 else 1
                initial = unicodedata.normalize("NFD", word[0])[0]
                match = next((name for name in sorted(known) if len(name) >= 4
                              and unicodedata.normalize("NFD", name[0])[0] == initial
                              and edit_distance(word, name) <= allowed), None)
                if match:
                    suspects[word] = (token, match, key)
        for token, match, key in suspects.values():
            warnings.append(f"{label(key)}: '{token}' pode ser uma grafia incorreta de '{match.title()}'.")
    return errors, warnings, notes


def render_continuity(errors, warnings, notes):
    out = [f"Continuidade: {len(errors)} problema(s), {len(warnings)} ponto(s) para verificar"]
    out += [f"  PROBLEMA  {item}" for item in errors]
    out += [f"  VERIFICAR {item}" for item in warnings]
    out += [f"  NOTA      {item}" for item in notes]
    if not errors and not warnings and not notes:
        out.append("  Tudo no registro concorda com os capítulos.")
    return "\n".join(out)


def command_continuity(_args):
    errors, warnings, notes = check_continuity()
    print(render_continuity(errors, warnings, notes))
    return 1 if errors else 0


# ---------------------------------------------------------------- Check, doctor, lint


def research_flags():
    found = []
    for key, path in book_chapters().items():
        for number, line in enumerate(read_text(path).splitlines(), 1):
            if FLAG in line:
                found.append(f"{label(key)}, linha {number}")
    return found


def command_check(_args):
    results, notes, baseline = run_audit(
        [], "Nenhum capítulo reconhecido. A auditoria não foi realizada e a continuidade não foi verificada."
    )
    print(render_audit(results, notes, baseline))
    errors, warnings, continuity_notes = check_continuity()
    print("\n" + render_continuity(errors, warnings, continuity_notes))
    flags = research_flags()
    print(f"\nPesquisa: {len(flags)} marcador(es) [PESQUISA NECESSARIA] aberto(s)")
    for item in flags[:10]:
        print(f"  {item}")
    if len(flags) > 10:
        print(f"  e mais {len(flags) - 10}")
    return 1 if errors else 0


OPTIONAL_TOOLS = [
    ("pandoc", "Exportação para Word e EPUB", "https://pandoc.org/installing.html"),
    ("vale", "Verificações de estilo no editor", "https://vale.sh/docs/install"),
    ("harper-cli", "Verificações gramaticais locais", "https://github.com/Automattic/harper"),
    ("epubcheck", "Validação de EPUB antes da publicação", "https://www.w3.org/publishing/epubcheck/"),
]


def command_doctor(_args):
    print(f"Ferramentas do livro (Python {sys.version_info.major}.{sys.version_info.minor})")
    print(f"Projeto: {PROJECT}\n")
    for name, path in (("Capítulos", CHAPTERS), ("Memória do livro", BANK), ("Registro de continuidade", LEDGER), ("Perfil de voz", BASELINE)):
        print(f"  {'ok' if path.exists() else '--':<3} {name}")
    if CHAPTERS.is_dir():
        print(f"\n  {len(book_chapters())} capítulo(s) encontrado(s)")
    print("\nFerramentas opcionais (as demais funções não dependem delas):")
    for command, purpose, url in OPTIONAL_TOOLS:
        if shutil.which(command):
            print(f"  ok  {command}: {purpose}")
        else:
            print(f"  --  {command}: {purpose} ({url})")
    return 0


def command_lint(_args):
    chapters = book_chapters()
    if not chapters:
        raise BookError("Nenhum capítulo encontrado.")
    ran = False
    if shutil.which("vale"):
        ran = True
        print("Vale\n", flush=True)
        config = SCRIPT_DIR.parent / "Vale" / "vale.ini"
        subprocess.run(["vale", f"--config={config}", "--no-exit"] + [str(path) for path in chapters.values()], check=False)
    if shutil.which("harper-cli"):
        ran = True
        print("\nHarper\n", flush=True)
        for path in chapters.values():
            subprocess.run(["harper-cli", "lint", "--no-color", str(path)], check=False)
    if not ran:
        print("Vale e Harper não estão instalados. São opcionais; execute doctor para obter os links.")
    return 0


# ---------------------------------------------------------------- Export


def write_atomic(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        os.replace(temporary, str(path))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def run_combine(strict):
    if os.name == "nt":
        command = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(SCRIPT_DIR / "combine_chapters.ps1")]
        command += ["-Strict"] if strict else []
    else:
        command = ["bash", str(SCRIPT_DIR / "combine_chapters.sh")] + (["--strict"] if strict else [])
    status = subprocess.run(command, check=False).returncode
    if status == 3:
        raise BookError("Há marcadores de pesquisa pendentes. Resolva-os ou use --draft para criar uma cópia de revisão.")
    if status:
        raise BookError("Não foi possível compilar os capítulos. Os arquivos anteriores foram preservados.")


def brief_field(name):
    briefs = [
        BANK / "Essencial" / "resumo_do_projeto.md",
    ]
    brief = next((path for path in briefs if path.is_file()), None)
    if brief is None:
        return None
    match = re.search(rf"^\*\*{name}\*\*:\s*(.+)$", read_text(brief), flags=re.M)
    if not match or match.group(1).strip().startswith("["):
        return None
    return match.group(1).strip()


def build_docx(draft):
    flags = ["--no-open"] + (["--draft"] if draft else [])
    if os.name == "nt":
        command = ["cmd", "/c", str(SCRIPT_DIR / "generate_docx.bat")] + flags
    else:
        command = ["bash", str(SCRIPT_DIR / "generate_docx.sh")] + flags
    status = subprocess.run(command, check=False).returncode
    if status:
        raise BookError("A exportação para Word falhou. O documento anterior foi preservado.")


def build_epub(draft):
    run_combine(strict=not draft)
    target = MANUSCRIPT / ("LIVRO_RASCUNHO.epub" if draft else "LIVRO.epub")
    descriptor, temporary = tempfile.mkstemp(dir=str(MANUSCRIPT), prefix=".book", suffix=".epub")
    os.close(descriptor)
    try:
        title = brief_field("Título") or PROJECT.name
        combined = MANUSCRIPT / "LIVRO_COMPILADO.md"
        command = ["pandoc", str(combined), "-o", temporary, "--from", "markdown", "--to", "epub3",
                   "--toc", "--split-level=1", f"--lua-filter={SCRIPT_DIR / 'page_breaks.lua'}",
                   f"--metadata=title:{title}", f"--metadata=lang:{brief_field('Idioma') or 'pt-BR'}"]
        author = brief_field("Autor")
        if author:
            command.append(f"--metadata=author:{author}")
        for name in ("capa.jpg", "capa.jpeg", "capa.png"):
            if (MANUSCRIPT / name).is_file():
                command.append(f"--epub-cover-image={MANUSCRIPT / name}")
                break
        if subprocess.run(command, check=False).returncode:
            raise BookError("A exportação para EPUB falhou. O arquivo anterior foi preservado.")
        if shutil.which("epubcheck"):
            print("Validando com EPUBCheck...")
            if subprocess.run(["epubcheck", temporary], check=False).returncode:
                raise BookError("O EPUBCheck encontrou erros. O arquivo anterior foi preservado.")
        os.replace(temporary, str(target))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    print(f"EPUB pronto: {target}")


def command_export(args):
    if not shutil.which("pandoc"):
        raise BookError("A exportação requer Pandoc: https://pandoc.org/installing.html. Seus arquivos não foram alterados.")
    MANUSCRIPT.mkdir(exist_ok=True)
    if args.format in {"docx", "all"}:
        build_docx(args.draft)
    if args.format in {"epub", "all"}:
        build_epub(args.draft)
    return 0


# ---------------------------------------------------------------- Main


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = BookArgumentParser(prog="book.py", description=__doc__)
    commands = parser.add_subparsers(dest="command", metavar="COMANDO")
    commands.add_parser("doctor", help="mostrar a configuração").set_defaults(run=command_doctor)
    commands.add_parser("check", help="executar as verificações do livro").set_defaults(run=command_check)
    audit = commands.add_parser("audit", help="examinar padrões de prosa")
    audit.add_argument("chapters", nargs="*", metavar="CAPÍTULO", help="números de capítulo, prólogo ou epílogo (padrão: todos)")
    audit.add_argument("--all", action="store_true", help="mostrar todos os exemplos")
    audit.add_argument("--json", action="store_true", help="exibir JSON para outras ferramentas")
    audit.add_argument("--save", action="store_true", help="salvar em Pesquisa/auditoria_de_prosa.md")
    audit.set_defaults(run=command_audit)
    voice = commands.add_parser("voice", help="criar um perfil da escrita do autor")
    voice.add_argument("files", nargs="+", metavar="ARQUIVO", help="arquivos de texto ou Markdown escritos pelo autor")
    voice.set_defaults(run=command_voice)
    commands.add_parser("continuity", help="verificar o registro de continuidade").set_defaults(run=command_continuity)
    commands.add_parser("lint", help="executar Vale e Harper quando instalados").set_defaults(run=command_lint)
    export = commands.add_parser("export", help="exportar arquivos Word e EPUB")
    export.add_argument("format", nargs="?", choices=["docx", "epub", "all"], default="docx", metavar="FORMATO")
    export.add_argument("--draft", action="store_true", help="permitir pesquisa pendente e criar uma cópia de revisão")
    export.set_defaults(run=command_export)

    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return 0
    try:
        return args.run(args)
    except BookError as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
