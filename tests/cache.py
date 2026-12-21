"""Verifica limites e descarte do cache com dados sintéticos, sem abrir o jogo."""
from pathlib import Path
import subprocess
import sys
import tempfile

# Extrai as funções já aplicadas. Simula a GPU, a memória disponível e uma
# imagem pequena. Mantém os algoritmos de inserção, descarte e leitura.
PROLOGUE = r"""
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <deque>
#include <functional>
#include <map>
#include <memory>
#include <string>
#include <unordered_map>
#include <vector>
using WGPUBuffer = int*;
int* g_queue = nullptr;
namespace os {
std::string env(const char* k) {
    if (!std::strcmp(k, "CASTAWAY_DISC")) return "ram";
    if (!std::strcmp(k, "CASTAWAY_DISC_STATS")) return "1";
    return std::strcmp(k, "CASTAWAY_PROFILE") == 0 ? "vulkan16" : "";
}
}
struct MEMORYSTATUSEX { std::uint64_t dwLength, ullAvailPhys, ullAvailPageFile; };
std::uint64_t available = 0;
bool GlobalMemoryStatusEx(MEMORYSTATUSEX* m) {
    m->ullAvailPhys = m->ullAvailPageFile = available;
    return true;
}
using Reader = std::function<std::size_t(std::uint64_t,void*,std::size_t)>;
Reader g_reader;
std::FILE* g_file = stdin;
struct Entry { std::uint32_t sector, size; };
std::map<std::string, Entry> g_index;
constexpr std::uint32_t kSector = 2048, g_layer1 = 0;
constexpr std::uint64_t g_size = 4627333120ull;
namespace post { void drain() {} }
namespace wt { template<class... T> void write(T...) {} }
void flush_pending_vram_copies() {}
constexpr std::uint32_t kCacheWords = 512;
"""

CHECKS = r"""
int main() {
    // Índice ausente, memória insuficiente e leitura incompleta.
    int calls = 0;
    bool fail = true;
    g_reader = [&](std::uint64_t, void* dst, std::size_t n) -> std::size_t {
        ++calls;
        if (fail) return 0;
        std::memset(dst, 42, n);
        return n;
    };
    castaway_preload();
    g_index["SYSTEM.CNF"] = {10, 1};
    g_index["DATA/TEXTURES.ARC"] = {20, 4096};
    castaway_preload();
    assert(calls == 0);
    available = 8ull << 30;
    castaway_preload();
    std::uint8_t byte = 0;
    assert(calls == 1 && g_reader(10*kSector, &byte, 1) == 0);
    fail = false;
    castaway_preload();
    castaway_measure();
    assert(g_reader(10*kSector, &byte, 1) == 1 && byte == 42);
    assert(g_reader(22*kSector - 1, &byte, 1) == 1);
    assert(g_reader(22*kSector, &byte, 1) == 1);
    assert(disc_stats.hits == 2 && disc_stats.reads == 3 && calls == 4);

    CastawayCache span;
    span.start = 0x100001000ull;
    span.length = 2048;
    assert(!span.contains(span.start - 1, 2));
    assert(span.contains(span.start, 2048));
    assert(span.contains(span.start + 2047, 1));
    assert(!span.contains(span.start + 2047, 2));
    assert(!span.contains(span.start, 2049));
    assert(!span.contains(UINT64_MAX, 2));

    g_cache_copy.resize(kCacheWords);
    std::uint32_t off = 0;
    std::vector<std::uint8_t> a(508, 1), b(508, 2);
    // Mesma chave, bytes diferentes. Quatro entradas ocupam o anel inteiro.
    assert(cache_insert(1, a.data(), a.size(), off) && off == 0);
    assert(cache_insert(1, b.data(), b.size(), off) && off == 128);
    assert(cache_insert(2, b.data(), b.size(), off) && off == 256);
    assert(cache_insert(3, b.data(), b.size(), off) && off == 384);
    assert(cache_find(1, a.data(), a.size(), off) && off == 0);
    assert(!cache_insert(4, b.data(), b.size(), off));
    ++g_serial;
    assert(cache_insert(4, b.data(), b.size(), off) && off == 0);
    assert(!cache_find(1, a.data(), a.size(), off));
    assert(cache_find(1, b.data(), b.size(), off) && off == 128);
    assert(!cache_insert(5, b.data(), b.size(), off));
    // Força voltas com tamanhos não alinhados e sobras no fim do anel.
    for (unsigned i = 1; i <= 2000; ++i) {
        ++g_serial;
        std::vector<std::uint8_t> value(256 + ((i * 73) % 253), i % 255);
        assert(cache_insert(i + 5, value.data(), value.size(), off));
        assert(cache_find(i + 5, value.data(), value.size(), off));
        assert(g_cache_index.size() == g_cache_ring.size());
        std::vector<bool> taken(kCacheWords);
        for (const auto& entry : g_cache_ring) {
            assert(entry.offset + entry.words <= kCacheWords);
            for (unsigned j = 0; j < entry.words; ++j) {
                assert(!taken[entry.offset + j]);
                taken[entry.offset + j] = true;
            }
        }
    }
}
"""


def main(engine):
    source = (engine / "runtime/src/gs/gpu/gpu.cpp").read_text("utf-8")
    cache = source[source.index("struct CacheEntry {"):source.index("std::uint32_t arena_append(")]
    disc = (engine / "runtime/src/disc.cpp").read_text("utf-8")
    span = (Path(__file__).resolve().parents[1] / "scripts/disc_cache.inc").read_text("utf-8").strip()
    assert span in disc, "Cache ainda não aplicado ao runtime"
    span = span[span.index("struct CastawayStats {"):] + "\n"
    span = span.replace("1150000", "10").replace("1571354", "20").replace("265868719", "4096")
    compiler = engine / "tools/portable/llvm-mingw/bin/clang++.exe"
    with tempfile.TemporaryDirectory(dir=engine.parent) as tmp:
        cpp = Path(tmp) / "cache.cpp"
        exe = cpp.with_suffix(".exe")
        cpp.write_text(PROLOGUE + span + cache + CHECKS, "utf-8")
        subprocess.run([compiler, "-std=c++20", "-static", cpp, "-o", exe], check=True)
        subprocess.run([exe], check=True, timeout=5)
    print("Limites da leitura, colisões, texturas em uso e 2.000 inserções conferidos.")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
