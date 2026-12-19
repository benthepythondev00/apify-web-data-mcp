# Datos de creadores de SocialBlade para verificar patrocinios y alimentar agentes de IA

**18 herramientas MCP de solo lectura con notas, posiciones, historial diario y fechas de picos de SocialBlade. Sin clave con x402 a $0.01 USDC en Base o con planes Free, Pro y Business.**

Idiomas: [English](../README.md) | [Deutsch](README.de.md) | **Español** | [Français](README.fr.md) | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | [한국어](README.ko.md)

SocialBlade Creator Stats es un servidor MCP alojado para agentes de IA en Claude, Cursor, ChatGPT y otros clientes MCP. Devuelve estadísticas públicas de SocialBlade para YouTube, TikTok, Instagram y Twitch, como nota, posiciones, unos 15 días de historial diario, ganancias de 7, 30 y 90 días y fechas de picos, además de herramientas para Snapchat, X, Pinterest, dev.to, Europeana, el Met, NASA, PeerTube y MangaDex. Cada llamada cuesta $0.01 USDC en Base por x402 sin cuenta, o puedes usar Free con 50 llamadas/mes, Pro por $9/mes con 1.111 llamadas o Business por $29/mes con 3.580 llamadas.

## Para quién es

Pensado para equipos de patrocinios y marketing de influencers, agencias, analistas de la economía de creadores y desarrolladores que conectan agentes de IA con datos fiables de creadores. También para equipos que quieren revisar la evolución pública de un canal antes de cerrar una colaboración.

## Qué incluye

- **Respuesta compacta por defecto**: get_creator_stats devuelve 12 campos con estado, audiencia, ganancias de 7 y 30 días y fechas de picos para mantener pequeño el contexto del agente.
- **Registros completos cuando los necesitas**: fields: ["all"] añade nota, posiciones, totales y unos 15 días de historial diario; limit e include_history=false controlan el tamaño.
- **Filas de estado claras**: Cada creador vuelve con ok, not_tracked, blocked o bad_link y un motivo, en lugar de desaparecer en silencio.
- **18 herramientas en un endpoint**: SocialBlade, Instagram, Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube y MangaDex mediante un único endpoint Streamable HTTP.
- **Sin clave o con suscripción**: Pago por llamada x402 a $0.01 USDC en Base sin cuenta ni clave de API, o Free 50/mes, Pro $9/1.111 y Business $29/3.580.
- **Límites estrictos y errores explícitos**: Cada llamada tiene topes fijos (10 perfiles, 100 creadores, 50 registros) y los fallos de la fuente se informan de forma explícita.

## Casos de uso habituales

- Verificar a un creador antes de un patrocinio: compara nota, posiciones, ganancias y fechas de picos.
- Enfrentar varias cuentas de TikTok, YouTube o Instagram de una campaña en una sola llamada.
- Obtener hasta 100 creadores de las listas principales de SocialBlade por país o categoría.
- Reunir las últimas publicaciones de X, historias de Snapchat y perfiles de Pinterest de un creador para un dosier.
- Investigar contenido en dev.to, Europeana, Met, NASA, PeerTube y MangaDex dentro del mismo flujo del agente.

## Las 18 herramientas

El servidor incluye 18 herramientas de solo lectura: get_creator_stats y get_top_creators para SocialBlade, get_instagram_videos para Instagram, get_snapchat_profile y get_snapchat_stories para Snapchat, get_x_profile y get_x_post para X, search_pinterest, get_pinterest_pins y get_pinterest_profile para Pinterest, get_devto_latest_articles, get_devto_top_articles y get_devto_top_articles_by_org para dev.to, search_europeana, list_metmuseum_departments, search_nasa_images, search_peertube_videos y search_mangadex_titles. Límites estrictos: 10 perfiles, enlaces, consultas o publicaciones por llamada, 100 creadores en get_top_creators y 50 registros, artículos, vídeos o títulos en las herramientas de investigación.

## Precios

Cuatro formas de usarlo: sin clave por x402, plan gratuito o dos suscripciones. No hay coste de configuración y una llamada cuenta igual sea cual sea el tamaño del lote.

