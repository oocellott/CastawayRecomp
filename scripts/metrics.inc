// Castaway: amostras coletadas na janela, sem bloquear a renderização com consultas de GPU.
#include <array>
#include <atomic>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <string>
#include <thread>
#include <vector>
#ifdef _WIN32
#include <pdh.h>
#include <pdhmsg.h>
#endif

namespace castaway_metrics {
using Clock = std::chrono::steady_clock;
struct Stats {
    int level = 0;
    double fps = 0, frame_ms = 0, p95 = 0, cpu = 0, memory_mb = 0;
    Clock::time_point sample = Clock::now(), last{};
    double cpu_before = 0;
    std::uint64_t frames = 0;
    std::uint64_t last_picture = 0;
    bool have_picture = false;
    std::vector<double> intervals;
    std::atomic<double> gpu{-1};
    std::atomic<bool> gpu_enabled{false};
    bool started = false;

    void present(std::uint64_t picture) {
        if (!level) return;
        if (have_picture && picture == last_picture) return;
        const auto now = Clock::now();
        if (last.time_since_epoch().count()) {
            const double ms = std::chrono::duration<double, std::milli>(now - last).count();
            if (intervals.size() < 2048) intervals.push_back(ms);
        }
        last = now;
        last_picture = picture;
        have_picture = true;
        ++frames;
    }
    void set(int value) {
        level = value;
        sample = Clock::now(); last = {}; frames = 0; intervals.clear();
        have_picture = false;
        cpu_before = 0;
        gpu_enabled.store(level >= 2);
#ifdef _WIN32
        if (level >= 2 && !started) {
            started = true;
            std::thread([this] {
                HMODULE lib = LoadLibraryExW(L"pdh.dll", nullptr, LOAD_LIBRARY_SEARCH_SYSTEM32);
                if (!lib) return;
                auto open = reinterpret_cast<decltype(&PdhOpenQueryW)>(GetProcAddress(lib, "PdhOpenQueryW"));
                auto add = reinterpret_cast<decltype(&PdhAddEnglishCounterW)>(GetProcAddress(lib, "PdhAddEnglishCounterW"));
                auto collect = reinterpret_cast<decltype(&PdhCollectQueryData)>(GetProcAddress(lib, "PdhCollectQueryData"));
                auto array = reinterpret_cast<decltype(&PdhGetFormattedCounterArrayW)>(GetProcAddress(lib, "PdhGetFormattedCounterArrayW"));
                auto close = reinterpret_cast<decltype(&PdhCloseQuery)>(GetProcAddress(lib, "PdhCloseQuery"));
                PDH_HQUERY query = nullptr; PDH_HCOUNTER counter = nullptr;
                if (!open || !add || !collect || !array || !close || open(nullptr, 0, &query) != ERROR_SUCCESS) { FreeLibrary(lib); return; }
                if (add(query, L"\\GPU Engine(*)\\Utilization Percentage", 0, &counter) != ERROR_SUCCESS) {
                    close(query); FreeLibrary(lib); return;
                }
                const std::wstring prefix = L"pid_" + std::to_wstring(GetCurrentProcessId()) + L"_";
                for (;;) {
                    if (gpu_enabled.load() && collect(query) == ERROR_SUCCESS) {
                        DWORD bytes = 0, count = 0;
                        if (array(counter, PDH_FMT_DOUBLE, &bytes, &count, nullptr) == PDH_MORE_DATA && bytes) {
                            std::vector<unsigned char> buf(bytes);
                            auto items = reinterpret_cast<PDH_FMT_COUNTERVALUE_ITEM_W *>(buf.data());
                            if (array(counter, PDH_FMT_DOUBLE, &bytes, &count, items) == ERROR_SUCCESS) {
                                double peak = -1;
                                for (DWORD i = 0; i < count; ++i)
                                    if (items[i].szName && wcsncmp(items[i].szName, prefix.c_str(), prefix.size()) == 0 &&
                                        (items[i].FmtValue.CStatus == ERROR_SUCCESS || items[i].FmtValue.CStatus == PDH_CSTATUS_NEW_DATA))
                                        peak = std::max(peak, items[i].FmtValue.doubleValue);
                                gpu.store(peak < 0 ? -1 : std::clamp(peak, 0.0, 100.0));
                            }
                        }
                    } else gpu.store(-1);
                    std::this_thread::sleep_for(std::chrono::seconds(1));
                }
            }).detach();
        }
#endif
    }
    bool tick(double (*cpu_seconds)(), double (*resident_mb)()) {
        if (!level) return false;
        const auto now = Clock::now();
        const double seconds = std::chrono::duration<double>(now - sample).count();
        if (seconds < 1) return false;
        fps = frames / seconds;
        frame_ms = intervals.empty() ? 0 : 1000.0 / std::max(fps, 0.01);
        if (!intervals.empty()) {
            std::sort(intervals.begin(), intervals.end());
            p95 = intervals[(intervals.size() - 1) * 95 / 100];
        } else p95 = 0;
        const double total = cpu_seconds();
        if (cpu_before > 0) cpu = std::clamp((total - cpu_before) / seconds * 100.0 /
            std::max(1u, std::thread::hardware_concurrency()), 0.0, 100.0);
        cpu_before = total;
        memory_mb = resident_mb();
        frames = 0; intervals.clear(); sample = now;
        return true;
    }
    std::vector<std::string> lines() const {
        char text[128];
        std::vector<std::string> result;
        std::snprintf(text, sizeof text, "FPS: %.1f", fps); result.emplace_back(text);
        if (level >= 2) {
            std::snprintf(text, sizeof text, "CPU: %.0f%%  RAM: %.0f MB", cpu, memory_mb); result.emplace_back(text);
            const double value = gpu.load();
            if (value < 0) result.emplace_back("GPU: indisponivel");
            else { std::snprintf(text, sizeof text, "GPU: %.0f%%", value); result.emplace_back(text); }
        }
        if (level >= 3) {
            std::snprintf(text, sizeof text, "Frame: %.1f ms  P95: %.1f ms", frame_ms, p95); result.emplace_back(text);
        }
        return result;
    }
};
} // namespace castaway_metrics
