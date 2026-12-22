"""Verifica as duas variantes locais contra uma ISO fornecida pelo usuário."""
from collections import Counter
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import idiomas as loc


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("A validação aceitou uma entrada inválida")


def verify(arc, code, rules):
    packed, report = loc.localize(arc, code, rules)
    assert packed[:8] == loc.HEADER
    cursor = len(loc.HEADER)
    counts = Counter()
    for group, (_, _, size, count) in enumerate(loc.GROUPS):
        base, english = loc.read_column(arc, group, 1)
        _, portuguese = loc.read_column(arc, group, 14)
        chunk = packed[cursor:cursor+size]
        cursor += size
        assert len(chunk) == size
        offsets = struct.unpack_from(f"<{count}I", chunk)
        pending = set(report["grupos"][group]["revisar"])
        for i, (pointer, en, pt) in enumerate(zip(offsets, english, portuguese)):
            pos = pointer - base
            assert count * 4 <= pos <= size - 2 and pos % 2 == 0
            end = pos
            while end < size and chunk[end:end+2] != b"\x00\x00":
                end += 2
            assert end < size
            result = chunk[pos:end].decode("utf-16le")
            assert bool(result.strip()) == bool(en.strip()), (group, i)
            assert loc.controls(result) == loc.controls(en), (group, i)
            status = loc.status(en, pt)
            valid = status in ("identico", "portugues")
            original = pt if valid else en
            counts[status] += 1
            counts["adaptados"] += int(result != original)
            assert (i in pending) == (bool(en.strip()) and not valid and result == en)
            key = f"{group}:{i}"
            if code == "pt-PT":
                assert result == original
            elif key in rules["entradas"]:
                assert result == rules["entradas"][key].replace("\n", "\r\n")
            elif not valid:
                assert result == en
            if key == "3:1617":
                assert result == ("Pressione START" if code == "pt-BR" else "Prima o botão START")
            if key == "0:10365" and code == "pt-BR":
                assert "câmera" in result and "<BUTTON_04>" in result
    assert cursor == len(packed)
    for key, n in counts.items():
        assert report["contagem"].get(key, 0) == n
    assert report["contagem"]["originais_nao_vazios"] == 13343
    print(code, sum(g[3] for g in loc.GROUPS), "entradas conferidas,", counts["adaptados"], "adaptadas")
    return report


def run(source):
    with source.open("rb") as stream:
        stream.seek(loc.QUICK)
        arc = stream.read(loc.SIZE)
    assert loc.status("OK", "  ") == "sem_texto"
    assert loc.status("OK", "TEMP") == "provisorio"
    assert loc.status("<size> <#>", "<#>") == "marcadores"
    assert loc.status("$sim:0", "$sim:1") == "marcadores"
    reject(loc.pack, ["x" * 60], 0, 16)
    reject(loc.pack, ["a\0b"], 0, 64)
    reject(loc.localize, arc[:-1], "pt-PT", {})
    reject(loc.localize, bytes([arc[0] ^ 1]) + arc[1:], "pt-PT", {})
    reject(loc.localize, arc, "pt-BR", {"entradas": {"0:10365": "Sem botão"}, "palavras": {}})
    verify(arc, "pt-PT", {})
    report = verify(arc, "pt-BR", json.loads(loc.BR.read_text("utf-8")))
    ledger = json.loads((loc.BR.parent / "revisao-final.json").read_text("utf-8"))
    pending = {f"{group['grupo']}:{n}" for group in report["grupos"] for n in group["revisar"]}
    assert set(ledger["originais_mantidos"]) == pending
    assert dict(Counter(ledger["originais_mantidos"].values())) == ledger["contagem"]
    assert ledger["perfil"] == "SLUS_216.64"


if __name__ == "__main__":
    run(Path(sys.argv[1]))
