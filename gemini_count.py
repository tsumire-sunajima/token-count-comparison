import argparse
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

DEFAULT_MODEL = "gemini-3-pro-preview"
RESULTS_DIR = Path(__file__).parent / "results"

SYSTEM_PROMPT = "あなたはテキスト分析アシスタントです。"
USER_PROMPT_TEMPLATE = "以下のテキストを受け取りました。「OK」とだけ返答してください。\n\n{text}"


def count_tokens(client, model, file_path):
    text = Path(file_path).read_text(encoding="utf-8")
    response = client.models.generate_content(
        model=model,
        contents=USER_PROMPT_TEMPLATE.format(text=text),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            max_output_tokens=16,
        ),
    )
    return {
        "file": Path(file_path).name,
        "input_tokens": response.usage_metadata.prompt_token_count,
        "output_tokens": response.usage_metadata.candidates_token_count,
    }


def results_file(model):
    safe_name = model.replace("/", "_").replace(":", "_")
    return RESULTS_DIR / f"gemini_{safe_name}.json"


def load_existing_results(model):
    path = results_file(model)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return None


def merge_results(existing, new_results, model):
    if existing is None or existing.get("model") != model:
        return {"model": model, "results": new_results}

    existing_by_file = {r["file"]: r for r in existing["results"]}
    for r in new_results:
        existing_by_file[r["file"]] = r
    existing["results"] = list(existing_by_file.values())
    return existing


def main():
    parser = argparse.ArgumentParser(description="Google Gemini トークンカウント")
    parser.add_argument("files", nargs="+", help="テキストファイルのパス")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"モデル名 (default: {DEFAULT_MODEL})")
    args = parser.parse_args()

    client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

    new_results = []
    for f in args.files:
        result = count_tokens(client, args.model, f)
        print(f"{result['file']}: input={result['input_tokens']}, output={result['output_tokens']}")
        new_results.append(result)

    RESULTS_DIR.mkdir(exist_ok=True)
    merged = merge_results(load_existing_results(args.model), new_results, args.model)
    out = results_file(args.model)
    out.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n結果を {out} に保存しました")


if __name__ == "__main__":
    main()
