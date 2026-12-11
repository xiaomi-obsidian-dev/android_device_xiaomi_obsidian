/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#include <dlfcn.h>
#include <system/window.h>

extern "C" int ANativeWindow_setUsage(ANativeWindow* window, uint64_t usage) {
    static auto real = reinterpret_cast<int (*)(ANativeWindow*, uint64_t)>(
            dlsym(dlopen("libnativewindow.so", RTLD_NOW), "ANativeWindow_setUsage"));
    native_window_api_connect(window, NATIVE_WINDOW_API_CAMERA);
    return real(window, usage);
}
