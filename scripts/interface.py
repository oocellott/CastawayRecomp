"""Aplica alterações verificadas à interface da revisão fixa do runtime."""
import hashlib
import json
from pathlib import Path
import sys


def digest(data):
    return hashlib.sha256(data).hexdigest()


def prepare(root):
    base = Path(__file__).resolve().parent
    manifest = json.loads((base / "interface-edits.json").read_text("utf-8"))
    metrics = (base / "metrics.inc").read_text("utf-8")
    pending = []
    for name, item in manifest.items():
        path = root / name
        data = path.read_bytes()
        if digest(data) == item["final"]:
            continue
        if digest(data) != item["original"]:
            raise RuntimeError(f"Revisão incompatível em {name}.")
        text = data.decode("utf-8")
        for before, after in item["edits"]:
            after = after.replace("@@METRICS@@", metrics)
            if not before or before not in text:
                raise RuntimeError(f"Ponto de alteração ambíguo em {name}.")
            text = text.replace(before, after)
        result = text.encode("utf-8")
        if digest(result) != item["final"]:
            raise RuntimeError(f"Impressão final divergente em {name}.")
        pending.append((path, result))
    for path, data in pending:
        path.write_bytes(data)
    print(f"Castaway | interface verificada, {len(pending)} arquivo(s) atualizado(s).")


if __name__ == "__main__":
    prepare(Path(sys.argv[1]).resolve())
