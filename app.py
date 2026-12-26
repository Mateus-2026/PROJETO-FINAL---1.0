from email.utils import parsedate_to_datetime # Transforma datas em arquivos manipulaveis
from urllib.error import URLError # Identifica o erro em relação com a conexão com a internet
from urllib.parse import urlparse # valida se a URL é segura
from urllib.request import Request, urlopen # Faz a requisição para acessar o feed de notícias
import xml.etree.ElementTree as ET # Importa um leitor de arquivos XML

from flask import Flask, render_template # Importa o flask e uma função para renderizar o HTML

app = Flask(__name__)

NEWS_FEED_URL = "https://www.theguardian.com/environment/climate-crisis/rss" # URL do feed de notícias The Guardian


def parse_news_feed(xml_data: bytes) -> list[dict[str, str]]:  # Seleciona as notícias do feed e retorna uma lista de dicionários com título, URL e data
    root = ET.fromstring(xml_data)
    channel = root.find("channel")
    if channel is None:
        return []

    articles = []
    for item in channel.findall("item"):
        title = item.findtext("title", default="").strip()
        link = item.findtext("link", default="").strip()
        parsed_link = urlparse(link)
        if not title or parsed_link.scheme not in {"http", "https"} or not parsed_link.netloc:
            continue

        published = item.findtext("pubDate", default="").strip()
        try:
            date_label = parsedate_to_datetime(published).strftime("%d/%m/%Y")
        except (TypeError, ValueError):
            date_label = "Data indisponível"

        articles.append({"title": title, "url": link, "date": date_label})
        if len(articles) == 4:
            break
    return articles


def load_news() -> tuple[list[dict[str, str]], str | None]: # É a ponte entre o feed de notícias e a página de notícias, garantindo que o site nao quebre caso o feed esteja indisponível
    news = []
    feed_request = Request(NEWS_FEED_URL, headers={"User-Agent": "TerraEmFoco/1.0"})
    try:
        with urlopen(feed_request, timeout=6) as response: # Garante que o site não fique carregando infinitamente
            news = parse_news_feed(response.read()) # Filtra as notícias do feed e retorna uma lista de dicionários com título, URL e data
    except (URLError, ET.ParseError, TimeoutError) as error: # Exibe uma mensagem de erro mais amigavel caso o feed de notícias esteja indisponível
        app.logger.warning("Não foi possível carregar o feed de notícias: %s", error) # Exibe o erro exato no console
        return news, "Não foi possível carregar as notícias agora. Tente novamente mais tarde."
    return news, None # Retorna a lista


@app.get("/") # Rota para a página inicial do site
def home():
    return render_template("index.html", active_tab="inicio")


@app.get("/clima") # Rota para a página de clima do site
def climate():
    return render_template("clima.html", active_tab="clima")


@app.get("/aquecimento-global") # Rota para a página de aquecimento global do site
def global_warming():
    return render_template("impactos.html", active_tab="impactos")


@app.get("/desmatamento") # Rota para a página de desmatamento do site
def deforestation():
    return render_template("florestas.html", active_tab="florestas")


@app.get("/noticias") # Rota para a página de notícias do site
def news_page():
    news, news_error = load_news()
    return render_template(
        "noticias.html",
        active_tab="noticias",
        news=news,
        news_error=news_error,
    )


if __name__ == "__main__": # O arquivo só será executado se for chamado diretamente
    app.run(debug=True) # Inicia o servidor local do Flask em modo de depuração
