"""Teste de execução com um cartão novo e logs locais. Requer apenas Python 3."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import zlib


def save_png(file, w, h, rgb):
    """Preserva os pixels RGB da captura PPM para visualização no Windows."""
    def chunk(kind, payload):
        crc = zlib.crc32(kind + payload)
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", crc)

    pixels = b"".join(b"\0" + rgb[i:i+3*w] for i in range(0, len(rgb), 3*w))
    header = struct.pack(">2I5B", w, h, 8, 2, 0, 0, 0)
    encoded = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
               + chunk(b"IDAT", zlib.compress(pixels, 2)) + chunk(b"IEND", b""))
    file.with_suffix(".png").write_bytes(encoded)


def inspect_frame(file):
    with file.open("rb") as picture:
        if picture.readline().strip() != b"P6":
            raise ValueError(file.name)
        w, h = map(int, picture.readline().split())
        if picture.readline().strip() != b"255":
            raise ValueError(file.name)
        rgb = picture.read()
    if len(rgb) != w * h * 3:
        raise ValueError("Captura incompleta em " + file.name)
    save_png(file, w, h, rgb)
    return {"frame": int(file.stem.split("_")[1]), "width": w, "height": h,
            "has_detail": rgb != rgb[:3] * (w*h), "sha256": hashlib.sha256(rgb).hexdigest()}


def scene_capture(engine, scene, frame):
    if os.environ.get("CASTAWAY_TEXT"):
        return []  # Os estados de referência precisam usar as tabelas originais.
    # Reutilizar os trechos já disponíveis, sem trocar os estados de referência a cada teste.
    folder = engine.parent / "bench"
    folder.mkdir(exist_ok=True)
    state = folder / (scene + ".state")
    if state.exists():
        return []
    return ["--save-state", f"{frame}:{state}"]


def run():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", required=True, type=Path)
    ap.add_argument("--iso", required=True, type=Path)
    ap.add_argument("--frames", type=int, default=2400)
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--press", action="append", default=[])
    ap.add_argument("--every", type=int, default=150)
    ap.add_argument("--island", action="store_true")
    ap.add_argument("--patches", type=Path, help="Arquivo de patches do runtime")
    args = ap.parse_args()
    engine = args.engine.resolve()
    runs = engine.parent / "runs"
    runs.mkdir(exist_ok=True)
    out = Path(tempfile.mkdtemp(prefix="ilha-" if args.island else "boot-", dir=runs))
    print("Pasta de teste", out, flush=True)
    card = out / "teste.ps2"
    formatter = engine / "scripts/mcformat.py"
    subprocess.run([sys.executable, "-I", formatter, card], check=True)
    if not args.island:
        return stage(args, out, card, patches=args.patches)
    original = hashlib.sha256(card.read_bytes()).digest()
    args.frames, args.every = 6400, 400
    args.press = [
        "1080:start:15", "1380:cross:8", "1740:cross:8", "2040:cross:8",
        "2260:down:8", "2430:cross:10", "2690:down:8", "2800:cross:8",
        "3330:cross:8", "3790:down:8", "3930:down:8", "4060:cross:8",
        "4410:cross:8", "4560:down:8", "4600:down:8", "4640:down:8",
        "4680:down:8", "4740:cross:8", "4990:right:8", "5030:right:8",
        "5070:right:8", "5140:cross:8", "5350:cross:8", "5600:cross:8", "6060:cross:8"]
    if stage(args, out / "salvar", card, scene_capture(engine, "sim", 4330), args.patches):
        return 1
    check = subprocess.run([sys.executable, "-I", formatter, "check", card],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (out / "cartao.log").write_bytes(check.stdout)
    if (check.returncode or b"BASLUS-21664" not in check.stdout
            or original == hashlib.sha256(card.read_bytes()).digest()):
        print("A estrutura do save não foi confirmada. Veja cartao.log e as capturas.")
        return 1
    print("Save encontrado. Reiniciando o jogo com o cartão de teste.", flush=True)
    args.press = [
        "1080:start:15", "1380:cross:8", "1740:cross:8", "2130:cross:8", "2480:cross:8",
        "3000:start:10", "3380:cross:10", "3830:start:8", "4400:cross:8",
        "5050:down:8", "5160:cross:8", "5460:cross:8", "5660:cross:8",
        "5930:cross:8", "6220:cross:8"]
    return stage(args, out / "carregar", card, ["--axis", "5550:lx:255:110",
                 "--axis", "5730:ly:0:110", "--frame-at", "5900", "--frame-at", "6100",
                 *scene_capture(engine, "praia", 5890)], args.patches)


def stage(args, out, card, extra=(), patches=None):
    out.mkdir(exist_ok=True)
    engine = args.engine.resolve()
    game = engine / "games/castaway"
    exe = engine / "build/native-castaway/ps2run.exe"
    cmd = [exe, game / "disc/SLUS_216.64", "--disc", args.iso.resolve(),
           "--game-dir", game, "--memcard", card, "--no-record",
           "--misses", out / "misses.txt", "--frames", str(args.frames),
           "--frames-dir", out, "--frame-every", str(min(args.every, args.frames)),
           "--frame-at", str(args.frames-1), *extra]
    if patches is not None:
        cmd.extend(["--patches", patches.resolve()])
    for press in args.press:
        cmd.extend(["--press", press])
    log = out / "boot.log"
    with log.open("wb") as stream:
        try:
            rc = subprocess.run(cmd, stdout=stream, stderr=subprocess.STDOUT,
                                timeout=args.timeout, cwd=out).returncode
        except subprocess.TimeoutExpired:
            rc = "timeout"
    text = log.read_text(encoding="utf-8", errors="replace")
    stop = re.search(r"\[ee\] stopped after (\d+) frames, (\d+) cycles: (.*)", text)
    frames = int(stop[1]) if stop else 0
    reason = stop[3].strip() if stop else "sem registro de encerramento"
    shots = [inspect_frame(path) for path in sorted(out.glob("frame_*.ppm"))]
    visible = sum(shot["has_detail"] for shot in shots)
    localized = "[castaway] QUICKDAT localized, 6 text blocks" in text
    ok = (rc == 0 and frames >= args.frames and reason == "frame limit reached" and visible > 0
          and localized == bool(os.environ.get("CASTAWAY_TEXT")))
    report = dict(exit_code=rc, target=args.frames, frames=frames, reason=reason,
                  presses=args.press, detailed_images=visible, captures=shots, localized=localized, passed=ok)
    (out / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"{frames}/{args.frames} atualizações | {reason} | {visible}/{len(shots)} imagens com variação de cor")
    print("Confira visualmente as telas nos PNGs de", out.name, flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(run())