- **x402 pago por llamada** ($0.01 USDC): 1 llamada, sin cuenta ni clave de API. Pago en Base mediante HTTP 402; válido para las 18 herramientas.
- **Free** ($0): 50 llamadas por mes. Entrada gratuita para pruebas y revisiones pequeñas.
- **Pro** ($9/mes): 1.111 llamadas por mes ($0.0081 por llamada). Para revisiones habituales de creadores y flujos con agentes.
- **Business** ($29/mes): 3.580 llamadas por mes ($0.0081 por llamada). Para mayor volumen en muchas campañas.

## Instalación

El servidor habla Streamable HTTP en un único endpoint. Puedes pagar sin cuenta con x402 o enviar una clave de MCPize como token Bearer.

1. Anota el endpoint: https://socialblade-creator-stats.mcpize.run/mcp (Streamable HTTP).
2. Elige la modalidad: sin cabecera Authorization el servidor responde HTTP 402 con el precio x402 de $0.01 USDC en Base; con suscripción consigue una clave en https://mcpize.com/mcp/socialblade-creator-stats y envía Authorization: Bearer YOUR_MCPIZE_KEY.
3. Registra el servidor en tu cliente MCP, por ejemplo en mcp.json con la configuración de abajo.
4. Revisa y llama herramientas: tools/list muestra las 18 herramientas; tools/call con get_creator_stats y profiles: ["@mkbhd"] devuelve el registro estándar. Con fields: ["all"], limit e include_history=false controlas el alcance y el tamaño del contexto.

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

## Preguntas frecuentes

### ¿Cómo obtiene un agente de IA estadísticas de creadores de SocialBlade sin clave de API?

Llama a https://socialblade-creator-stats.mcpize.run/mcp sin cabecera Authorization y paga $0.01 USDC en Base mediante HTTP 402 (x402). Como alternativa, envía una clave Bearer de los planes de MCPize: Free (50 llamadas/mes), Pro ($9/mes por 1.111 llamadas) o Business ($29/mes por 3.580 llamadas).

### ¿Cuánto cuesta cada llamada a una herramienta por x402?

Exactamente $0.01 USDC en Base para las 18 herramientas, sea cual sea el tamaño del lote (hasta 10 perfiles, consultas o enlaces, 50 registros o 100 creadores en listas por llamada). No hay suscripción mensual, paquete de créditos prepago ni registro de cuenta.

### ¿Cómo se compara con la SocialBlade Business API o con HypeAuditor?

No hay paquetes de créditos prepago ni contratos anuales: pagas $0.01 USDC por llamada vía x402 o $9/mes fijos por 1.111 llamadas. El servidor devuelve métricas públicas de SocialBlade, notas y fechas de picos de crecimiento en lugar de demografía privada de audiencia.

### ¿Qué ocurre si un creador no aparece o si se pide el historial de Instagram?

Cada creador solicitado devuelve un estado estructurado (ok, not_tracked, blocked o bad_link) con un motivo claro. YouTube, TikTok y Twitch incluyen unos 15 días de historial diario (con fields: ["all"] o fields: ["history"], recortado con limit); el historial diario de Instagram no está disponible sin iniciar sesión en SocialBlade y se devuelve como null desde el principio.

### ¿Qué otras fuentes se cubren y cuáles son sus límites?

Perfiles e historias de Snapchat, perfiles y publicaciones de X, perfiles, búsqueda y pines de Pinterest, artículos recientes y populares de dev.to, registros de patrimonio cultural de Europeana, departamentos del Met, NASA Image and Video Library, vídeos de PeerTube en peertube.tv y títulos de MangaDex. Todas las herramientas devuelven solo datos públicos, aplican límites estrictos por llamada y notifican errores explícitos cuando falla la fuente. Las filas de MangaDex citan a MangaDex como source y enlazan manga_url; el servidor no está afiliado ni respaldado por MangaDex.

## Enlaces

- [Listado en vivo en MCPize](https://mcpize.com/mcp/socialblade-creator-stats)
- [Endpoint (Streamable HTTP)](https://socialblade-creator-stats.mcpize.run/mcp)
- [Repositorio y documentación en GitHub](https://github.com/benthepythondev00/apify-web-data-mcp)
- [Página de aterrizaje actual en inglés](https://benthepythondev00.github.io/socialblade-mcp.html)
- [Conector de Glama](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

SocialBlade Creator Stats lo opera benthepythondev y no está afiliado a SocialBlade ni a MangaDex. El acceso en vivo y las claves están en el [listado de MCPize](https://mcpize.com/mcp/socialblade-creator-stats).
