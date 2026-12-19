# Données de créateurs SocialBlade pour vérifier les sponsors et nourrir les agents d'IA

**18 outils MCP en lecture seule pour les notes, classements, historiques quotidiens et dates de pics SocialBlade. Sans clé via x402 à $0.01 USDC sur Base, ou avec les offres Free, Pro et Business.**

Langues: [English](../README.md) | [Deutsch](README.de.md) | [Español](README.es.md) | **Français** | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

SocialBlade Creator Stats est un serveur MCP hébergé pour agents d'IA dans Claude, Cursor, ChatGPT et d'autres clients MCP. Il renvoie des statistiques publiques SocialBlade pour YouTube, TikTok, Instagram et Twitch : note, classements, environ 15 jours d'historique quotidien, gains sur 7, 30 et 90 jours et dates de pics, plus des outils pour Snapchat, X, Pinterest, dev.to, Europeana, le Met, NASA, PeerTube et MangaDex. Chaque appel coûte $0.01 USDC sur Base via x402 sans compte, ou vous utilisez Free avec 50 appels/mois, Pro à $9/mois pour 1 111 appels ou Business à $29/mois pour 3 580 appels.

## Pour qui

Conçu pour les équipes sponsoring et marketing d'influence, les agences, les analystes de l'économie des créateurs et les développeurs qui connectent des agents d'IA à des données de créateurs fiables. Utile aussi aux équipes qui veulent vérifier l'évolution publique d'une chaîne avant un partenariat.

## Ce que vous obtenez

- **Réponse compacte par défaut**: get_creator_stats renvoie 12 champs avec statut, audience, gains sur 7 et 30 jours et dates de pics pour garder le contexte de l'agent léger.
- **Enregistrements complets à la demande**: fields: ["all"] ajoute note, classements, totaux et environ 15 jours d'historique quotidien ; limit et include_history=false maîtrisent la taille.
- **Lignes de statut claires**: Chaque créateur revient avec ok, not_tracked, blocked ou bad_link et un motif, au lieu de disparaître sans bruit.
- **18 outils sur un seul endpoint**: SocialBlade, Instagram, Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube et MangaDex via un endpoint Streamable HTTP unique.
- **Sans clé ou par abonnement**: Paiement à l'appel x402 à $0.01 USDC sur Base sans compte ni clé d'API, ou Free 50/mois, Pro $9/1 111 et Business $29/3 580.
- **Plafonds stricts et erreurs explicites**: Chaque appel applique des plafonds fixes (10 profils, 100 créateurs, 50 enregistrements) et signale clairement les erreurs de source.

## Cas d'usage courants

- Vérifier un créateur avant un sponsoring : comparer note, classements, gains et dates de pics.
- Comparer plusieurs comptes TikTok, YouTube ou Instagram d'une campagne en un seul appel.
- Récupérer jusqu'à 100 créateurs des classements SocialBlade par pays ou catégorie.
- Rassembler les dernières publications X, stories Snapchat et profils Pinterest d'un créateur dans un dossier.
- Rechercher du contenu sur dev.to, Europeana, Met, NASA, PeerTube et MangaDex dans le même flux d'agent.

## Les 18 outils

Le serveur regroupe 18 outils en lecture seule : get_creator_stats et get_top_creators pour SocialBlade, get_instagram_videos pour Instagram, get_snapchat_profile et get_snapchat_stories pour Snapchat, get_x_profile et get_x_post pour X, search_pinterest, get_pinterest_pins et get_pinterest_profile pour Pinterest, get_devto_latest_articles, get_devto_top_articles et get_devto_top_articles_by_org pour dev.to, search_europeana, list_metmuseum_departments, search_nasa_images, search_peertube_videos et search_mangadex_titles. Plafonds stricts : 10 profils, liens, requêtes ou publications par appel, 100 créateurs pour get_top_creators et 50 enregistrements, articles, vidéos ou titres pour les outils de recherche.

## Tarifs

Quatre façons de l'utiliser : sans clé via x402, offre gratuite ou deux abonnements. Aucun frais d'installation et un appel compte pareil quelle que soit la taille du lot.

