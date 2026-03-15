#!/bin/bash
cd "$(dirname "$0")"

echo "============ OpenAI ============"
bash run_openai.sh
echo ""

echo "============ Gemini ============"
bash run_gemini.sh
echo ""

echo "============ Claude ============"
bash run_claude.sh
echo ""

echo "============ 比較結果 ============"
python compare.py
