#!/usr/bin/env python3
"""
Gemini Web Search API クライアント

Gemini の grounding with Google Search 機能を使用して
ウェブ検索を実行し、結果を返します。

使用方法:
    export GEMINI_API_KEY="your-api-key"
    python gemini_search.py "検索クエリ"

必要なパッケージ:
    pip install google-generativeai
"""

import os
import sys
import json
from typing import Optional

try:
    import google.generativeai as genai
    from google.generativeai.types import Tool
except ImportError:
    print("エラー: google-generativeai パッケージがインストールされていません")
    print("インストール: pip install google-generativeai")
    sys.exit(1)


def search_with_gemini(
    query: str,
    api_key: Optional[str] = None,
    model_name: str = "gemini-2.0-flash-exp"
) -> dict:
    """
    Gemini の grounding with Google Search を使用して検索を実行

    Args:
        query: 検索クエリ
        api_key: Gemini API キー（省略時は環境変数から取得）
        model_name: 使用するモデル名

    Returns:
        検索結果を含む辞書
    """
    # APIキーの設定
    api_key = api_key or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return {
            "error": "GEMINI_API_KEY が設定されていません",
            "success": False
        }

    genai.configure(api_key=api_key)

    # Google Search ツールを有効化
    google_search_tool = Tool.from_google_search_retrieval(
        google_search_retrieval={"dynamic_retrieval_config": {"dynamic_threshold": 0.3}}
    )

    # モデルの設定
    model = genai.GenerativeModel(
        model_name=model_name,
        tools=[google_search_tool]
    )

    # プロンプトの構築
    prompt = f"""以下のトピックについて、最新のWeb情報を検索して詳しく教えてください。

トピック: {query}

以下の形式で回答してください：

## 概要
[トピックの概要を2-3文で]

## 主要な情報
[箇条書きで主要なポイントを5-10個]

## 詳細
[より詳しい説明]

## 情報源
[参照した情報源があれば記載]
"""

    try:
        # 検索実行
        response = model.generate_content(prompt)

        # レスポンスの解析
        result = {
            "success": True,
            "query": query,
            "response": response.text,
            "grounding_metadata": None
        }

        # グラウンディングメタデータの取得（利用可能な場合）
        if hasattr(response, 'candidates') and response.candidates:
            candidate = response.candidates[0]
            if hasattr(candidate, 'grounding_metadata'):
                metadata = candidate.grounding_metadata
                if hasattr(metadata, 'search_entry_point'):
                    result["grounding_metadata"] = {
                        "search_queries": getattr(metadata, 'web_search_queries', []),
                    }

        return result

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "query": query
        }


def format_output(result: dict) -> str:
    """検索結果を整形して出力"""
    if not result.get("success"):
        return f"エラー: {result.get('error', '不明なエラー')}"

    output = []
    output.append(f"検索クエリ: {result['query']}")
    output.append("=" * 50)
    output.append(result.get('response', ''))

    if result.get('grounding_metadata'):
        output.append("\n" + "=" * 50)
        output.append("検索メタデータ:")
        output.append(json.dumps(result['grounding_metadata'], ensure_ascii=False, indent=2))

    return "\n".join(output)


def main():
    if len(sys.argv) < 2:
        print("使用方法: python gemini_search.py \"検索クエリ\"")
        print("\n環境変数 GEMINI_API_KEY を設定してください")
        sys.exit(1)

    query = " ".join(sys.argv[1:])
    result = search_with_gemini(query)
    print(format_output(result))


if __name__ == "__main__":
    main()
