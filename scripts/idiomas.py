"""Monta as tabelas locais de texto a partir do disco SLUS_216.64."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import tempfile

QUICK = 1406442 * 2048
SIZE = 18238017
DIGEST = "a3cd45a65990c47b5af7a55a5d8ed427f4dfed5b3b59a1fa509945e3adfddafa"
# Início do grupo, início da coluna americana, bytes disponíveis, número de textos.
GROUPS = [(16, 1671628, 823830, 12699), (14089964, 14093340, 6696, 104),
          (14170636, 14218656, 584, 30), (14229112, 14288828, 220126, 2782),
          (17234880, 17250424, 76756, 624), (18209560, 18216712, 436, 16)]
HEADER = b"CWLNG001"
BR = Path(__file__).resolve().parents[1] / "idiomas/pt-BR.json"
MARKUP = re.compile(r"(<[^<>\r\n]+>|\$[A-Za-z]+(?::\d+)?|%[-+0-9.]*[sdif])")


def controls(text):
    # A coluna portuguesa pode quebrar as linhas e repetir cores ou fontes.
    return Counter(t for t in MARKUP.findall(text)
                   if not t.startswith(("<COLOR_", "<FONT_")) and t != "<unused>")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read_column(arc, group, language):
    base, offset, length, count = GROUPS[group]
    prefix = struct.unpack_from("<I", arc, base + 8)[0]
    size, pos, n = struct.unpack_from("<III", arc, base + 24 * language)
    check(size == 24 and base + pos + n <= len(arc), "Índice de texto inválido.")
    if language == 1:
        check((base + pos, n) == (offset, length), "A coluna original não corresponde ao perfil.")
    data = arc[base + pos:base + pos + n]
    starts = [x - prefix for x in struct.unpack_from(f"<{count}I", data)] + [n]
    check(starts[0] == count * 4, "Contagem de textos diferente da esperada.")
    result = []
    for a, b in zip(starts, starts[1:]):
        check(a % 2 == 0 and a < b <= n and data[b-2:b] == b"\0\0", "Texto sem terminador.")
        result.append(data[a:b-2].decode("utf-16le"))
    return prefix, result


def pack(texts, prefix, length):
    # A tabela aponta para strings terminadas em zero. Compartilhar cópias
    # idênticas mantém os endereços dentro do espaço reservado pela edição US.
    raw = bytearray(len(texts) * 4)
    seen = {}
    for idx, text in enumerate(texts):
        check("\0" not in text, f"Caractere nulo na entrada {idx}.")
        if text not in seen:
            seen[text] = prefix + len(raw)
            raw.extend(text.encode("utf-16le") + b"\0\0")
        struct.pack_into("<I", raw, idx * 4, seen[text])
    check(len(raw) <= length, f"Limite de {length} bytes excedido em {len(raw) - length}.")
    return raw.ljust(length, b"\0")


def status(en, pt):
    if not en.strip():
        return "vazio_original"
    if not pt.strip():
        return "sem_texto"
    if pt.strip().upper() == "TEMP" or pt.lstrip().lower().startswith(("missing string:", "[temp]", "temp ")):
        return "provisorio"
    if controls(en) != controls(pt):
        return "marcadores"
    return "identico" if en == pt else "portugues"


def localize(arc, language, rules):
    check(language in ("pt-PT", "pt-BR"), "Idioma desconhecido.")
    check(len(arc) == SIZE and hashlib.sha256(arc).hexdigest() == DIGEST,
          "O arquivo QUICKDAT.ARC não corresponde à edição USA/Canada.")
    br = language == "pt-BR"
    words = rules["palavras"] if br else {}
    edits = dict(rules["entradas"]) if br else {}
    pattern = None
    if words:
        pattern = re.compile(r"(?<![^\W_])(?:" + "|".join(map(re.escape, sorted(words, key=len, reverse=True))) + r")(?![^\W_])")
    data = bytearray(HEADER)
    total, report = Counter(), []
    for index, (_, offset, length, count) in enumerate(GROUPS):
        prefix, english = read_column(arc, index, 1)
        _, portuguese = read_column(arc, index, 14)
        texts, pending = [], []
        stats = Counter()
        for n, (en, pt) in enumerate(zip(english, portuguese)):
            code = f"{index}:{n}"
            kind = status(en, pt)
            stats[kind] += 1
            valid = kind in ("identico", "portugues")
            base = pt if valid else en
            final = base
            if code in edits:
                final = edits.pop(code).replace("\n", "\r\n")
                check(bool(en.strip() and final.strip()), f"Entrada vazia em {code}.")
                check(Counter(MARKUP.findall(en)) == Counter(MARKUP.findall(final)),
                      f"Marcadores de texto diferentes em {code}.")
            elif pattern and valid:
                parts = MARKUP.split(pt)
                for j in range(0, len(parts), 2):
                    parts[j] = pattern.sub(lambda m: words[m[0]], parts[j])
                final = "".join(parts)
            if final != base:
                check(controls(en) == controls(final),
                      f"Marcadores de controle diferentes em {code}.")
                stats["adaptados"] += 1
            elif not valid and en.strip():
                pending.append(n)
            texts.append(final)
        stats["originais_nao_vazios"] = count - stats["vazio_original"]
        stats["mantidos_por_lacuna"] = len(pending)
        total.update(stats)
        report.append({"grupo": index, "contagem": dict(stats), "revisar": pending})
        data.extend(pack(texts, prefix, length) if texts != english else arc[offset:offset+length])
    check(not edits, f"IDs de texto desconhecidos: {list(edits)[:4]}")
    return data, {"idioma": language, "contagem": dict(total), "grupos": report}


def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        stream.write(data)
    Path(stream.name).replace(path)


def prepare(iso, folder, language):
    with iso.open("rb") as stream:
        stream.seek(QUICK)
        arc = stream.read(SIZE)
    rules = json.loads(BR.read_text("utf-8")) if language == "pt-BR" else {}
    data, report = localize(arc, language, rules)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (language + ".bin")
    if not path.exists() or path.read_bytes() != data:
        atomic(path, data)
    atomic(path.with_suffix(".json"), json.dumps(report, indent=2).encode("utf-8"))
    print(f"Castaway | {language} | {report['contagem'].get('adaptados', 0)} entradas adaptadas")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("iso", type=Path)
    ap.add_argument("folder", type=Path)
    ap.add_argument("language", choices=("pt-PT", "pt-BR"))
    args = ap.parse_args()
    try:
        prepare(args.iso, args.folder, args.language)
    except (OSError, ValueError, KeyError, struct.error) as error:
        sys.exit(f"Falha ao preparar o idioma. {error}")
