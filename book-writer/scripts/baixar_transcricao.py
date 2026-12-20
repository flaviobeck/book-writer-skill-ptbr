import argparse
import json
import re
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import urlopen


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
    parser = argparse.ArgumentParser(description="Baixa a transcrição de um vídeo do YouTube.")
    parser.add_argument("url", type=extrair_id_do_video, help="URL do vídeo")
    args = parser.parse_args()

    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ModuleNotFoundError as erro:
        if erro.name != "youtube_transcript_api":
            raise
        parser.exit(1, "Instale a dependência com: python -m pip install youtube-transcript-api\n")

    api = YouTubeTranscriptApi()
    if not callable(getattr(api, "fetch", None)):
        parser.exit(1, "Atualize a dependência com: python -m pip install --upgrade youtube-transcript-api\n")

    canal, titulo = obter_metadados(args.url)
    nome = nome_do_arquivo(canal, titulo)
    transcricao = api.fetch(args.url, languages=["pt", "pt-BR"])
    destino = Path("Research") / "transcriptions" / nome
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("x", encoding="utf-8") as arquivo:
        for trecho in transcricao:
            arquivo.write(trecho.text + "\n")

    print(f"Transcrição salva em {destino}")


if __name__ == "__main__":
    main()
