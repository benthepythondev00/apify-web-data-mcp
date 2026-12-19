# SocialBlade のクリエイターデータをスポンサー審査と AI エージェントに

**SocialBlade のグレード、ランク、日次履歴、スパイク日を返す読み取り専用 MCP ツール 18 個。x402 で $0.01 USDC on Base のキーなし利用、または Free、Pro、Business プラン。**

言語: [English](../README.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Português (Brasil)](README.pt-BR.md) | **日本語** | [한국어](README.ko.md)

SocialBlade Creator Stats は Claude、Cursor、ChatGPT などの MCP クライアント向けにホストされた MCP サーバーです。YouTube、TikTok、Instagram、Twitch の公開 SocialBlade 統計 (グレード、ランク、約 15 日分の日次履歴、7 日、30 日、90 日の増加、スパイク日) を返し、Snapchat、X、Pinterest、dev.to、Europeana、Met、NASA、PeerTube、MangaDex のツールも備えます。1 回の呼び出しはアカウント不要の x402 で $0.01 USDC on Base、または月 50 回の Free、月 $9 で 1,111 回の Pro、月 $29 で 3,580 回の Business を利用できます。

## 対象ユーザー

スポンサーシップとインフルエンサーマーケティングの担当者、代理店、クリエイター経済のアナリスト、AI エージェントに信頼できるクリエイターデータを渡したい開発者向けです。提携前にチャンネルの公開的な推移を確認したいチームにも向いています。

## 主な特長

- **既定のコンパクトな応答**: get_creator_stats はステータス、オーディエンス、7 日と 30 日の増加、スパイク日を含む 12 フィールドを返し、エージェントのコンテキストを抑えます。
- **必要に応じて完全なレコード**: fields: ["all"] でグレード、ランク、累計、約 15 日分の日次履歴を追加できます。limit と include_history=false でサイズを制御できます。
- **明確なステータス行**: すべてのクリエイターを ok、not_tracked、blocked、bad_link と理由付きで返し、黙って欠落させません。
- **1 つのエンドポイントで 18 ツール**: SocialBlade、Instagram、Snapchat、X、Pinterest、dev.to、Europeana、Met、NASA、PeerTube、MangaDex を 1 つの Streamable HTTP エンドポイントで利用できます。
- **キーなし or サブスクリプション**: アカウントも API キーも不要な x402 従量課金 ($0.01 USDC on Base)、または Free 月 50 回、Pro 月 $9/1,111 回、Business 月 $29/3,580 回。
- **厳しい上限と明確なエラー**: 1 回ごとに固定上限 (10 プロフィール、100 クリエイター、50 レコード) を適用し、上流エラーを明示的に報告します。

## 主な用途

- スポンサー決定前にクリエイターを確認し、グレード、ランク、増加、スパイク日を比較する。
- 1 回の呼び出しでキャンペーン対象の複数 TikTok、YouTube、Instagram アカウントを比較する。
- SocialBlade のトップリストから国別またはカテゴリ別に最大 100 クリエイターを取得する。
- クリエイターの最新 X 投稿、Snapchat ストーリー、Pinterest プロフィールを 1 つの資料にまとめる。
- 同じエージェントのワークフロー内で dev.to、Europeana、Met、NASA、PeerTube、MangaDex のコンテンツを調査する。

## 18 個のツール

サーバーには読み取り専用ツール 18 個があります。SocialBlade 用の get_creator_stats と get_top_creators、Instagram 用の get_instagram_videos、Snapchat 用の get_snapchat_profile と get_snapchat_stories、X 用の get_x_profile と get_x_post、Pinterest 用の search_pinterest、get_pinterest_pins、get_pinterest_profile、dev.to 用の get_devto_latest_articles、get_devto_top_articles、get_devto_top_articles_by_org、そして search_europeana、list_metmuseum_departments、search_nasa_images、search_peertube_videos、search_mangadex_titles です。厳しい上限: 1 回 10 プロフィール、リンク、クエリ、投稿、get_top_creators で 100 クリエイター、調査ツールで 50 レコード、記事、動画、タイトル。

## 料金

利用方法は 4 つです。x402 のキーなし従量課金、無料プラン、2 つの有料サブスクリプション。初期費用はなく、1 回の呼び出しはバッチサイズに関係なく 1 回分です。

