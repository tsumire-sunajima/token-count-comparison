#!/bin/bash
cd "$(dirname "$0")"

FILES=(file_from_claude_opus/*.txt)

MODELS=(
  "claude-opus-4-6"
  "claude-sonnet-4-6"
  "claude-haiku-4-5"
  "claude-sonnet-4-5"
)

for model in "${MODELS[@]}"; do
  echo "=========================================="
  echo "  Model: $model"
  echo "=========================================="
  python claude_count.py --model "$model" "${FILES[@]}" || echo "  [SKIP] $model: エラーのためスキップ"
  echo ""
done

echo "完了: Claude 全モデルの実行が終わりました"
