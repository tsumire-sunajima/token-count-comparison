# tokenizer-benchmark-ja

OpenAI / Google Gemini / Anthropic Claude の3プロバイダに同一の日本語テキストを送信し、APIレスポンスから入力トークン数を取得して比較するツール。

結果のまとめはブログ記事を参照:
https://tsumire-sunajima.hatenablog.com/entry/2026/03/15/225713

## セットアップ

```bash
pip install -r requirements.txt
cp .env.example .env
# .env に各プロバイダのAPIキーを設定
```

## 使い方

### 個別実行

```bash
# ファイルとモデルを指定して実行
python openai_count.py --model gpt-5.4 file_from_claude_opus/*.txt
python gemini_count.py --model gemini-2.5-flash file_from_claude_opus/*.txt
python claude_count.py --model claude-sonnet-4-6 file_from_claude_opus/*.txt

# --model を省略するとデフォルトモデルを使用
python openai_count.py file_from_claude_opus/*.txt
```

### バッチ実行

```bash
bash run_openai.sh    # OpenAI の全モデル
bash run_gemini.sh    # Gemini の全モデル
bash run_claude.sh    # Claude の全モデル
bash run_all.sh       # 全プロバイダ + 比較表示
```

### 結果比較

```bash
python compare.py
```

結果は `results/` ディレクトリにモデルごとのJSONとCSVで保存される。

## ファイル構成

```
├── openai_count.py      # OpenAI API でトークンカウント
├── gemini_count.py      # Google Gemini API でトークンカウント
├── claude_count.py      # Anthropic Claude API でトークンカウント
├── compare.py           # 結果を比較表示
├── run_openai.sh        # OpenAI 全モデル一括実行
├── run_gemini.sh        # Gemini 全モデル一括実行
├── run_claude.sh        # Claude 全モデル一括実行
├── run_all.sh           # 全プロバイダ一括実行
├── file_from_claude_opus/  # サンプルテキスト
└── results/             # 実行結果 (JSON/CSV)
```
