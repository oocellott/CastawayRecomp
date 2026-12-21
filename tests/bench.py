"""Comparação curta entre os perfis do Castaway, sem janela ou cartão pessoal."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import statistics
import subprocess
import sys
import tempfile

SCENES = {"praia": (5890, ["--press", "5930:cross:8"]), "sim": (4330, [])}
WARM, COUNT, TAIL = 36, 144, 8


def measure(engine, iso, folder, scene, mode):
    first, inputs = SCENES[scene]
    start = first + WARM
    end = start + COUNT + TAIL
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("PS2_")}
    env.update(CASTAWAY_PROFILE=mode, PS2_THREADS="1", PS2_TIME=f"{start},{COUNT}")
    game = engine / "games/castaway"
    folder.mkdir()
    state = engine.parent / "bench" / (scene + ".state")
    args = [engine / "build/native-castaway/ps2run.exe", game / "disc/SLUS_216.64",
            "--disc", iso, "--game-dir", game, "--load-state", state,
            "--memcard", folder / "teste.ps2", "--no-record", "--frames", str(end),
            "--frames-dir", folder, "--frame-every", "60", "--frame-at", str(end-4), *inputs]
    log = folder / "run.log"
    with log.open("wb") as stream:
        rc = subprocess.run(args, cwd=folder, env=env, stdout=stream, stderr=subprocess.STDOUT,
                            timeout=25).returncode
    text = log.read_text(encoding="utf-8", errors="replace")
    timing = re.search(rf"\[time\] frames {start}-{start+COUNT}: ([\d.]+) ms per frame", text)
    stop = re.search(rf"\[ee\] stopped after {end} frames, (\d+) cycles: frame limit reached", text)
    actual = re.search(r"\[gpu\] graphics API: ([^(]+) \(", text)
    expected = "Vulkan" if mode == "vulkan16" else "Direct3D 12"
    if (rc or not stop or not timing or not actual or actual[1] != expected
            or f"[state] loaded frame {first}" not in text
            or (mode == "vulkan16" and "16x16 raster tiles" not in text)):
        raise RuntimeError(f"Execução incompleta ou perfil indisponível. Veja {log}")
    captures = {}
    for file in sorted(folder.glob("frame_*.ppm")):
        magic, size, maximum, rgb = file.read_bytes().split(b"\n", 3)
        w, h = map(int, size.split())
        if (magic != b"P6" or maximum != b"255" or len(rgb) != w*h*3
                or not rgb or rgb == rgb[:3]*(w*h)):
            raise RuntimeError(f"Captura inválida em {file}")
        captures[file.name] = (size, rgb)
    if len(captures) < 3 or len({x[1] for x in captures.values()}) < 2:
        raise RuntimeError(f"Poucas imagens ou imagem parada em {folder}")
    print(f"{scene:6} {mode:9} {timing[1]} ms por atualização", flush=True)
    return {"ms": float(timing[1]), "api": actual[1], "cycles": int(stop[1]),
            "frames": {f: hashlib.sha256(v[1]).hexdigest() for f, v in captures.items()}}, captures


def compare(a, b):
    if a.keys() != b.keys() or any(a[k][0] != b[k][0] for k in a):
        raise RuntimeError("As capturas não têm as mesmas dimensões ou numeração.")
    changed = pixels = peak = 0
    for key, (_, rgb) in a.items():
        other = b[key][1]
        pixels += len(rgb) // 3
        if rgb != other:
            changed += sum(rgb[i:i+3] != other[i:i+3] for i in range(0, len(rgb), 3))
            peak = max(peak, max(abs(x-y) for x, y in zip(rgb, other)))
    return {"pixels": pixels, "different": changed, "peak_channel_delta": peak}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument("--iso", type=Path, required=True)
    parser.add_argument("--repeat", type=int, choices=(1, 2, 3), default=1)
    args = parser.parse_args()
    engine = args.engine.resolve()
    states = engine.parent / "bench"
    if any(not (states / (s + ".state")).is_file() for s in SCENES):
        print("Faltam as cenas locais. Testar.cmd -Ilha as cria durante o teste de partida.")
        return 2
    runs = engine.parent / "runs"
    runs.mkdir(exist_ok=True)
    out = Path(tempfile.mkdtemp(dir=runs, prefix="medicao-"))
    print("Relatório e capturas em", out, flush=True)
    result = {"warmup": WARM, "measured": COUNT, "tail": TAIL, "repetitions": args.repeat,
              "scenes": {s: [] for s in SCENES}, "summary": {}}
    for i in range(args.repeat):
        for j, scene in enumerate(SCENES):
            profiles = ["original", "vulkan16"]
            if (i+j) % 2:
                profiles.reverse()
            data, imgs = {}, {}
            for mode in profiles:
                folder = out / f"{scene}-{i+1}-{mode}"
                data[mode], imgs[mode] = measure(engine, args.iso.resolve(), folder, scene, mode)
            if data["original"]["cycles"] != data["vulkan16"]["cycles"]:
                raise RuntimeError("As execuções terminaram em ciclos diferentes.")
            data["comparison"] = compare(imgs["original"], imgs["vulkan16"])
            result["scenes"][scene].append(data)
    for scene, rows in result["scenes"].items():
        before, after = (statistics.median(r[m]["ms"] for r in rows) for m in ("original","vulkan16"))
        reduction = round(100 * (1 - after/before), 1)
        result["summary"][scene] = dict(original_ms=before, vulkan16_ms=after, reduction_pct=reduction)
        print(f"{scene} | {before:.2f} para {after:.2f} ms | redução de {reduction}%")
    (out/"report.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("Tempo de processamento sem limite de velocidade. Confira as imagens no relatório local.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
