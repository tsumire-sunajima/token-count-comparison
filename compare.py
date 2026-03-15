import json
from pathlib import Path

RESULTS_DIR = Path(__file__).parent / "results"


def load_all_results():
    data = {}
    for json_file in sorted(RESULTS_DIR.glob("*.json")):
        content = json.loads(json_file.read_text(encoding="utf-8"))
        model = content["model"]
        data[model] = {r["file"]: r["input_tokens"] for r in content["results"]}
    return data


def main():
    if not RESULTS_DIR.exists():
        print("results/ ディレクトリが見つかりません。先に各プロバイダのスクリプトを実行してください。")
        return

    data = load_all_results()
    if not data:
        print("結果ファイルが見つかりません。")
        return

    providers = list(data.keys())
    all_files = sorted({f for tokens in data.values() for f in tokens})

    # ヘッダー
    file_col_width = max(len(f) for f in all_files)
    col_width = max(len(p) for p in providers)
    col_width = max(col_width, 12)

    header = f"{'file':<{file_col_width}}"
    for p in providers:
        header += f"  {p:>{col_width}}"
    print(header)
    print("-" * len(header))

    # 各ファイルの行
    for f in all_files:
        row = f"{f:<{file_col_width}}"
        for p in providers:
            val = data[p].get(f, "-")
            row += f"  {str(val):>{col_width}}"
        print(row)


if __name__ == "__main__":
    main()
