# Agent AI Template

ノンエンジニアでも Claude Code で自然言語だけでエージェントAIを作れるテンプレート

## 概要

このリポジトリは、プログラミングの知識がなくても、対話形式で自分だけのエージェントAIを作成できるテンプレートです。

**できること：**
- 自然言語での対話でオリジナルエージェントを作成
- 作成したエージェントをいつでも呼び出して実行
- サンプルエージェントをそのまま使用 or カスタマイズ

## クイックスタート

### 1. このリポジトリを開く

Claude Code（Web版 or CLI）でこのリポジトリを開いてください。

### 2. サンプルエージェントを試す

```
/run-agent translator
```

翻訳エージェントが起動し、テキストの翻訳を行います。

### 3. 自分のエージェントを作る

```
/create-agent
```

対話形式であなただけのエージェントを作成できます。

## 使えるコマンド

| コマンド | 説明 |
|---------|------|
| `/create-agent` | 新しいエージェントを対話形式で作成 |
| `/list-agents` | 作成済みエージェントの一覧を表示 |
| `/run-agent <名前>` | 指定したエージェントを実行 |

## サンプルエージェント

すぐに使えるサンプルエージェントが用意されています：

| エージェント | 説明 | 実行コマンド |
|------------|------|-------------|
| translator | 日英翻訳エージェント | `/run-agent translator` |
| summarizer | 文章要約エージェント | `/run-agent summarizer` |
| code-reviewer | コードレビューエージェント | `/run-agent code-reviewer` |
| deep-research | 深い調査エージェント（Gemini API使用） | `/run-agent deep-research` |

## エージェントの作り方

`/create-agent` を実行すると、Claudeが以下のことを聞いてきます：

1. **何をするエージェント？** - 例：「議事録をまとめてくれるエージェント」
2. **どんな入力を受け取る？** - 例：「会議の音声テキスト」
3. **どんな出力がほしい？** - 例：「箇条書きの議事録」
4. **特別なルールはある？** - 例：「機密情報は省いて」

質問に答えていくだけで、エージェントが完成します！

## ディレクトリ構成

```
Agent_trial/
├── README.md           # このファイル
├── CLAUDE.md           # Claude Code用プロジェクト指示書
├── requirements.txt    # Python依存パッケージ
├── .env.example        # 環境変数テンプレート
├── .claude/
│   ├── commands/       # スラッシュコマンド定義
│   │   ├── create-agent.md
│   │   ├── list-agents.md
│   │   └── run-agent.md
│   └── skills/         # スキル定義
│       └── deep-research.md
├── tools/              # 外部API連携ツール
│   └── gemini_search.py
├── agents/             # あなたが作ったエージェント
│   └── _template.md    # エージェント定義テンプレート
└── examples/           # サンプルエージェント
    ├── translator.md
    ├── summarizer.md
    ├── code-reviewer.md
    └── deep-research.md
```

## エージェント定義ファイルの書き方

エージェントは Markdown ファイルで定義されます。
`agents/_template.md` を参考に、以下のセクションを記述してください：

```markdown
# エージェント名

## 役割
何をするエージェントか

## 入力
どんな入力を受け取るか

## 処理手順
1. ステップ1
2. ステップ2

## 出力形式
どんな形式で返すか

## 使用ツール
使うツールのリスト

## 制約・注意事項
守るべきルール
```

## スキル

スキルは、外部APIと連携した高度な機能を提供します。

### Deep Research スキル

Gemini の Web Search API を使って、トピックを深く調査します。

**セットアップ：**

```bash
# 1. 依存パッケージをインストール
pip install -r requirements.txt

# 2. Gemini APIキーを設定
# https://aistudio.google.com/app/apikey で取得
export GEMINI_API_KEY="your-api-key"

# 3. (オプション) Cloudflare AI Gateway経由で使う場合
# キャッシュ・レート制限・ログ機能が利用可能
export CLOUDFLARE_ACCOUNT_ID="your-account-id"
export CLOUDFLARE_GATEWAY_ID="your-gateway-id"

# 4. 動作確認
python tools/gemini_search.py "テスト検索"
```

**使い方：**
```
/run-agent deep-research
```

調査したいトピックを伝えると、複数の観点から検索し、構造化されたレポートを作成します。

## 活用アイデア

- **業務効率化**: 定型メール作成、報告書フォーマット変換
- **学習サポート**: 問題出題エージェント、解説エージェント
- **情報整理**: ブックマーク整理、ニュース要約
- **クリエイティブ**: ブログ記事作成、キャッチコピー生成
- **調査・リサーチ**: 市場調査、技術動向調査（Deep Research使用）

## ライセンス

MIT License