- **x402 paiement à l'appel** ($0.01 USDC): 1 appel, sans compte ni clé d'API. Paiement sur Base via HTTP 402 ; valable pour les 18 outils.
- **Free** ($0): 50 appels par mois. Entrée gratuite pour les tests et les petites vérifications.
- **Pro** ($9/mois): 1 111 appels par mois ($0.0081 par appel). Pour les vérifications régulières de créateurs et les flux d'agents.
- **Business** ($29/mois): 3 580 appels par mois ($0.0081 par appel). Pour les volumes plus élevés sur plusieurs campagnes.

## Installation

Le serveur parle Streamable HTTP sur un endpoint unique. Vous payez sans compte via x402 ou envoyez une clé MCPize comme jeton Bearer.

1. Notez l'endpoint : https://socialblade-creator-stats.mcpize.run/mcp (Streamable HTTP).
2. Choisissez le mode : sans en-tête Authorization le serveur répond HTTP 402 avec le prix x402 de $0.01 USDC sur Base ; avec abonnement, prenez une clé sur https://mcpize.com/mcp/socialblade-creator-stats et envoyez Authorization: Bearer YOUR_MCPIZE_KEY.
3. Déclarez le serveur dans votre client MCP, par exemple dans mcp.json avec la configuration ci-dessous.
4. Vérifiez et appelez les outils : tools/list montre les 18 outils ; tools/call avec get_creator_stats et profiles: ["@mkbhd"] renvoie l'enregistrement standard. Avec fields: ["all"], limit et include_history=false, vous réglez la portée et la taille du contexte.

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

## FAQ

### Comment un agent d'IA récupère-t-il les statistiques de créateurs SocialBlade sans clé d'API ?

Il appelle https://socialblade-creator-stats.mcpize.run/mcp sans en-tête Authorization et paie $0.01 USDC sur Base via HTTP 402 (x402). Sinon, il envoie une clé Bearer des offres MCPize : Free (50 appels/mois), Pro ($9/mois pour 1 111 appels) ou Business ($29/mois pour 3 580 appels).

### Combien coûte chaque appel d'outil en x402 ?

Exactement $0.01 USDC sur Base pour les 18 outils, quelle que soit la taille du lot (jusqu'à 10 profils, requêtes ou liens, 50 enregistrements ou 100 créateurs dans les classements par appel). Sans abonnement mensuel, sans pack de crédits prépayé et sans création de compte.

### Quel est l'écart avec la SocialBlade Business API ou HypeAuditor ?

Pas de packs de crédits prépayés ni de contrats annuels : vous payez $0.01 USDC par appel via x402 ou $9/mois tout compris pour 1 111 appels. Le serveur renvoie des métriques publiques SocialBlade, des notes et des dates de pics de croissance plutôt que des données démographiques privées d'audience.

### Que se passe-t-il si un créateur n'est pas suivi ou si l'historique Instagram est demandé ?

Chaque créateur demandé renvoie un statut structuré (ok, not_tracked, blocked ou bad_link) avec un motif clair. YouTube, TikTok et Twitch incluent environ 15 jours d'historique quotidien (avec fields: ["all"] ou fields: ["history"], tronqué par limit) ; l'historique quotidien Instagram est indisponible sans connexion SocialBlade et revient à null, signalé dès le départ.

### Quelles autres sources sont couvertes et quelles en sont les limites ?

Profils et stories Snapchat, profils et publications X, profils, recherche et épingles Pinterest, derniers articles et articles populaires dev.to, notices de patrimoine culturel Europeana, départements du Met, NASA Image and Video Library, vidéos PeerTube sur peertube.tv et titres MangaDex. Tous les outils ne renvoient que des données publiques, appliquent des plafonds stricts par appel et signalent explicitement les erreurs de source. Les lignes MangaDex citent MangaDex comme source et relient manga_url ; le serveur n'est ni affilié ni approuvé par MangaDex.

## Liens

- [Annonce en direct sur MCPize](https://mcpize.com/mcp/socialblade-creator-stats)
- [Endpoint (Streamable HTTP)](https://socialblade-creator-stats.mcpize.run/mcp)
- [Dépôt et documentation GitHub](https://github.com/benthepythondev00/apify-web-data-mcp)
- [Page d'atterrissage anglaise actuelle](https://benthepythondev00.github.io/socialblade-mcp.html)
- [Connecteur Glama](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

SocialBlade Creator Stats est exploité par benthepythondev et n'est affilié ni à SocialBlade ni à MangaDex. L'accès en direct et les clés se trouvent sur [l'annonce MCPize](https://mcpize.com/mcp/socialblade-creator-stats).