- **x402 従量課金** ($0.01 USDC): 1 回、アカウントも API キーも不要. HTTP 402 で Base 上で支払い。18 ツールすべてに適用。
- **Free** ($0): 月 50 回. テストや小規模な確認向けの無料枠。
- **Pro** (月 $9): 月 1,111 回 (1 回 $0.0081). 定期的なクリエイター確認やエージェントのワークフロー向け。
- **Business** (月 $29): 月 3,580 回 (1 回 $0.0081). 複数キャンペーンでの大容量向け。

## セットアップ

サーバーは 1 つの Streamable HTTP エンドポイントで動作します。アカウントなしで x402 を使うか、MCPize のキーを Bearer トークンとして送信します。

1. エンドポイントを確認: https://socialblade-creator-stats.mcpize.run/mcp (Streamable HTTP)。
2. 方式を選ぶ: Authorization ヘッダーなしでは HTTP 402 と $0.01 USDC on Base の x402 料金が返ります。サブスクリプションの場合は https://mcpize.com/mcp/socialblade-creator-stats でキーを取得し、Authorization: Bearer YOUR_MCPIZE_KEY を送信します。
3. MCP クライアントにサーバーを登録します。たとえば mcp.json に下の設定を追加します。
4. ツールを確認して呼び出します: tools/list で 18 ツールを確認でき、tools/call で get_creator_stats と profiles: ["@mkbhd"] を渡すと標準レコードが返ります。fields: ["all"]、limit、include_history=false で範囲とコンテキストサイズを調整できます。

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

## よくある質問

### AI エージェントは API キーなしで SocialBlade のクリエイター統計を取得できますか？

https://socialblade-creator-stats.mcpize.run/mcp を Authorization ヘッダーなしで呼び出すと、HTTP 402 (x402) で $0.01 USDC on Base を支払えます。または MCPize の Free (月 50 回)、Pro (月 $9 で 1,111 回)、Business (月 $29 で 3,580 回) の Bearer キーを送信します。

### x402 のツール呼び出し 1 回の料金はいくらですか？

18 個すべてのツールで 1 回 $0.01 USDC on Base の定額です。バッチサイズには関係なく、1 回の呼び出しで最大 10 プロフィール、クエリ、リンク、50 レコード、またはランキングの 100 クリエイターを処理できます。月額サブスクリプション、前払いクレジット、アカウント登録は不要です。

### SocialBlade Business API や HypeAuditor と比べてどうですか？

前払いクレジットパックや年間契約はありません。x402 で 1 回 $0.01 USDC、または月 $9 の定額で 1,111 回呼び出せます。サーバーが返すのは公開 SocialBlade 指標、グレード、成長スパイク日であり、非公開のオーディエンス属性データではありません。

### クリエイターが未登録の場合や Instagram の履歴を求めた場合はどうなりますか？

要求した各クリエイターは、構造化されたステータス (ok、not_tracked、blocked、bad_link) と明確な理由を返します。YouTube、TikTok、Twitch は約 15 日分の日次履歴を含みます (fields: ["all"] または fields: ["history"] で取得し、limit で件数を調整)。Instagram の日次履歴は SocialBlade へのログインが必要なため取得できず、最初から null として示されます。

### SocialBlade 以外の対応ソースとその制限は何ですか？

Snapchat のプロフィールとストーリー、X のプロフィールと投稿、Pinterest のプロフィール、検索、ピン、dev.to の最新記事と人気記事、Europeana の文化遺産レコード、Met の部門、NASA Image and Video Library、peertube.tv の PeerTube 動画、MangaDex のタイトルに対応します。すべてのツールは公開データのみを返し、1 回の呼び出しごとに厳しい上限を適用し、上流障害は明示的なエラーで報告します。MangaDex の行は source として MangaDex を明記し manga_url をリンクします。本サーバーは MangaDex と提携しておらず、承認も受けていません。

## リンク

- [MCPize のライブ一覧](https://mcpize.com/mcp/socialblade-creator-stats)
- [エンドポイント (Streamable HTTP)](https://socialblade-creator-stats.mcpize.run/mcp)
- [GitHub リポジトリとドキュメント](https://github.com/benthepythondev00/apify-web-data-mcp)
- [現在の英語ランディングページ](https://benthepythondev00.github.io/socialblade-mcp.html)
- [Glama コネクタ](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

SocialBlade Creator Stats は benthepythondev が運営しており、SocialBlade や MangaDex とは提携していません。ライブ利用とキーは [MCPize の一覧](https://mcpize.com/mcp/socialblade-creator-stats) にあります。
