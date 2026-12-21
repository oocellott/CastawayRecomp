// Textos de QUICKDAT.ARC, SLUS_216.64. Apenas os seis intervalos da coluna
// americana são substituídos nas leituras. A ISO e o cache permanecem intactos.
static bool castaway_text() {
    const auto path = os::env("CASTAWAY_TEXT");
    if (path.empty()) return true;
    const auto entry = g_index.find("DATA/QUICKDAT.ARC");
    if (g_size != 4627333120ull || entry == g_index.end() ||
        entry->second.sector != 1406442 || entry->second.size != 18238017) return false;
    struct Block {
        std::uint32_t offset, length, prefix, count;
        std::vector<std::uint8_t> text;
    };
    const auto base = std::uint64_t{entry->second.sector} * kSector;
    auto blocks = std::make_shared<std::vector<Block>>(std::initializer_list<Block>{
        {1671628, 823830, 1517260, 12699, {}}, {14093340, 6696, 2376, 104, {}},
        {14218656, 584, 40580, 30, {}}, {14288828, 220126, 57312, 2782, {}},
        {17250424, 76756, 13984, 624, {}}, {18216712, 436, 6596, 16, {}}
    });
    std::unique_ptr<std::FILE, decltype(&std::fclose)> data(os::open(path, "rb"), &std::fclose);
    char magic[8];
    if (!data || std::fread(magic, 1, 8, data.get()) != 8 || std::memcmp(magic, "CWLNG001", 8)) return false;
    for (auto &block : *blocks) {
        block.text.resize(block.length);
        auto *bytes = block.text.data();
        if (std::fread(bytes, 1, block.length, data.get()) != block.length ||
            bytes[block.length - 1] || bytes[block.length - 2]) return false;
        for (std::uint32_t i = 0; i < block.count; ++i) {
            const auto pos = u32(bytes + 4 * i);
            if (pos % 2 || pos < block.prefix + 4 * block.count ||
                pos > block.prefix + block.length - 2) return false;
        }
    }
    if (std::fgetc(data.get()) != EOF || std::ferror(data.get())) return false;
    // Atende também blocos parciais e leituras que atravessam fronteiras de setores.
    g_reader = [source = g_reader, blocks, base](std::uint64_t pos, void *out, std::size_t n) {
        const auto got = source(pos, out, n);
        if (!got || pos >= base + 18238017 || pos + got <= base) return got;
        for (const auto &block : *blocks) {
            const auto from = base + block.offset;
            const auto lo = std::max(pos, from);
            const auto hi = std::min(pos + got, from + block.length);
            if (lo < hi) std::memcpy(static_cast<std::uint8_t *>(out) + (lo - pos),
                                     block.text.data() + (lo - from), hi - lo);
        }
        return got;
    };
    std::fprintf(stderr, "[castaway] QUICKDAT localized, %zu text blocks\n", blocks->size());
    return true;
}
