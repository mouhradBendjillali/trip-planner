# trip-planner

[English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · **日本語** · [中文](README.zh-CN.md)

**旅行の計画を最初から最後まで**手伝うエージェント用スキル集です。[Claude Code](https://claude.com/claude-code) と [Codex](https://developers.openai.com/codex) のプラグインとして配布しています。短いヒアリング、各滞在地に合った宿、出発都市から旅のスタイルと勤務時間に合う航空便、そして予算と支払い予定をまとめた旅行ページを作ります。

| スキル | 内容 |
|---|---|
| [`trip-brief`](skills/trip-brief/) | ここから始めます。ヒアリング（出発都市、日程、予算、勤務時間、宿と航空便の希望、資金繰り）、旅程の提案、続いて下の2つのスキルを実行し、旅行ページにまとめます。 |
| [`stay-search`](skills/stay-search/) | Airbnb と Booking.com で宿を探します。最初に宿のタイプ（アパート、ホテル、ゲストハウス・旅館）を確認し、各国の滞在日数ルールを踏まえ、ホテルとも比較し、キャンセル条件と支払い時期（予約時・後日・現地払い）を示します。 |
| [`flight-search`](skills/flight-search/) | 出発都市からの航空便：ルートの提案（周遊の向き、マルチシティ航空券か片道の組み合わせか）、乗り継ぎや深夜便の希望、勤務タイムゾーンとの照合、Kiwi と Google Flights での検索、予約のタイミング、値下がり通知つきの価格追跡。 |
| [`monthly-mansion`](skills/monthly-mansion/) | 日本のマンスリーマンション：事業者の料金表を読み取り、見積もりを滞在総額に換算します。 |
| [`pet-travel`](skills/pet-travel/) | ペット連れの旅行：公式情報に基づく入国条件、日付入りの準備スケジュール、航空会社のペット規定、ペット可の宿、総費用。 |

## インストール

**Claude Code**（プラグイン）:

```
/plugin marketplace add mouhradBendjillali/trip-planner
/plugin install trip-planner@trip-planner
```

**Codex**（プラグイン）:

```bash
codex plugin marketplace add mouhradBendjillali/trip-planner
```

その後 `codex` を起動し、`/plugins` から `trip-planner` をインストールしてください。スキルは新しいセッションから使えます。

**`SKILL.md` フォルダを読み込める任意のエージェント**（手動コピー）:

```bash
git clone https://github.com/mouhradBendjillali/trip-planner
cp -r trip-planner/skills/* ~/.claude/skills/   # Claude Code
cp -r trip-planner/skills/* ~/.agents/skills/   # Codex
```

Playwright の MCP サーバーが必要です。`flight-search` は Kiwi.com の MCP サーバー（`https://mcp.kiwi.com`、キー不要）も使います。Airbnb の MCP サーバー（[`@openbnb/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb)）は任意です。スキル同士が参照し合うため、まとめてインストールしてください。

あとは、たとえば *「3月に東京発で台湾とタイを3週間、予算は中くらい、ロンドン時間で在宅勤務」* のように頼むだけです。一部だけでも構いません：*「バンコクのアーリーで2月に月25万円くらい、デスク付きのコンドミニアムを探して」*。スキルを直接呼ぶには、Claude Code では `/trip-planner:trip-brief`、Codex では `$trip-brief` を使います。

## 言語

スキルは入力された言語で返答します。起動フレーズは英語・フランス語・スペイン語・日本語・中国語に対応していますが、エージェントは意味で判断するため他の言語でも動作します。翻訳や起動フレーズの追加は歓迎します。

## スクレイピングについて

これらのスキルは、ブラウザを通じて Airbnb と Booking.com の公開ページを個人利用の範囲で読み取ります。Airbnb の `robots.txt` は検索ページへのアクセスを禁止しているため、スキルは事前に確認を求めます。予約、ホストへの連絡、フォームの送信は一切行いません。

## コントリビュート

Issue とプルリクエストを歓迎します。まず [CONTRIBUTING.md](CONTRIBUTING.md)（英語）をお読みください。セキュリティ上の問題は [SECURITY.md](SECURITY.md) の手順で報告してください。

## ライセンス

MIT
