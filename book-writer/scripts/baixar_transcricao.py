import argparse
import json
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import urlopen


class FormatadorEmPortugues(argparse.HelpFormatter):
    def start_section(self, heading):
        names = {"positional arguments": "argumentos posicionais", "options": "opções", "optional arguments": "opções"}
        super().start_section(names.get(heading, heading))

    def _format_usage(self, usage, actions, groups, prefix):
        return super()._format_usage(usage, actions, groups, "Uso: " if prefix is None else prefix)


class ArgumentosEmPortugues(argparse.ArgumentParser):
    def error(self, message):
        message = message.replace("the following arguments are required:", "os seguintes argumentos são obrigatórios:")
        message = message.replace("unrecognized arguments:", "argumentos não reconhecidos:")
        message = re.sub(r"^argument ([^:]+): ", r"argumento \1: ", message)
        self.print_usage(sys.stderr)
        self.exit(2, f"{self.prog}: erro: {message}\n")


def extrair_id_do_video(url):
    partes = urlsplit(url)
    host = partes.hostname
    caminhos = partes.path.strip("/").split("/")

    video_id = None
    if partes.scheme in ("http", "https"):
        if host in ("youtu.be", "www.youtu.be") and len(caminhos) == 1:
            video_id = caminhos[0]
        elif host in ("youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com"):
            if partes.path == "/watch":
                video_id = parse_qs(partes.query).get("v", [None])[0]
            elif len(caminhos) == 2 and caminhos[0] in ("shorts", "live", "embed"):
                video_id = caminhos[1]

    if not video_id or not re.fullmatch(r"[a-zA-Z0-9_-]{11}", video_id):
        raise argparse.ArgumentTypeError("Informe uma URL válida de vídeo do YouTube.")
    return video_id


def obter_metadados(video_id):
    parametros = urlencode({
        "url": f"https://www.youtube.com/watch?v={video_id}",
        "format": "json",
    })
    with urlopen(f"https://www.youtube.com/oembed?{parametros}", timeout=30) as resposta:
        dados = json.load(resposta)
    if not isinstance(dados, dict):
        raise ValueError("O YouTube retornou metadados inválidos.")
    canal = dados.get("author_name")
    titulo = dados.get("title")
    if not isinstance(canal, str) or not canal.strip() or not isinstance(titulo, str) or not titulo.strip():
        raise ValueError("O YouTube não informou o nome do canal e o título do vídeo.")
    return canal.strip(), titulo.strip()


def nome_do_arquivo(canal, titulo):
    def limpar(texto):
        return re.sub(r'[<>:"/\\|?*\x00-\x1f]', "-", texto).strip(" .")

    canal, titulo = limpar(canal), limpar(titulo)
    if not canal or not titulo:
        raise ValueError("O nome do canal ou o título não pode ser usado como nome de arquivo.")
    if len(canal.encode("utf-8")) + len(titulo.encode("utf-8")) > 247:
        limite_canal = max(124, 247 - len(titulo.encode("utf-8")))
        canal = canal.encode("utf-8")[:limite_canal].decode("utf-8", errors="ignore").rstrip(" .")
        limite_titulo = 247 - len(canal.encode("utf-8"))
        titulo = titulo.encode("utf-8")[:limite_titulo].decode("utf-8", errors="ignore").rstrip(" .")
    nome = f"{canal} - {titulo}"
    if re.match(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)", nome, re.IGNORECASE):
        nome = "_" + nome
    return f"{nome}.txt"


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = ArgumentosEmPortugues(description="Baixa a transcrição de um vídeo do YouTube.",
                                  formatter_class=FormatadorEmPortugues, add_help=False)
    parser.add_argument("-h", "--help", action="help", help="mostrar esta ajuda e sair")
    parser.add_argument("url", type=extrair_id_do_video, help="URL do vídeo")
    args = parser.parse_args()

    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ModuleNotFoundError as erro:
        if erro.name != "youtube_transcript_api":
            parser.exit(1, f"Não foi possível carregar a dependência '{erro.name}'. Reinstale youtube-transcript-api.\n")
        parser.exit(1, "Instale a dependência com: python -m pip install youtube-transcript-api\n")

    api = YouTubeTranscriptApi()
    if not callable(getattr(api, "fetch", None)):
        parser.exit(1, "Atualize a dependência com: python -m pip install --upgrade youtube-transcript-api\n")

    try:
        from youtube_transcript_api import (NoTranscriptFound, RequestBlocked, TranscriptsDisabled,
                                            VideoUnavailable, YouTubeTranscriptApiException)
        from requests.exceptions import RequestException
    except ImportError:
        parser.exit(1, "Não foi possível carregar as dependências. Atualize com: python -m pip install --upgrade youtube-transcript-api\n")

    try:
        canal, titulo = obter_metadados(args.url)
        nome = nome_do_arquivo(canal, titulo)
    except HTTPError as erro:
        parser.exit(1, f"Não foi possível obter os metadados do vídeo (HTTP {erro.code}).\n")
    except (URLError, TimeoutError) as erro:
        parser.exit(1, f"Não foi possível obter os metadados. Verifique a conexão. Detalhes: {erro}\n")
    except (json.JSONDecodeError, UnicodeDecodeError):
        parser.exit(1, "O YouTube retornou metadados inválidos.\n")
    except ValueError as erro:
        parser.exit(1, f"{erro}\n")

    try:
        transcricao = api.fetch(args.url, languages=["pt", "pt-BR"])
    except NoTranscriptFound:
        parser.exit(1, "Não foram encontradas legendas em português para este vídeo.\n")
    except TranscriptsDisabled:
        parser.exit(1, "As legendas estão desativadas para este vídeo.\n")
    except VideoUnavailable:
        parser.exit(1, "O vídeo está indisponível.\n")
    except RequestBlocked:
        parser.exit(1, "O YouTube bloqueou a solicitação de legendas.\n")
    except YouTubeTranscriptApiException as erro:
        parser.exit(1, f"Não foi possível obter as legendas ({type(erro).__name__}). Detalhes: {erro}\n")
    except RequestException as erro:
        parser.exit(1, f"Não foi possível obter as legendas. Verifique a conexão. Detalhes: {erro}\n")

    destino = Path("Pesquisa") / "Transcricoes" / nome
    try:
        destino.parent.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        parser.exit(1, f"Sem permissão para criar a pasta {destino.parent}.\n")
    except OSError as erro:
        parser.exit(1, f"Não foi possível criar a pasta {destino.parent}. Detalhes: {erro}\n")
    try:
        with destino.open("x", encoding="utf-8") as arquivo:
            for trecho in transcricao:
                arquivo.write(trecho.text + "\n")
    except FileExistsError:
        parser.exit(1, f"O destino {destino} já existe e não foi sobrescrito.\n")
    except PermissionError:
        parser.exit(1, f"Sem permissão para salvar a transcrição em {destino}.\n")
    except OSError as erro:
        parser.exit(1, f"Não foi possível salvar a transcrição em {destino}. O arquivo pode estar incompleto. Detalhes: {erro}\n")

    print(f"Transcrição salva em {destino}")


if __name__ == "__main__":
    main()
