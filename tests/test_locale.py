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
            if code == "pt-BR" and key in {"3:595", "3:621", "3:622"}:
                assert "salvar" in result.lower()
                if key != "3:595":
                    assert "<#>" in result
            if code == "pt-BR" and key in {"0:3341", "0:3344", "0:3347"}:
                assert result == "Fogueira"
            if code == "pt-BR" and key == "0:5074":
                assert "obra-prima" in result
            if code == "pt-BR" and key == "3:1708":
                assert "suas Sims" in result and "macacão" in result
            if code == "pt-BR" and key == "0:10388":
                assert "<BUTTON_11>" in result and "Nunchuk" not in result
            if code == "pt-BR" and key == "3:1386":
                assert result == "Sobrenome"
            if code == "pt-BR" and key == "3:1855":
                assert "navegar" in result
            if code == "pt-BR" and key == "3:666":
                assert "1 e 2" in result and "1138 KB" in result
            if code == "pt-BR" and key == "3:1735":
                assert all(word in result for word in ("habilidades", "amigos", "humor"))
            if code == "pt-BR" and key == "3:1939":
                assert result == "Requisitos"
            if code == "pt-BR" and key in {"0:6182", "0:6223", "0:6228"}:
                assert result == "Inspecionar"
            if code == "pt-BR" and key == "0:7578":
                assert "barra_de_ambiente" in result
            if code == "pt-BR" and key in {"0:5478", "0:5479", "0:7252", "0:7253", "0:7255", "0:7256", "0:7257", "0:7258"}:
                assert result.startswith("+1 em habilidade.../")
            if code == "pt-BR" and key == "0:7284":
                assert result == "Quero.../Materiais de fabricação"
            if code == "pt-BR" and key == "3:1873":
                assert "janotas pela janela" in result
            if code == "pt-BR" and key == "0:4414":
                assert result == "Arbusto desconhecido"
            if code == "pt-BR" and key == "0:7489":
                assert "seletor de Sims" in result and "<COLOR_FF0B0077>" in result
            if code == "pt-BR" and key == "3:1879":
                assert "pouca esperança" in result
            if code == "pt-BR" and key in {"3:2082", "3:2084"}:
                assert result.startswith("Terreno residencial ")
            if code == "pt-BR" and key in {"3:110", "3:115"}:
                assert result == "Selva da Rocha do Crânio"
            if code == "pt-BR" and key in {"3:116", "3:121", "3:122", "3:127"}:
                assert result == ("Planícies do Rio Oeste" if key in {"3:116", "3:121"} else "Planícies do Rio Leste")
            if code == "pt-BR" and key in {"0:7436", "0:7476", "3:1876"}:
                assert "planícies do rio" in result
            if code == "pt-BR" and key in {"3:140", "3:145"}:
                assert result == "Enseada dos Piratas"
            if code == "pt-BR" and key == "3:1922":
                assert "imediata dela" in result
            if code == "pt-BR" and key in {"0:3705", "0:3708"}:
                assert result == "Penhasco da praia"
            if code == "pt-BR" and key in {"0:3785", "0:3788"}:
                assert result == "Túnel do Crânio"
            if code == "pt-BR" and key == "0:6200":
                assert result == "Remover arbustos espinhosos"
            if code == "pt-BR" and key == "0:9062":
                assert "comida ou amiga" in result
            if code == "pt-BR" and key in {"0:8992", "0:8993"}:
                assert result == "Continuar a construir a canoa"
            if code == "pt-BR" and key in {"0:8995", "0:8996"}:
                assert result == "Continuar a construir a jangada"
            if code == "pt-BR" and key == "3:1886":
                assert result == "Plantar uma cultura"
            if code == "pt-BR" and key == "0:8617":
                assert all(token in result for token in ("$FoodName", "$Local:0", "$Local:1", "$Local:2"))
            if code == "pt-BR" and key in {"0:2011", "0:2013"}:
                assert "Top de Cipós" in result
            if code == "pt-BR" and key in {"0:2253", "0:2255", "0:2257", "0:2259", "0:2747", "0:2749", "0:2751", "0:2753", "0:2755"}:
                assert "barracos" in result and "cabanas" in result
            if code == "pt-BR" and key == "0:3888":
                assert result == "Toranja"
            if code == "pt-BR" and key == "0:3834":
                assert result == "Pimentão"
            if code == "pt-BR" and key == "0:2149":
                assert "biquíni" in result
            if code == "pt-BR" and key == "0:10395":
                assert "câmera" in result and "<BUTTON_19>" in result and "<BUTTON_1A>" in result
            if code == "pt-BR" and key == "0:10377":
                assert "<BUTTON_1C>" in result and "<BUTTON_1B>" in result
            if code == "pt-BR" and key == "3:1745":
                assert "Preencher cômodo" in result and "<BUTTON_0C>" in result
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
