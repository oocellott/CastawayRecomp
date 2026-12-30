"""Alterações locais da revisão fixada em config/SLUS-21664.json."""
import hashlib
from pathlib import Path
import sys
import tempfile


# O perfil é definido por processo. A opção explícita PS2_GPU_BACKEND continua prioritária.
CHANGES = {
    "gs/gpu/gs.wgsl": (
        "ad4ff4e6b74f0631977a89d77e3d983b075e9f74f250f7170877ccd0d0a8aca0",
        [
            ("fn shade_at(p: u32, s: Setup, x: i32, y: i32, k: u32, px: f32, py: f32) {",
             """fn shade_at(p: u32, s: Setup, x: i32, y: i32, k: u32, sample_x: f32, sample_y: f32) {
    var px = sample_x;
    var py = sample_y;
    let kind_ui = data[p + 1u] & 0xFFu;
    let depth_ui = data[p + 24u];
    let flat_ui = kind_ui == 1u || (kind_ui == 0u && fat(p + 25u) == 0.0 && fat(p + 26u) == 0.0);
    // Indexed, flat UI pieces can expose thin seams between atlas tiles at higher scales.
    // Use native pixel coverage for these pieces while retaining interior texture detail.
    if (SCALE > 1u && flat_ui && (data[p + 1u] & 0x100u) == 0u &&
        depth_ui >= 0xFE00u && depth_ui <= 0xFFFFu && has(s, F_TME) &&
        (s.tpsm == 0x13u || s.tpsm == 0x14u)) {
        px = f32(x);
        py = f32(y);
    }
"""),
            ("            if (rect && EDGE_CLAMP && !upscaled_source) {",
             """            // Blend back to subpixel texture coordinates away from rectangle edges.
            let ui_adaptive = SCALE > 1u && rect && !upscaled_source &&
                data[p + 24u] >= 0xFE00u && data[p + 24u] <= 0xFFFFu &&
                (s.tpsm == 0x13u || s.tpsm == 0x14u);
            if (ui_adaptive) {
                let ex = min(abs(sample_x - rx0), abs(sample_x - rx1));
                let ey = min(abs(sample_y - ry0), abs(sample_y - ry1));
                let centre = 0.5 / f32(SCALE) - 0.5;
                qx = mix(cx, sample_x + centre, smoothstep(0.0, 1.5, ex));
                qy = mix(cy, sample_y + centre, smoothstep(0.0, 1.5, ey));
            }
            if (rect && EDGE_CLAMP && !upscaled_source) {"""),
        ],
    ),
    "gs/gs.cpp": (
        "95560a9d38d8d65e0d8d592020f060b37660dc93411c87078c4fa7d51e7f8b94",
        [
            ('#include "gs.hpp"', '#include "gs.hpp"\n\nnamespace ps2 { bool widescreen_active(); }'),
            ("[[gnu::always_inline]] static inline void kick(bool draw) {",
             Path(__file__).with_name("hud.inc").read_text("utf-8").strip()
             + "\n\n[[gnu::always_inline]] static inline void kick(bool draw) {"),
            ("""            if (cpu_raster()) raster::draw(s, s.queue, needed);
#ifdef PS2_GPU
            if (gpu_on()) gpu::draw(s, s.queue, needed);
#endif""",
             """            const int kind = castaway_hud_kind(s, s.queue, needed);
            Vertex adjusted[3];
            const Vertex *vertices = s.queue;
            std::uint64_t saved_scissor = 0;
            Context *ctx = nullptr;
            if (kind) {
                const std::uint64_t attr = (s.prmodecont & 1u) ? s.prim : ((s.prim & 7u) | (s.prmode & ~7ull));
                ctx = &s.ctx[(attr >> 9) & 1u];
                const int center = static_cast<int>(ctx->xyoffset & 0xffffu) + 320 * 16;
                for (int i = 0; i < needed; ++i) {
                    adjusted[i] = s.queue[i];
                    adjusted[i].x = center + (static_cast<int>(s.queue[i].x & 0xffffu) - center) * 3 / 4;
                }
                vertices = adjusted;
                if (kind == 2) {
                    saved_scissor = ctx->scissor;
                    const std::uint64_t x0 = (320 + 3 * 50) / 4, x1 = (320 + 3 * 111) / 4 - 1;
                    ctx->scissor = (saved_scissor & ~0x07ff07ffull) | x0 | (x1 << 16);
                    ++g_setup_generation;
                }
            }
            if (cpu_raster()) raster::draw(s, vertices, needed);
#ifdef PS2_GPU
            if (gpu_on()) gpu::draw(s, vertices, needed);
#endif
            if (kind == 2) { ctx->scissor = saved_scissor; ++g_setup_generation; }"""),
            ('std::uint32_t g_present_frame = 0;',
             'std::uint32_t g_present_frame = 0;\nstd::uint32_t g_present_pictures = 0;'),
            ('std::uint32_t present_frame() { return g_present_frame; }',
             'std::uint32_t present_frame() { return g_present_frame; }\nstd::uint32_t present_pictures() { return g_present_pictures; }'),
            ('queue::post(queue::kPresent, static_cast<std::uint32_t>(frame_count()), 0, &regs, sizeof regs);',
             '''const std::uint64_t flips = kernel::pace_pictures(), refreshes = kernel::pace_refreshes(), copies = kernel::pace_copies();
    const std::uint64_t pictures = flips && flips * 8 >= refreshes ? flips : copies;
    queue::post(queue::kPresent, static_cast<std::uint32_t>(frame_count()), static_cast<std::uint32_t>(pictures), &regs, sizeof regs);'''),
            ('            g_present_frame = h.arg0;',
             '            g_present_frame = h.arg0;\n            g_present_pictures = h.arg1;'),
        ],
    ),
    "gs/gs.hpp": (
        "ce4ac466fe0e961f6162c7b4e360d6b6f438e38d8967b69bb95fccc34c9c6349",
        [('std::uint32_t present_frame();  // the emulation frame the picture that is being presented belongs to (drawing thread)',
          'std::uint32_t present_frame();  // the emulation frame the picture that is being presented belongs to (drawing thread)\nstd::uint32_t present_pictures();')],
    ),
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
        [('void apply_patches(bool boot) {',
          'std::atomic<bool> g_castaway_wide{false};\n\nvoid apply_patches(bool boot) {'),
         ('    if (g_other_program) return;   // the patches are for the boot program\'s memory',
          '    g_castaway_wide.store(g_options.widescreen, std::memory_order_relaxed);\n    if (g_other_program) return;   // the patches are for the boot program\'s memory'),
         ('bool widescreen_wanted() {', 'bool widescreen_active() { return g_castaway_wide.load(std::memory_order_relaxed); }\n\nbool widescreen_wanted() {'),
         ('#include "ps2/disc.hpp"', '#include "ps2/disc.hpp"\nnamespace ps2::disc { void castaway_report(); }'),
         ('    std::fprintf(stderr, "[ee] stopped after', '    disc::castaway_report();\n    std::fprintf(stderr, "[ee] stopped after'),
         ('g_halt_reason.c_str());\n    return 0;',
          '''g_halt_reason.c_str());
    if (!os::env("CASTAWAY_PROFILE").empty() && g_halt_reason != "window closed" &&
        g_halt_reason != "quit from the quick menu" && g_halt_reason != "Exit" &&
        g_halt_reason != "frame limit reached") {
        std::fprintf(stderr, "[castaway] unexpected stop: %s\\n", g_halt_reason.c_str());
        return 3;
    }
    return 0;'''),
         ('std::uint64_t frames_run() { return g_frames; }',
          'std::uint64_t frames_run() { return g_frames; }\nstd::uint32_t pictures_shown() { return gs::present_pictures(); }')],
    ),
}


