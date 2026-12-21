"""Teste comparativo de leitura na trilha da praia até a selva, sem janela."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

FIRST = 9820
END = 10740


def run(engine, iso, work, scene, mode, prepare=False):
    folder = work / mode
    folder.mkdir()
    game = engine / "games/castaway"
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("PS2_")}
    env.update(CASTAWAY_DISC=mode, CASTAWAY_DISC_STATS="1", PS2_THREADS="1",
               PS2_HITCH_LOG="30", PS2_HITCH_PICTURES="gaps.txt")
    end = FIRST + 4 if prepare else END
    cmd = [engine / "build/native-castaway/ps2run.exe", game / "disc/SLUS_216.64",
           "--disc", iso, "--game-dir", game, "--no-record", "--memcard", folder / "teste.ps2",
           "--frames", str(end), "--load-state", scene, "--frames-dir", folder,
           "--frame-every", "200", "--frame-at", str(end - 4)]
    if prepare:
        # Coleta, descanso com o colchonete e aproximação da passagem.
        for press in ("5930:cross:8", "6220:cross:8", "6430:circle:8", "6520:cross:8",
                      "7040:cross:8", "9620:cross:8"):
            cmd += ["--press", press]
        for axis in ("9000:lx:255:69", "9069:ly:0:216", "9420:ly:0:45", "9466:lx:255:42"):
            cmd += ["--axis", axis]
        cmd += ["--save-state", f"{FIRST}:{folder}/trilha.state"]
    log = folder / "run.log"
    start = time.monotonic()
    with log.open("wb") as output:
        rc = subprocess.run(cmd, cwd=folder, env=env, stdout=output, stderr=subprocess.STDOUT,
                            timeout=75 if prepare else 30).returncode
    elapsed = time.monotonic() - start
    text = log.read_text("utf-8", errors="replace")
    stop = re.search(rf"\[ee\] stopped after {end} frames, (\d+) cycles: frame limit reached", text)
    if (rc or not stop or f"[state] loaded frame {5890 if prepare else FIRST}" not in text
            or "[disc] short read" in text or "[castaway] unexpected stop" in text):
        raise RuntimeError(f"Execução incompleta. Confira {log}")
    if prepare:
        return folder / "trilha.state"
    stats = re.search(r"reads=(\d+) hits=(\d+) bytes=(\d+) slow=(\d+) max_ms=([\d.]+) total_ms=([\d.]+)", text)
    pace = re.search(r"\[pace\] (\d+) new pictures in (\d+) refreshes", text)
    preload = re.search(r"RAM ready in ([\d.]+) ms", text)
    submits = re.search(r"\[gpu\] (\d+) submits, dispatches:", text)
    if not stats or not pace or not submits or int(pace[2]) != END - FIRST:
        raise RuntimeError(f"Métricas incompletas. Confira {log}")
    reads, hits, size, slow = map(int, stats.groups()[:4])
    if mode == "ram" and (not preload or not hits or hits != reads):
        raise RuntimeError(f"A carga não foi atendida integralmente pela RAM. Confira {log}")
    if (mode == "iso" and (preload or hits)) or size < 8 * 1024**2:
        raise RuntimeError(f"Perfil inesperado ou transição ausente. Confira {log}")
    shots = {}
    for n in [10000, 10200, 10400, 10600, END - 4]:
        name = folder / f"frame_{n:05}.ppm"
        magic, size_line, colors, rgb = name.read_bytes().split(b"\n", 3)
        w, h = map(int, size_line.split())
        if magic != b"P6" or colors != b"255" or len(rgb) != w*h*3:
            raise RuntimeError(f"Captura incorreta em {name}")
        # Os canais individuais da captura podem ter só 32 níveis.
        if n == END - 4 and len({rgb[i:i+3] for i in range(0, len(rgb), 27)}) < 128:
            raise RuntimeError(f"Imagem final sem detalhe em {name}")
        shots[n] = hashlib.sha256(rgb).hexdigest()
    if len(set(shots.values())) < 4:
        raise RuntimeError(f"Pouca variação nas capturas. Confira {log}")
    rows = (folder / "gaps.txt").read_text().splitlines()[1:]
    gaps = sorted(float(row.split()[1]) for row in rows if int(row.split()[0]) >= FIRST + 36)
    if len(gaps) < END - FIRST - 40:
        raise RuntimeError(f"Registro de intervalos incompleto em {folder}")
    print(f"{mode.upper()} | {submits[1]} envios à GPU, {reads} leituras, {hits} em RAM, {slow} acima de 4 ms, "
          f"pior leitura {stats[5]} ms, acumulado {stats[6]} ms", flush=True)
    return dict(cycles=int(stop[1]), submits=int(submits[1]), reads=reads, bytes=size, hits=hits, over_4_ms=slow,
                max_read_ms=float(stats[5]), total_read_ms=float(stats[6]), pictures=int(pace[1]),
                preload_ms=float(preload[1]) if preload else 0, elapsed_s=round(elapsed, 3),
                p95_gap_ms=gaps[math.ceil(len(gaps)*.95)-1], max_gap_ms=gaps[-1], captures=shots)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument("--iso", type=Path, required=True)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    engine, iso = args.engine.resolve(), args.iso.resolve()
    bench = engine.parent / "bench"
    trail = bench / "trilha.state"
    runs = engine.parent / "runs"
    runs.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="trilha-", dir=runs))
    print("Pasta de teste", work, flush=True)
    if args.prepare:
        if trail.exists():
            raise RuntimeError("O estado da trilha já existe. Arquivo preservado.")
        if not (bench / "praia.state").is_file():
            raise RuntimeError("Prepare o estado da praia com Testar.cmd -Ilha.")
        prepared = run(engine, iso, work, bench / "praia.state", "iso", prepare=True)
        prepared.rename(trail)
        print("Estado de teste criado em", trail)
        return 0
    if not trail.is_file():
        raise RuntimeError("Falta o estado local da trilha. Consulte TRANSICOES.md.")
    direct = run(engine, iso, work, trail, "iso")
    cached = run(engine, iso, work, trail, "ram")
    changes = [k for k in ("cycles", "reads", "bytes", "captures") if direct[k] != cached[k]]
    report = dict(first=FIRST, end=END, iso=direct, ram=cached, differences=changes, passed=not changes)
    (work / "report.json").write_text(json.dumps(report, indent=2), "utf-8")
    if changes:
        raise RuntimeError("Divergência em " + ", ".join(changes) + ". Confira report.json.")
    print("Mesmos ciclos, volume lido e cinco capturas. Pré-carga em", cached["preload_ms"], "ms.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError, subprocess.TimeoutExpired) as err:
        print("Teste interrompido.", err, file=sys.stderr)
        sys.exit(1)
