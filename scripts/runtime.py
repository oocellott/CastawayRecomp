"""Alterações locais da revisão fixada em config/SLUS-21664.json."""
import hashlib
from pathlib import Path
import sys
import tempfile


# O perfil é definido por processo. A opção explícita PS2_GPU_BACKEND continua prioritária.
CHANGES = {
    "disc.cpp": (
        "94da1cc8f265fcdae8c726120e64d3e546684f4c64d6b3032d058af435992ea5",
        [
            ("#include <string_view>", """#include <string_view>
#include <memory>
#include <chrono>
#ifdef _WIN32
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#endif"""),
            ("void self_check();",
             "void self_check();\n\n" + Path(__file__).with_name("disc_cache.inc").read_text("utf-8").strip()),
            ("    if (previous) std::fclose(previous);",
             "    if (previous) std::fclose(previous);\n    if (opened) {\n        castaway_preload();\n        castaway_measure();\n    }"),
            ("bool open(const std::string &path) {",
             Path(__file__).with_name("locale.inc").read_text("utf-8").strip()
             + "\n\nbool open(const std::string &path) {"),
            ("        castaway_measure();", '''        if (!castaway_text()) {
            std::fprintf(stderr, "[castaway] invalid language pack\\n");
            return false;
        }
        castaway_measure();'''),
            ("bool is_open() { return static_cast<bool>(g_reader); }",
             r'''bool is_open() { return static_cast<bool>(g_reader); }

void castaway_report() {
    if (os::env("CASTAWAY_DISC_STATS").empty()) return;
    std::fprintf(stderr, "[castaway] reads=%llu hits=%llu bytes=%llu slow=%llu max_ms=%.4f total_ms=%.4f\n",
        static_cast<unsigned long long>(disc_stats.reads), static_cast<unsigned long long>(disc_stats.hits),
        static_cast<unsigned long long>(disc_stats.bytes), static_cast<unsigned long long>(disc_stats.slow),
        disc_stats.max_ms, disc_stats.total_ms);
}'''),
        ],
    ),
    "gs/gpu/gpu.cpp": (
        "c7925e5654a6a8e399c065f3b6bf8de1513f3f5b270fe5cc67f00b1f7ea064b0",
        [
            ('    while (!g_cache_ring.empty() && g_cache_ring.front().offset < g_cache_head + words)',
             '''    // Until the ring wraps, the oldest texture lies *behind* the write head.
    // Evict only the old tail that would overlap this allocation. Keep the
    // existing serial check so an in-flight texture cannot be overwritten.
    static const bool keep_uploads = os::env("CASTAWAY_PROFILE") == "vulkan16" &&
                                     os::env("CASTAWAY_KEEP_UPLOADS") != "0";
    while (!g_cache_ring.empty() && (!keep_uploads || g_cache_ring.front().offset >= g_cache_head) &&
           g_cache_ring.front().offset < g_cache_head + words)'''),
            ('    std::vector<Try> order;',
             '''    const bool castaway_vulkan = os::env("CASTAWAY_PROFILE") == "vulkan16";
    std::vector<Try> order;'''),
            ('if (hw::enabled()) {  // PS2_GPU_HW=1:',
             'if (castaway_vulkan || hw::enabled()) {  // PS2_GPU_HW=1:'),
            ('hw::enabled() ? " with PS2_GPU_HW=1" :',
             'castaway_vulkan ? " with Castaway profile" : hw::enabled() ? " with PS2_GPU_HW=1" :'),
            ('    if (const int tile = std::atoi(os::env("PS2_TILE").c_str());',
             '''    if (castaway_vulkan && !forced && std::string(chosen->name) == "Vulkan" &&
        g_scale == 1 && !hw::enabled() && os::env("PS2_TILE").empty()) {
        g_tile = 16;
        std::fprintf(stderr, "[castaway] Vulkan 1x, 16x16 raster tiles\\n");
    }
    if (const int tile = std::atoi(os::env("PS2_TILE").c_str());'''),
        ],
    ),
    "system.cpp": (
        "6b938b4170fb5c5ecedc265f503a43b5bd01af2b45ff0a69daf201562f93a0a4",
        [('#include "ps2/disc.hpp"', '#include "ps2/disc.hpp"\nnamespace ps2::disc { void castaway_report(); }'),
         ('    std::fprintf(stderr, "[ee] stopped after', '    disc::castaway_report();\n    std::fprintf(stderr, "[ee] stopped after'),
         ('g_halt_reason.c_str());\n    return 0;',
          '''g_halt_reason.c_str());
    if (!os::env("CASTAWAY_PROFILE").empty() && g_halt_reason != "window closed" &&
        g_halt_reason != "quit from the quick menu" && g_halt_reason != "Exit" &&
        g_halt_reason != "frame limit reached") {
        std::fprintf(stderr, "[castaway] unexpected stop: %s\\n", g_halt_reason.c_str());
        return 3;
    }
    return 0;''')],
    ),
}


def secure_port(current_port):
    # O Windows usa a ISO original diretamente. Evita criar um hard link
    # para um arquivo cujo controle de acesso pertence a outra pasta.
    old = b'ln "$image" "$iso" 2> /dev/null || iso=$image'
    new = b'iso=$image'
    original_port = current_port.replace(new, old) if old not in current_port else current_port
    if hashlib.sha256(original_port).hexdigest() != "35b714bb1e8f9444b99a6259e5f3dbe3ae339b616386710f2f8034326a079d2c":
        raise RuntimeError("Revisão incompatível de port.sh. Arquivos preservados.")
    return original_port.replace(old, new)


def prepare(root):
    writes = []
    port = root / "scripts" / "port.sh"
    current_port = port.read_bytes()
    patched_port = secure_port(current_port)
    if current_port != patched_port:
        writes.append((port, patched_port))
    for name, (digest, edits) in CHANGES.items():
        path = root / "runtime" / "src" / name
        current = path.read_bytes()
        source = current
        for before, after in reversed(edits):
            source = source.replace(after.encode(), before.encode())
        if hashlib.sha256(source).hexdigest() != digest:
            raise RuntimeError(f"Revisão incompatível ou edição local em {name}. Arquivos preservados.")
        for before, after in edits:
            if source.count(before.encode()) != 1:
                raise RuntimeError(f"Ponto de alteração ambíguo em {name}.")
            source = source.replace(before.encode(), after.encode())
        if source != current:
            writes.append((path, source))
    for path, data in writes:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            stream.write(data)
        Path(stream.name).replace(path)
    print(f"Castaway Recomp | runtime verificado, {len(writes)} arquivo(s) atualizado(s).")


if __name__ == "__main__":
    prepare(Path(sys.argv[1]).resolve())
