import feedparser
import xml.etree.ElementTree as ET

# Lista de feeds RSS em português sobre Inteligência Artificial
# Utilize feeds de sites de tecnologia que abordem IA. Outros feeds podem ser
# adicionados conforme necessário.
feeds = [
    "https://tilt.uol.com.br/feed/",
    "https://www.cnnbrasil.com.br/tudo-sobre/inteligencia-artificial/feed/",
    "https://www.tecmundo.com.br/inteligencia-artificial/rss",
    "https://olhardigital.com.br/inteligencia-artificial/feed/",
]

# Palavras-chave para filtrar apenas notícias relacionadas a IA
KEYWORDS = [
    "inteligência artificial",
    "inteligencia artificial",
    "ia",
    "machine learning",
    "aprendizado de máquina",
    "aprendizado de maquina",
]

# Função para coletar e combinar os feeds
def combinar_feeds(feed_urls):
    """Coleta os feeds e retorna apenas itens relacionados a IA."""
    itens_combinados = []
    for url in feed_urls:
        print(f"Processando o feed: {url}")
        feed = feedparser.parse(url)
        for entry in feed.entries:
            titulo = entry.title
            descricao = getattr(entry, "description", "")
            texto = f"{titulo} {descricao}".lower()
            if not any(palavra in texto for palavra in KEYWORDS):
                continue
            item = {
                "title": titulo,
                "link": entry.link,
                "description": descricao,
                "pubDate": getattr(entry, "published", "Sem data"),
            }
            itens_combinados.append(item)
    return itens_combinados

# Função para criar um novo feed RSS
def criar_rss(itens, nome_arquivo="feed_ai.xml"):
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")

    ET.SubElement(channel, "title").text = "Notícias sobre Inteligência Artificial"
    ET.SubElement(channel, "link").text = "https://marketing3mari.github.io/meu-feed-rss/"
    ET.SubElement(channel, "description").text = "Feed RSS em português dedicado à IA"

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
