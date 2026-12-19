# Dados de criadores do SocialBlade para verificar patrocínios e alimentar agentes de IA

**18 ferramentas MCP somente leitura com notas, rankings, histórico diário e datas de picos do SocialBlade. Sem chave via x402 a $0.01 USDC na Base ou com planos Free, Pro e Business.**

Idiomas: [English](../README.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | **Português (Brasil)** | [日本語](README.ja.md) | [한국어](README.ko.md)

O SocialBlade Creator Stats é um servidor MCP hospedado para agentes de IA no Claude, Cursor, ChatGPT e outros clientes MCP. Ele retorna estatísticas públicas do SocialBlade para YouTube, TikTok, Instagram e Twitch, como nota, rankings, cerca de 15 dias de histórico diário, ganhos de 7, 30 e 90 dias e datas de picos, além de ferramentas para Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube e MangaDex. Cada chamada custa $0.01 USDC na Base via x402 sem conta, ou você usa Free com 50 chamadas/mês, Pro por $9/mês com 1.111 chamadas ou Business por $29/mês com 3.580 chamadas.

## Para quem é

Feito para equipes de patrocínio e marketing de influenciadores, agências, analistas da economia dos criadores e desenvolvedores que conectam agentes de IA a dados confiáveis de criadores. Também serve para equipes que querem conferir a evolução pública de um canal antes de fechar uma parceria.

## O que você recebe

- **Resposta compacta por padrão**: get_creator_stats retorna 12 campos com status, audiência, ganhos de 7 e 30 dias e datas de picos para manter o contexto do agente pequeno.
- **Registros completos quando precisar**: fields: ["all"] acrescenta nota, rankings, totais e cerca de 15 dias de histórico diário; limit e include_history=false controlam o tamanho.
- **Linhas de status claras**: Cada criador volta com ok, not_tracked, blocked ou bad_link e um motivo, em vez de sumir em silêncio.
- **18 ferramentas em um só endpoint**: SocialBlade, Instagram, Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube e MangaDex por um único endpoint Streamable HTTP.
- **Sem chave ou por assinatura**: Pagamento por chamada x402 a $0.01 USDC na Base sem conta nem chave de API, ou Free 50/mês, Pro $9/1.111 e Business $29/3.580.
- **Limites rígidos e erros explícitos**: Cada chamada tem tetos fixos (10 perfis, 100 criadores, 50 registros) e falhas da fonte são informadas de forma explícita.

## Casos de uso comuns

- Verificar um criador antes de um patrocínio: comparar nota, rankings, ganhos e datas de picos.
- Comparar várias contas de TikTok, YouTube ou Instagram de uma campanha em uma única chamada.
- Obter até 100 criadores dos rankings do SocialBlade por país ou categoria.
- Reunir as últimas publicações do X, stories do Snapchat e perfis do Pinterest de um criador em um dossiê.
- Pesquisar conteúdo no dev.to, Europeana, Met, NASA, PeerTube e MangaDex no mesmo fluxo do agente.

## As 18 ferramentas

O servidor reúne 18 ferramentas somente leitura: get_creator_stats e get_top_creators para SocialBlade, get_instagram_videos para Instagram, get_snapchat_profile e get_snapchat_stories para Snapchat, get_x_profile e get_x_post para X, search_pinterest, get_pinterest_pins e get_pinterest_profile para Pinterest, get_devto_latest_articles, get_devto_top_articles e get_devto_top_articles_by_org para dev.to, search_europeana, list_metmuseum_departments, search_nasa_images, search_peertube_videos e search_mangadex_titles. Limites rígidos: 10 perfis, links, consultas ou publicações por chamada, 100 criadores em get_top_creators e 50 registros, artigos, vídeos ou títulos nas ferramentas de pesquisa.

## Preços

Quatro formas de usar: sem chave via x402, plano gratuito ou duas assinaturas. Não há taxa de configuração e uma chamada conta igual seja qual for o tamanho do lote.

- **x402 pagamento por chamada** ($0.01 USDC): 1 chamada, sem conta nem chave de API. Pagamento na Base via HTTP 402; vale para as 18 ferramentas.
- **Free** ($0): 50 chamadas por mês. Entrada gratuita para testes e verificações pequenas.
- **Pro** ($9/mês): 1.111 chamadas por mês ($0.0081 por chamada). Para verificações frequentes de criadores e fluxos com agentes.
- **Business** ($29/mês): 3.580 chamadas por mês ($0.0081 por chamada). Para volumes maiores em várias campanhas.

## Instalação

O servidor fala Streamable HTTP em um único endpoint. Você paga sem conta via x402 ou envia uma chave da MCPize como token Bearer.

1. Anote o endpoint: https://socialblade-creator-stats.mcpize.run/mcp (Streamable HTTP).
2. Escolha o modo: sem cabeçalho Authorization o servidor responde HTTP 402 com o preço x402 de $0.01 USDC na Base; com assinatura, pegue uma chave em https://mcpize.com/mcp/socialblade-creator-stats e envie Authorization: Bearer YOUR_MCPIZE_KEY.
3. Cadastre o servidor no seu cliente MCP, por exemplo no mcp.json com a configuração abaixo.
4. Confira e chame as ferramentas: tools/list mostra as 18 ferramentas; tools/call com get_creator_stats e profiles: ["@mkbhd"] retorna o registro padrão. Com fields: ["all"], limit e include_history=false você controla o escopo e o tamanho do contexto.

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

## Perguntas frequentes

### Como um agente de IA obtém estatísticas de criadores do SocialBlade sem chave de API?

Ele chama https://socialblade-creator-stats.mcpize.run/mcp sem cabeçalho Authorization e paga $0.01 USDC na Base via HTTP 402 (x402). Como alternativa, envia uma chave Bearer dos planos da MCPize: Free (50 chamadas/mês), Pro ($9/mês por 1.111 chamadas) ou Business ($29/mês por 3.580 chamadas).

### Quanto custa cada chamada de ferramenta via x402?

Exatamente $0.01 USDC na Base para todas as 18 ferramentas, qualquer que seja o tamanho do lote (até 10 perfis, consultas ou links, 50 registros ou 100 criadores em rankings por chamada). Sem assinatura mensal, pacote de créditos pré-pago ou cadastro de conta.

### Como isso se compara à SocialBlade Business API ou ao HypeAuditor?

Não há pacotes de créditos pré-pagos nem contratos anuais: você paga $0.01 USDC por chamada via x402 ou $9/mês fixos por 1.111 chamadas. O servidor retorna métricas públicas do SocialBlade, notas e datas de picos de crescimento em vez de dados demográficos privados da audiência.

### E se um criador não for rastreado ou o histórico do Instagram for solicitado?

Cada criador solicitado retorna uma linha com status estruturado (ok, not_tracked, blocked ou bad_link) e um motivo claro. YouTube, TikTok e Twitch incluem cerca de 15 dias de histórico diário (com fields: ["all"] ou fields: ["history"], reduzido por limit); o histórico diário do Instagram não está disponível sem login no SocialBlade e volta como null, avisado desde o início.

### Quais outras fontes são cobertas e quais são seus limites?

Perfis e stories do Snapchat, perfis e publicações do X, perfis, busca e pins do Pinterest, artigos recentes e populares do dev.to, registros de patrimônio cultural da Europeana, departamentos do Met, NASA Image and Video Library, vídeos do PeerTube em peertube.tv e títulos do MangaDex. Todas as ferramentas retornam apenas dados públicos, aplicam limites rígidos por chamada e informam erros explícitos quando a fonte falha. As linhas do MangaDex citam o MangaDex como source e vinculam manga_url; o servidor não é afiliado nem endossado pelo MangaDex.

## Links

- [Listagem ao vivo na MCPize](https://mcpize.com/mcp/socialblade-creator-stats)
- [Endpoint (Streamable HTTP)](https://socialblade-creator-stats.mcpize.run/mcp)
- [Repositório e documentação no GitHub](https://github.com/benthepythondev00/apify-web-data-mcp)
- [Landing page atual em inglês](https://benthepythondev00.github.io/socialblade-mcp.html)
- [Conector Glama](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

O SocialBlade Creator Stats é operado por benthepythondev e não é afiliado ao SocialBlade nem ao MangaDex. O acesso ao vivo e as chaves ficam na [listagem da MCPize](https://mcpize.com/mcp/socialblade-creator-stats).
