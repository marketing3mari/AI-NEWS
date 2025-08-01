import feedparser
import xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime

# Lista com os links dos feeds RSS que você quer combinar
feeds = [
    "https://www.canalrural.com.br/feed/",
    "https://newspulpaper.com/feed/",
    "https://revistaoe.info/feed/",
    "https://www.brasilmineral.com.br/rss.xml",
    "https://g1.globo.com/rss/g1/",
    "https://amanha.com.br/noticias?format=feed&type=rss",
    "https://globorural.globo.com/rss/globorural",
    "https://www.infomoney.com.br/feed/",
    "https://www.nsctotal.com.br/feed",
    "https://www.terra.com.br/rss.xml",
    "https://www.cimm.com.br/portal/noticia/rss",
    "https://petrosolgas.com.br/feed/",
    "https://exame.com/feed",
    "https://agenciabrasil.ebc.com.br/rss.xml",
    "https://petronoticias.com.br/feed/",
    "https://diariodocomercio.com.br/api/feeds/rss.xml",
]

# Função para coletar e combinar os feeds
def combinar_feeds(feed_urls):
    itens_combinados = []
    for url in feed_urls:
        print(f"Processando o feed: {url}")
        feed = feedparser.parse(url)
        for entry in feed.entries:
            pub_date_raw = (
                getattr(entry, "published", None)
                or getattr(entry, "updated", None)
            )
            if pub_date_raw:
                try:
                    pub_date_dt = parsedate_to_datetime(pub_date_raw)
                except Exception:
                    pub_date_dt = datetime.min
            else:
                pub_date_dt = datetime.min
                pub_date_raw = "Sem data"

            item = {
                "title": getattr(entry, "title", "Sem t\u00edtulo"),
                "link": getattr(entry, "link", ""),
                "description": getattr(entry, "description", getattr(entry, "summary", "")),
                "pubDate": pub_date_raw,
                "_sort_date": pub_date_dt,
            }
            itens_combinados.append(item)

    itens_combinados.sort(key=lambda x: x["_sort_date"], reverse=True)
    for item in itens_combinados:
        item.pop("_sort_date", None)
    return itens_combinados

# Função para criar um novo feed RSS
def criar_rss(itens, nome_arquivo="feed_combinado.xml"):
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")

    ET.SubElement(channel, "title").text = "Feed Combinado"
    ET.SubElement(channel, "link").text = "https://marketing3mari.github.io/meu-feed-rss/"
    ET.SubElement(channel, "description").text = "Feed RSS combinado de várias fontes"

    for item in itens:
        item_element = ET.SubElement(channel, "item")
        ET.SubElement(item_element, "title").text = item["title"]
        ET.SubElement(item_element, "link").text = item["link"]
        ET.SubElement(item_element, "description").text = item["description"]
        ET.SubElement(item_element, "pubDate").text = item["pubDate"]

    # Salva o arquivo
    tree = ET.ElementTree(rss)
    tree.write(nome_arquivo, encoding="utf-8", xml_declaration=True)
    print(f"Feed combinado salvo em {nome_arquivo}")

# Executa o script
if __name__ == "__main__":
    itens = combinar_feeds(feeds)
    criar_rss(itens)
