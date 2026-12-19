# 스폰서십 검증과 AI 에이전트를 위한 SocialBlade 크리에이터 데이터

**SocialBlade 등급, 순위, 일별 기록, 급증 날짜를 제공하는 읽기 전용 MCP 도구 18개. x402로 Base의 $0.01 USDC 키 없이 사용하거나 Free, Pro, Business 요금제를 선택하세요.**

언어: [English](../README.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Português (Brasil)](README.pt-BR.md) | [日本語](README.ja.md) | **한국어**

SocialBlade Creator Stats는 Claude, Cursor, ChatGPT 등 MCP 클라이언트를 위한 호스팅 MCP 서버입니다. YouTube, TikTok, Instagram, Twitch의 공개 SocialBlade 통계(등급, 순위, 약 15일 일별 기록, 7일, 30일, 90일 증가, 급증 날짜)를 반환하며 Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube, MangaDex 도구도 제공합니다. 호출 1회는 계정이 필요 없는 x402로 Base의 $0.01 USDC, 또는 월 50회 Free, 월 $9에 1,111회 Pro, 월 $29에 3,580회 Business를 이용할 수 있습니다.

## 대상 사용자

스폰서십과 인플루언서 마케팅 담당자, 에이전시, 크리에이터 이코노미 분석가, 신뢰할 수 있는 크리에이터 데이터를 AI 에이전트에 연결하려는 개발자를 위한 서버입니다. 제휴 전에 채널의 공개 성장 흐름을 확인하려는 팀에도 적합합니다.

## 주요 기능

- **기본은 간결한 응답**: get_creator_stats는 상태, 오디언스, 7일 및 30일 증가, 급증 날짜를 포함한 12개 필드를 반환해 에이전트 컨텍스트를 작게 유지합니다.
- **필요할 때 전체 레코드**: fields: ["all"]로 등급, 순위, 합계, 약 15일 일별 기록을 추가하고 limit과 include_history=false로 크기를 조절합니다.
- **명확한 상태 행**: 모든 크리에이터를 ok, not_tracked, blocked, bad_link와 사유로 반환하며 조용히 누락하지 않습니다.
- **한 엔드포인트에서 18개 도구**: SocialBlade, Instagram, Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube, MangaDex를 하나의 Streamable HTTP 엔드포인트로 사용합니다.
- **키 없이 또는 구독으로**: 계정과 API 키가 필요 없는 x402 종량제(Base의 $0.01 USDC), 또는 Free 월 50회, Pro 월 $9/1,111회, Business 월 $29/3,580회.
- **엄격한 상한과 명확한 오류**: 호출마다 고정 상한(프로필 10개, 크리에이터 100명, 레코드 50개)을 적용하고 업스트림 오류를 명시적으로 보고합니다.

## 주요 사용 사례

- 스폰서십 결정 전에 크리에이터를 검증하고 등급, 순위, 증가, 급증 날짜를 비교합니다.
- 한 번의 호출로 캠페인의 여러 TikTok, YouTube, Instagram 계정을 비교합니다.
- SocialBlade 상위 목록에서 국가별 또는 카테고리별로 최대 100명 크리에이터를 가져옵니다.
- 크리에이터의 최신 X 게시물, Snapchat 스토리, Pinterest 프로필을 하나의 자료로 모읍니다.
- 같은 에이전트 워크플로 안에서 dev.to, Europeana, Met, NASA, PeerTube, MangaDex 콘텐츠를 조사합니다.

## 18개 도구

서버에는 읽기 전용 도구 18개가 있습니다. SocialBlade용 get_creator_stats와 get_top_creators, Instagram용 get_instagram_videos, Snapchat용 get_snapchat_profile과 get_snapchat_stories, X용 get_x_profile과 get_x_post, Pinterest용 search_pinterest, get_pinterest_pins, get_pinterest_profile, dev.to용 get_devto_latest_articles, get_devto_top_articles, get_devto_top_articles_by_org, 그리고 search_europeana, list_metmuseum_departments, search_nasa_images, search_peertube_videos, search_mangadex_titles입니다. 엄격한 상한: 호출당 프로필, 링크, 쿼리, 게시물 10개, get_top_creators에서 크리에이터 100명, 조사 도구에서 레코드, 글, 영상, 제목 50개.

## 가격

사용 방법은 네 가지입니다. x402 키 없는 종량제, 무료 요금제, 두 가지 유료 구독. 설정 비용은 없고 한 번의 호출은 배치 크기와 무관하게 1회로 계산됩니다.

