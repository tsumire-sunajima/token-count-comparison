#!/bin/bash
cd "$(dirname "$0")"

FILES=(file_from_claude_opus/*.txt)

MODELS=(
  # "gemini-3.1-pro-preview"
  # "gemini-3.1-flash-lite-preview"
  "gemini-3-flash-preview"
  # "gemini-2.5-pro"
  # "gemini-2.5-flash"
  # "gemini-2.5-flash-lite"
)

for model in "${MODELS[@]}"; do
  echo "=========================================="
  echo "  Model: $model"
  echo "=========================================="
  python gemini_count.py --model "$model" "${FILES[@]}" || echo "  [SKIP] $model: エラーのためスキップ"
  echo ""
done

echo "完了: Gemini 全モデルの実行が終わりました"
