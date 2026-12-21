// As métricas são opcionais. O leitor da ISO é síncrono e o resumo
// é emitido no encerramento, depois que as threads terminam.
struct CastawayStats {
    std::uint64_t hits = 0, reads = 0, bytes = 0, slow = 0;
    double max_ms = 0, total_ms = 0;
};
CastawayStats disc_stats;

void castaway_measure() {
    if (os::env("CASTAWAY_DISC_STATS").empty()) return;
    disc_stats = {};
    Reader timed = [reader = g_reader](std::uint64_t pos, void *out, std::size_t n) {
        const auto start = std::chrono::steady_clock::now();
        const auto got = reader(pos, out, n);
        const double ms = std::chrono::duration<double, std::milli>(
            std::chrono::steady_clock::now() - start).count();
        ++disc_stats.reads;
        disc_stats.bytes += got;
        disc_stats.total_ms += ms;
        disc_stats.max_ms = std::max(ms, disc_stats.max_ms);
        if (ms > 4.0) ++disc_stats.slow;
        return got;
    };
    g_reader.swap(timed);
}

struct CastawayCache {
    std::unique_ptr<std::uint8_t[]> data;
    std::uint64_t start = 0, length = 0;
    bool stats = false;

    bool contains(std::uint64_t pos, std::size_t n) const {
        return pos >= start && n <= length && pos - start <= length - n;
    }

};

bool castaway_room(std::uint64_t bytes) {
#ifdef _WIN32
    MEMORYSTATUSEX mem{};
    mem.dwLength = sizeof(mem);
    constexpr std::uint64_t reserve = 3ull << 30;
    return GlobalMemoryStatusEx(&mem) && mem.ullAvailPhys >= bytes + reserve &&
        mem.ullAvailPageFile >= bytes + reserve;
#else
    return false;
#endif
}

void castaway_preload() {
    if (os::env("CASTAWAY_DISC") != "ram") return;
    // Limites do disco validado pelo script. O índice e os espaços vazios
    // antes e depois dos arquivos continuam a cargo do leitor original.
    const auto first = g_index.find("SYSTEM.CNF");
    const auto last = g_index.find("DATA/TEXTURES.ARC");
    if (g_size != 4627333120ull || first == g_index.end() || last == g_index.end() ||
        first->second.sector != 1150000 || last->second.sector != 1571354 ||
        last->second.size != 265868719 || g_layer1) {
        std::fprintf(stderr, "[castaway] unexpected layout, reading ISO directly\n");
        return;
    }
    const std::uint64_t begin = std::uint64_t{first->second.sector} * kSector;
    const std::uint64_t end = (std::uint64_t{last->second.sector} +
        (std::uint64_t{last->second.size} + kSector - 1) / kSector) * kSector;
    if (!castaway_room(end - begin)) {
        std::fprintf(stderr, "[castaway] low memory, reading ISO directly\n");
        return;
    }
    const auto t = std::chrono::steady_clock::now();
    std::fprintf(stderr, "[castaway] preloading %llu MiB from ISO\n",
        static_cast<unsigned long long>((end - begin) >> 20));
    try {
        auto cache = std::make_shared<CastawayCache>();
        cache->start = begin;
        cache->length = end - begin;
        cache->data.reset(new std::uint8_t[cache->length]);
        // Não publicar o leitor até ter recebido todos os bytes.
        for (std::uint64_t done = 0; done < cache->length;) {
            const auto n = std::min<std::uint64_t>(4u << 20, cache->length - done);
            if (g_reader(begin + done, cache->data.get() + done, n) != n) {
                std::clearerr(g_file);
                std::fprintf(stderr, "[castaway] incomplete preload, reading ISO directly\n");
                return;
            }
            done += n;
        }
        // A troca de disco substitui g_reader e solta o bloco desta imagem.
        Reader ready = [cache, iso = g_reader](std::uint64_t pos, void *out, std::size_t n) {
            if (!cache->contains(pos, n)) return iso(pos, out, n);
            if (n) std::memcpy(out, cache->data.get() + (pos - cache->start), n);
            if (cache->stats) ++disc_stats.hits;
            return n;
        };
        cache->stats = !os::env("CASTAWAY_DISC_STATS").empty();
        g_reader.swap(ready);
        const double ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t).count();
        std::fprintf(stderr, "[castaway] RAM ready in %.1f ms\n", ms);
    } catch (const std::bad_alloc &) {
        std::fprintf(stderr, "[castaway] allocation failed, reading ISO directly\n");
    }
}
