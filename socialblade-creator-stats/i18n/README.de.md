# Creator-Daten von SocialBlade für Sponsoring-Checks und KI-Agenten

**18 schreibgeschützte MCP-Werkzeuge für SocialBlade-Noten, Ränge, Tagesverlauf und Spitzen-Daten. Schlüsselfrei per x402 zu $0.01 USDC auf Base oder mit Free-, Pro- und Business-Abo.**

Sprachen: [English](../README.md) | **Deutsch** | [Español](README.es.md) | [Français](README.fr.md) | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

SocialBlade Creator Stats ist ein gehosteter MCP-Server für KI-Agenten in Claude, Cursor, ChatGPT und anderen MCP-Clients. Er liefert öffentliche SocialBlade-Statistiken zu YouTube, TikTok, Instagram und Twitch, darunter Note, Ränge, etwa 15 Tage Tagesverlauf, Zuwächse über 7, 30 und 90 Tage und Spitzen-Daten, dazu Werkzeuge für Snapchat, X, Pinterest, dev.to, Europeana, das Met, NASA, PeerTube und MangaDex. Ein Aufruf kostet $0.01 USDC auf Base per x402 ohne Konto, oder Sie nutzen Free mit 50 Aufrufen/Monat, Pro für $9/Monat mit 1.111 Aufrufen oder Business für $29/Monat mit 3.580 Aufrufen.

## Für wen es gedacht ist

Gedacht für Sponsoring- und Influencer-Marketing-Teams, Agenturen, Analysten im Creator-Business und Entwickler, die KI-Agenten mit belastbaren Creator-Daten verbinden. Ebenso für Teams, die vor einer Kooperation die öffentliche Entwicklung eines Kanals prüfen wollen.

## Was Sie bekommen

- **Kompakte Standardantwort**: get_creator_stats liefert 12 Felder mit Status, Reichweite, 7- und 30-Tage-Zuwachs und Spitzen-Daten, damit der Kontext in Agenten klein bleibt.
- **Vollständige Datensätze auf Wunsch**: fields: ["all"] ergänzt Note, Ränge, Summen und rund 15 Tage Tagesverlauf; limit und include_history=false steuern die Größe.
- **Klare Statuszeilen**: Jeder Creator wird mit ok, not_tracked, blocked oder bad_link plus Begründung zurückgegeben, statt stillschweigend zu fehlen.
- **18 Werkzeuge an einem Endpunkt**: SocialBlade, Instagram, Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube und MangaDex über einen Streamable-HTTP-Endpunkt.
- **Schlüsselfrei oder per Abo**: x402 Pay-per-Call zu $0.01 USDC auf Base ohne Konto oder API-Schlüssel, alternativ Free 50/Monat, Pro $9/1.111 und Business $29/3.580.
- **Harte Grenzen und ehrliche Fehler**: Pro Aufruf gelten feste Obergrenzen (10 Profile, 100 Creator, 50 Datensätze), und Upstream-Fehler werden ausdrücklich gemeldet.

## Typische Anwendungsfälle

- Creator vor einer Sponsoring-Entscheidung prüfen: Note, Ränge, Zuwächse und Spitzen-Daten vergleichen.
- Mehrere TikTok-, YouTube- oder Instagram-Konten pro Kampagne in einem Aufruf gegenüberstellen.
- Bis zu 100 Creator aus SocialBlade-Top-Listen nach Land oder Kategorie abrufen.
- Letzte X-Beiträge, Snapchat-Stories und Pinterest-Profile eines Creators für ein Dossier sammeln.
- Inhaltsrecherche zu dev.to, Europeana, Met, NASA, PeerTube und MangaDex im selben Agenten-Workflow.

## Die 18 Werkzeuge

Der Server umfasst 18 schreibgeschützte Werkzeuge: get_creator_stats und get_top_creators für SocialBlade, get_instagram_videos für Instagram, get_snapchat_profile und get_snapchat_stories für Snapchat, get_x_profile und get_x_post für X, search_pinterest, get_pinterest_pins und get_pinterest_profile für Pinterest, get_devto_latest_articles, get_devto_top_articles und get_devto_top_articles_by_org für dev.to, search_europeana, list_metmuseum_departments, search_nasa_images, search_peertube_videos und search_mangadex_titles. Harte Grenzen: 10 Profile, Links, Abfragen oder Beiträge pro Aufruf, 100 Creator bei get_top_creators und 50 Datensätze, Artikel, Videos oder Titel bei den Recherche-Werkzeugen.

## Preise

Vier Wege zur Nutzung: schlüsselfrei per x402, kostenloser Tarif oder zwei Abos. Alle Preise gelten ohne Einrichtungsgebühr; ein Aufruf zählt unabhängig von der Batch-Größe.

- **x402 Pay-per-Call** ($0.01 USDC): 1 Aufruf, ohne Konto oder API-Schlüssel. Zahlung auf Base per HTTP 402; gilt für alle 18 Werkzeuge.
- **Free** ($0): 50 Aufrufe pro Monat. Kostenloser Einstieg für Tests und kleine Prüfungen.
- **Pro** ($9/Monat): 1.111 Aufrufe pro Monat ($0,0081 pro Aufruf). Für regelmäßige Creator-Prüfungen und Agenten-Workflows.
- **Business** ($29/Monat): 3.580 Aufrufe pro Monat ($0,0081 pro Aufruf). Für höhere Volumen über viele Kampagnen.