WIDE_ORIGINAL = b'[ ! -f "$game/toggles.txt" ] || toggles=(--toggles "$game/toggles.txt")'
WIDE_CASTAWAY = b'''# SLUS-21664 projection constants. FFFFFFFF selects the host widescreen switch.
if [ "$name" = castaway ] && [ ${#pnach[@]} -eq 0 ]; then
  printf '%s\\n' '00433B00 3C013FE3 FFFFFFFF 1' '00433B04 34218E2A FFFFFFFF 1' > "$game/toggles.txt"
fi
''' + WIDE_ORIGINAL


def secure_port(current_port):
    # O Windows usa a ISO original diretamente. Evita criar um hard link
    # para um arquivo cujo controle de acesso pertence a outra pasta.
    old = b'ln "$image" "$iso" 2> /dev/null || iso=$image'
    new = b'iso=$image'
    current_port = current_port.replace(WIDE_CASTAWAY, WIDE_ORIGINAL)
    original_port = current_port.replace(new, old) if old not in current_port else current_port
    if hashlib.sha256(original_port).hexdigest() != "35b714bb1e8f9444b99a6259e5f3dbe3ae339b616386710f2f8034326a079d2c":
        raise RuntimeError("Revisão incompatível de port.sh. Arquivos preservados.")
    return original_port.replace(old, new).replace(WIDE_ORIGINAL, WIDE_CASTAWAY)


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
        if name == "system.cpp":
            # Aceita a alteração de tela ampla da preparação local anterior.
            source = source.replace(
                b"bool widescreen_active() { return g_options.widescreen; }\n\nbool widescreen_wanted() {",
                b"bool widescreen_wanted() {",
            )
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
