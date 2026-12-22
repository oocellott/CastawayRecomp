// Compile com host/quickmenu.cpp da revisão preparada.
#include "quickmenu.hpp"
#include <cassert>
#include <cstdio>

void save_picture(const char *path, const quickmenu::Picture &picture) {
    std::FILE *file = std::fopen(path, "wb");
    assert(file);
    std::fprintf(file, "P6\n%d %d\n255\n", picture.width, picture.height);
    for (std::uint32_t pixel : picture.rgba) {
        const unsigned char rgb[] = {static_cast<unsigned char>(pixel), static_cast<unsigned char>(pixel >> 8),
                                     static_cast<unsigned char>(pixel >> 16)};
        std::fwrite(rgb, 1, 3, file);
    }
    std::fclose(file);
}

int main(int argc, char **argv) {
    using namespace quickmenu;
    Menu menu;
    Values values;
    Picture picture;
    menu.open();
    menu.move(11);
    assert(menu.side() == Command::performance);
    assert(menu.choose() == Command::performance);
    for (int level = 0; level < 4; ++level) {
        values.performance = level;
        values.widescreen = level % 2 != 0;
        menu.draw(1280, 720, values, picture);
        assert(picture.width > 0 && picture.width <= 1280);
        assert(picture.height > 0 && picture.height <= 720);
        assert(picture.rgba.size() == static_cast<std::size_t>(picture.width * picture.height));
        if (argc > 1 && level == 3) save_picture(argv[1], picture);
        menu.move(-4);
        assert(menu.side() == Command::widescreen);
        menu.move(4);
    }
    Menu::draw_stats(1280, 720, {"FPS: 60.0", "CPU: 20%  RAM: 512 MB", "GPU: 35%", "Frame: 16.7 ms  P95: 18.0 ms"}, picture);
    assert(picture.width > 0 && picture.height > 0 && !picture.rgba.empty());
    if (argc > 2) save_picture(argv[2], picture);
    std::puts("Menu, tela ampla e sobreposição verificados.");
}