- **x402 종량제** ($0.01 USDC): 1회, 계정과 API 키 불필요. HTTP 402로 Base에서 결제하며 18개 도구 모두에 적용됩니다.
- **Free** ($0): 월 50회. 테스트와 소규모 확인을 위한 무료 구간입니다.
- **Pro** (월 $9): 월 1,111회 (호출당 $0.0081). 정기적인 크리에이터 확인과 에이전트 워크플로에 적합합니다.
- **Business** (월 $29): 월 3,580회 (호출당 $0.0081). 여러 캠페인의 큰 사용량에 적합합니다.

## 설치

서버는 하나의 Streamable HTTP 엔드포인트로 동작합니다. 계정 없이 x402로 결제하거나 MCPize 키를 Bearer 토큰으로 보내세요.

1. 엔드포인트를 확인합니다: https://socialblade-creator-stats.mcpize.run/mcp (Streamable HTTP).
2. 방식을 고릅니다: Authorization 헤더가 없으면 서버가 HTTP 402와 Base의 $0.01 USDC x402 가격을 반환합니다. 구독을 쓰려면 https://mcpize.com/mcp/socialblade-creator-stats 에서 키를 받아 Authorization: Bearer YOUR_MCPIZE_KEY 를 보내세요.
3. MCP 클라이언트에 서버를 등록합니다. 예를 들어 mcp.json에 아래 설정을 추가합니다.
4. 도구를 확인하고 호출합니다: tools/list로 18개 도구를 보고, tools/call에 get_creator_stats와 profiles: ["@mkbhd"]를 전달하면 기본 레코드가 반환됩니다. fields: ["all"], limit, include_history=false로 범위와 컨텍스트 크기를 조절합니다.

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

## 자주 묻는 질문

### AI 에이전트가 API 키 없이 SocialBlade 크리에이터 통계를 가져오려면 어떻게 하나요?

https://socialblade-creator-stats.mcpize.run/mcp 를 Authorization 헤더 없이 호출하면 HTTP 402 (x402)로 Base의 $0.01 USDC를 지불합니다. 또는 MCPize의 Free(월 50회), Pro(월 $9, 1,111회), Business(월 $29, 3,580회) Bearer 키를 보내세요.

### x402 도구 호출 1회 비용은 얼마인가요?

18개 도구 모두 호출 1회당 Base의 $0.01 USDC 정액입니다. 배치 크기와 무관하게 한 번에 최대 10개 프로필, 쿼리, 링크, 50개 레코드 또는 순위의 100명 크리에이터를 처리할 수 있습니다. 월 구독, 선불 크레딧 팩, 계정 가입이 필요 없습니다.

### SocialBlade Business API나 HypeAuditor와 비교하면 어떤가요?

선불 크레딧 팩이나 연간 계약이 없습니다. x402로 호출당 $0.01 USDC를 지불하거나 월 $9 정액으로 1,111회 사용합니다. 서버는 비공개 오디언스 인구통계 대신 공개 SocialBlade 지표, 등급, 성장 급증 날짜를 반환합니다.

### 크리에이터가 추적되지 않거나 Instagram 기록을 요청하면 어떻게 되나요?

요청한 각 크리에이터는 명확한 사유와 함께 구조화된 상태(ok, not_tracked, blocked, bad_link)를 반환합니다. YouTube, TikTok, Twitch는 약 15일치 일별 기록을 포함하며(fields: ["all"] 또는 fields: ["history"]로 가져오고 limit로 줄임), Instagram 일별 기록은 SocialBlade 로그인이 필요해 제공되지 않으며 처음부터 null로 표시됩니다.

### SocialBlade 외에 어떤 소스를 지원하고 제한은 무엇인가요?

Snapchat 프로필과 스토리, X 프로필과 게시물, Pinterest 프로필, 검색, 핀, dev.to 최신 및 인기 글, Europeana 문화유산 레코드, Met 부서, NASA Image and Video Library, peertube.tv의 PeerTube 영상, MangaDex 제목을 지원합니다. 모든 도구는 공개 데이터만 반환하고 호출당 엄격한 상한을 적용하며 업스트림 오류를 명시적으로 보고합니다. MangaDex 행은 source로 MangaDex를 표기하고 manga_url을 연결합니다. 이 서버는 MangaDex와 제휴하거나 승인을 받지 않았습니다.

## 링크

- [MCPize 라이브 목록](https://mcpize.com/mcp/socialblade-creator-stats)
- [엔드포인트(Streamable HTTP)](https://socialblade-creator-stats.mcpize.run/mcp)
- [GitHub 저장소와 문서](https://github.com/benthepythondev00/apify-web-data-mcp)
- [현재 영어 랜딩 페이지](https://benthepythondev00.github.io/socialblade-mcp.html)
- [Glama 커넥터](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

SocialBlade Creator Stats는 benthepythondev가 운영하며 SocialBlade 또는 MangaDex와 제휴하지 않습니다. 실제 이용과 키는 [MCPize 목록](https://mcpize.com/mcp/socialblade-creator-stats)에 있습니다.
