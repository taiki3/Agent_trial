# Agent AI Template - Claude Code プロジェクト指示書

このリポジトリは、ノンエンジニアでも自然言語だけでエージェントAIを作成できるテンプレートです。

## プロジェクトの目的

- 対話形式でカスタムエージェントAIを定義・作成
- コードを書かずに自然言語でエージェントの振る舞いを設計
- Claude CodeのSubagent機能を活用した柔軟なエージェント構築

## ディレクトリ構成

```
Agent_trial/
├── CLAUDE.md          # このファイル（プロジェクト指示書）
├── README.md          # ユーザー向けガイド
├── requirements.txt   # Python依存パッケージ
├── .env.example       # 環境変数テンプレート
├── .claude/
│   ├── commands/      # カスタムスラッシュコマンド
│   │   ├── create-agent.md   # /create-agent: 新規エージェント作成
│   │   ├── list-agents.md    # /list-agents: エージェント一覧
│   │   └── run-agent.md      # /run-agent: エージェント実行
│   └── skills/        # スキル定義
│       └── deep-research.md  # Deep Researchスキル
├── tools/             # 外部API連携ツール
│   └── gemini_search.py      # Gemini Web Search API
├── agents/            # ユーザー定義エージェントの保存先
│   └── _template.md   # エージェント定義テンプレート
└── examples/          # サンプルエージェント
    ├── translator.md      # 翻訳エージェント
    ├── summarizer.md      # 要約エージェント
    ├── code-reviewer.md   # コードレビューエージェント
    └── deep-research.md   # Deep Researchエージェント
```

## エージェント作成の流れ

1. ユーザーが `/create-agent` コマンドを実行
2. 対話形式でエージェントの目的・振る舞いをヒアリング
3. `agents/` ディレクトリにエージェント定義ファイルを生成
4. `/run-agent <名前>` でエージェントを実行

## エージェント定義ファイルの形式

各エージェントは Markdown ファイルで定義されます：

```markdown
# エージェント名

## 役割
このエージェントが何をするか

## 入力
どのような入力を受け付けるか

## 処理手順
1. ステップ1
2. ステップ2
3. ...

## 出力形式
どのような形式で結果を返すか

## 使用ツール
- 使用可能なツールのリスト

## 制約・注意事項
- 守るべきルールや制約
```

## Claudeへの指示

このプロジェクトで作業する際は：

1. **ユーザーフレンドリー**: 技術的な用語を避け、分かりやすい言葉で対話
2. **対話的なヒアリング**: 一度に多くを聞かず、段階的に質問
3. **具体例の提示**: 抽象的な説明よりも具体例を多用
4. **テンプレート活用**: `agents/_template.md` を基にエージェントを作成
5. **サンプル参照**: `examples/` のサンプルを参考に提案

## スラッシュコマンド

- `/create-agent` - 新しいエージェントを対話形式で作成
- `/list-agents` - 作成済みエージェントの一覧を表示
- `/run-agent <名前>` - 指定したエージェントを実行

## スキル

スキルは、特定のタスクに特化した高度な機能を提供します。
`.claude/skills/` ディレクトリに定義されています。

### deep-research

Gemini の Web Search API を活用した深い調査スキル。
トピックを多角的に調査し、構造化されたレポートを作成します。

**使い方：**
1. 調査したいトピックを伝える
2. スキルが自動的に複数の検索クエリを設計
3. Gemini API で情報収集
4. 構造化されたレポートを作成

**セットアップ：**
```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your-api-key"

# Cloudflare AI Gateway経由で使う場合（オプション）
export CLOUDFLARE_ACCOUNT_ID="your-account-id"
export CLOUDFLARE_GATEWAY_ID="your-gateway-id"
```

## 外部ツール

### tools/gemini_search.py

Gemini の grounding with Google Search 機能を使用した検索ツール。
Cloudflare AI Gateway経由で呼び出すことで、キャッシュ・レート制限・ログ機能が利用可能。

```bash
python tools/gemini_search.py "検索クエリ"
```
