"""POST two_face_blend_api.json to local ComfyUI /prompt."""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

DEFAULT_HOST = "http://127.0.0.1:8188"


def main() -> int:
    root = Path(__file__).resolve().parent
    wf_path = root / "two_face_blend_api.json"
    if not wf_path.is_file():
        print(f"Missing workflow file: {wf_path}", file=sys.stderr)
        return 1

    data = json.loads(wf_path.read_text(encoding="utf-8"))
    prompt = data.get("prompt")
    if not isinstance(prompt, dict):
        print('JSON root must contain a "prompt" object.', file=sys.stderr)
        return 1

    host = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_HOST
    url = host.rstrip("/") + "/prompt"
    body = json.dumps({"prompt": prompt, "client_id": "two_face_blend"}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            out = resp.read().decode("utf-8", errors="replace")
    except Exception as e:
        print(f"Request failed: {e}", file=sys.stderr)
        return 2

    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
