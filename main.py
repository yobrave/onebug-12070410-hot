import json
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
LIMIT = 199


def run():
    text = (ROOT / "entry.txt").read_text(encoding="utf-8")
    size = len(text.strip())
    if size < 1 or size > LIMIT:
        raise SystemExit(f"invalid size {size}")
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8", newline="\n")
    print(json.dumps({"size": size, "ok": True}))


try:
    run()
except FileNotFoundError:
    raise SystemExit("entry.txt is missing next to the script")
