/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#include <atomic>
#include <cstdint>
#include <dlfcn.h>
#include <system/window.h>

extern "C" int ANativeWindow_setUsage(ANativeWindow* window, uint64_t usage) {
    static auto real = reinterpret_cast<int (*)(ANativeWindow*, uint64_t)>(
            dlsym(dlopen("libnativewindow.so", RTLD_NOW), "ANativeWindow_setUsage"));
    native_window_api_connect(window, NATIVE_WINDOW_API_CAMERA);
    return real(window, usage);
}

extern "C" void _ZN7android7RefBaseD2Ev(void* thiz);

extern "C" void shim_mialgo_RefBaseDtor(void* thiz) {
    auto* strong = *reinterpret_cast<std::atomic<int32_t>**>(static_cast<char*>(thiz) + sizeof(void*));
    int32_t initial = 1 << 28;
    strong->compare_exchange_strong(initial, 0, std::memory_order_relaxed);
    _ZN7android7RefBaseD2Ev(thiz);
}
