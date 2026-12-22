// Preserve the 4:3 safe area for screen-space elements in SLUS-21664.
static int castaway_hud_kind(const State &s, const Vertex *v, int count) {
    if (count < 2 || !ps2::widescreen_active()) return 0;
    const std::uint64_t attr = (s.prmodecont & 1u) ? s.prim : ((s.prim & 7u) | (s.prmode & ~7ull));
    const Context &c = s.ctx[(attr >> 9) & 1u];
    const int ox = c.xyoffset & 0xffffu, oy = (c.xyoffset >> 32) & 0xffffu;
    // The game uses both integer and half-pixel offsets.
    if ((ox & ~15) != 1728 * 16 || (oy & ~15) != 1824 * 16 || ((c.frame >> 16) & 63u) != 10) return 0;
    const int x0 = c.scissor & 0x7ffu, x1 = (c.scissor >> 16) & 0x7ffu;
    const int y0 = (c.scissor >> 32) & 0x7ffu, y1 = (c.scissor >> 48) & 0x7ffu;
    // The portrait is a small 3D viewport embedded in the HUD.
    if (x0 == 50 && x1 == 110 && y0 == 358 && y1 == 421) return 2;
    if (x0 != 0 || x1 != 639 || y0 != 0 || y1 != 447 || ((c.test >> 17) & 3u) != 1) return 0;
    int lo = 65535, hi = 0;
    for (int i = 0; i < count; ++i) {
        if (v[i].z < 0xfe00u || v[i].z > 0xffffu) return 0;
        const int x = static_cast<int>(v[i].x & 0xffffu) - ox;
        lo = std::min(lo, x); hi = std::max(hi, x);
    }
    if (hi - lo >= 600 * 16) return 0; // Full-screen passes remain full width.
    return 1;
}