## Einrichtung

Der Server spricht Streamable HTTP über einen einzigen Endpunkt. Sie zahlen ohne Konto per x402 oder senden einen MCPize-Schlüssel als Bearer-Token.

1. Endpoint notieren: https://socialblade-creator-stats.mcpize.run/mcp (Streamable HTTP).
2. Variante wählen: ohne Authorization-Header antwortet der Server mit HTTP 402 und dem x402-Preis von $0.01 USDC auf Base; mit Abo einen Schlüssel auf https://mcpize.com/mcp/socialblade-creator-stats holen und Authorization: Bearer YOUR_MCPIZE_KEY senden.
3. Server im MCP-Client eintragen, zum Beispiel in mcp.json mit der Konfiguration unten.
4. Werkzeuge prüfen und aufrufen: tools/list zeigt alle 18 Werkzeuge; tools/call mit get_creator_stats und profiles: ["@mkbhd"] liefert den Standarddatensatz. Mit fields: ["all"], limit und include_history=false steuern Sie Umfang und Kontextgröße.

```json
{
  "mcpServers": {
    "socialblade-creator-stats": {
      "url": "https://socialblade-creator-stats.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

```bash
curl -s https://socialblade-creator-stats.mcpize.run/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_creator_stats","arguments":{"profiles":["@mkbhd"]}}}'
```

## Häufige Fragen

### Wie ruft ein KI-Agent SocialBlade-Creator-Daten ohne API-Schlüssel ab?

Er ruft https://socialblade-creator-stats.mcpize.run/mcp ohne Authorization-Header auf und bezahlt $0.01 USDC auf Base per HTTP 402 (x402). Alternativ sendet er einen Bearer-Schlüssel aus den MCPize-Tarifen Free (50 Aufrufe/Monat), Pro ($9/Monat für 1.111 Aufrufe) oder Business ($29/Monat für 3.580 Aufrufe).

### Wie viel kostet ein x402-Werkzeugaufruf?

Genau $0.01 USDC auf Base für alle 18 Werkzeuge, unabhängig von der Batch-Größe (bis zu 10 Profile, Abfragen oder Links, 50 Datensätze oder 100 Creator in Ranglisten pro Aufruf). Es gibt kein Monatsabo, kein Prepaid-Kreditpaket und keine Kontoregistrierung.

### Wie schlägt sich das im Vergleich zur SocialBlade Business API oder zu HypeAuditor?

Es gibt keine Prepaid-Kreditpakete und keine Jahresverträge: Sie zahlen $0.01 USDC pro Aufruf per x402 oder $9/Monat pauschal für 1.111 Aufrufe. Der Server liefert öffentliche SocialBlade-Kennzahlen, Noten und Wachstums-Spitzen statt privater Zielgruppendemografie.

### Was passiert, wenn ein Creator nicht erfasst ist oder ein Instagram-Verlauf angefragt wird?

Jeder angefragte Creator liefert einen strukturierten Status (ok, not_tracked, blocked oder bad_link) mit einer klaren Begründung. YouTube, TikTok und Twitch enthalten etwa 15 Tage Tagesverlauf (mit fields: ["all"] oder fields: ["history"], gekürzt über limit); der Instagram-Verlauf ist ohne SocialBlade-Anmeldung nicht verfügbar und wird vorab als null gekennzeichnet.

### Welche Quellen kommen neben SocialBlade hinzu und wo liegen deren Grenzen?

Snapchat-Profile und -Stories, X-Profile und -Beiträge, Pinterest-Profile, -Suche und -Pins, die neuesten und beliebtesten dev.to-Artikel, Europeana-Kulturerbe-Datensätze, Met-Abteilungen, NASA Image and Video Library, PeerTube-Videos auf peertube.tv und MangaDex-Titel. Alle Werkzeuge liefern nur öffentliche Daten, begrenzen Ergebnisse pro Aufruf hart und melden Upstream-Fehler ausdrücklich. MangaDex-Zeilen nennen MangaDex als source und verlinken manga_url; der Server ist nicht mit MangaDex verbunden.

## Links

- [Live-Listing auf MCPize](https://mcpize.com/mcp/socialblade-creator-stats)
- [Endpunkt (Streamable HTTP)](https://socialblade-creator-stats.mcpize.run/mcp)
- [GitHub-Repository und Dokumentation](https://github.com/benthepythondev00/apify-web-data-mcp)
- [Bestehende englische Landingpage](https://benthepythondev00.github.io/socialblade-mcp.html)
- [Glama-Connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

SocialBlade Creator Stats wird von benthepythondev betrieben und ist nicht mit SocialBlade oder MangaDex verbunden. Live-Bezug und Schlüssel liegen auf dem [MCPize-Listing](https://mcpize.com/mcp/socialblade-creator-stats).
