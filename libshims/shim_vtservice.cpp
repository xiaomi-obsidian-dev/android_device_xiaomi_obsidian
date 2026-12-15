/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#include <gui/Surface.h>

using android::IBinder;
using android::IGraphicBufferProducer;
using android::sp;
using android::Surface;

static_assert(sizeof(Surface) <= 0x600);

extern "C" void _ZN7android7SurfaceC1ERKNS_2spINS_22IGraphicBufferProducerEEEbRKNS1_INS_7IBinderEEE(
        Surface* thiz, const sp<IGraphicBufferProducer>& producer, bool controlled_by_app,
        const sp<IBinder>& handle) {
    new (thiz) Surface(producer, controlled_by_app, handle);
}
