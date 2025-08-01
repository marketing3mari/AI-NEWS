# AI-NEWS

Este repositório gera um feed RSS em português com notícias sobre Inteligência Artificial. O script combina diversos feeds de tecnologia e filtra apenas as publicações relacionadas a IA.

## Como usar

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute o script:
   ```bash
   python script_gerador_de_rss.py
   ```
3. O resultado será salvo em `feed_ai.xml`.

O fluxo de trabalho em `.github/workflows/rss_feed.yml` executa esse processo diariamente e atualiza o arquivo automaticamente.
