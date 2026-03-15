#!/bin/bash
cd "$(dirname "$0")"

FILES=(file_from_claude_opus/*.txt)

MODELS=(
  # "gpt-5.4"
  "gpt-5-mini"
  "gpt-5.2"
  "gpt-5.1"
)

for model in "${MODELS[@]}"; do
  echo "=========================================="
  echo "  Model: $model"
  echo "=========================================="
  python openai_count.py --model "$model" "${FILES[@]}" || echo "  [SKIP] $model: エラーのためスキップ"
  echo ""
done

echo "完了: OpenAI 全モデルの実行が終わりました"
