#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/xiaomi/obsidian',
    'hardware/mediatek',
    'hardware/mediatek/libion_mtk',
    'hardware/mediatek/libmtkperf_client',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


def lib_fixup_mtk_suffix(lib: str, *args, **kwargs):
    return f'{lib}_mtk'


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    ('libformatter', 'libsink'): lib_fixup_mtk_suffix,
    ('vendor.mediatek.hardware.videotelephony-V1-ndk',): lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    'vendor/etc/init/init.miodm_obsidian.nfc.rc': blob_fixup()
        .regex_replace('    mkdir /data/vendor 0777 nfc nfc\n', ''),
    'system_ext/priv-app/ImsService/ImsService.apk': blob_fixup()
        .apktool_patch('ims-patches'),
    'vendor/lib64/mt6789/libmtkcam_hal_aidl_common.so': blob_fixup()
        .remove_needed('android.hardware.camera.common-V2-ndk.so'),
    'vendor/lib64/mt6789/libmtkcam_grallocutils.so': blob_fixup()
        .replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
    (
        'vendor/bin/hw/mt6789/android.hardware.graphics.allocator-V2-service-mediatek.mt6789',
        'vendor/lib/hw/mt6789/mapper.mediatek.so',
        'vendor/lib/libgpud.so',
        'vendor/lib/vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
        'vendor/lib64/hw/hwcomposer.mtk_common.so',
        'vendor/lib64/hw/mt6789/android.hardware.graphics.allocator-V2-mediatek.so',
        'vendor/lib64/hw/mt6789/mapper.mediatek.so',
        'vendor/lib64/libcodec2_fsr.so',
        'vendor/lib64/libgpud.so',
        'vendor/lib64/vendor.mediatek.hardware.camera.isphal-V1-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V3-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
    ): blob_fixup()
        .replace_needed('android.hardware.graphics.common-V6-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
    (
        'vendor/lib64/hw/mt6789/vendor.mediatek.hardware.pq_aidl-impl.so',
        'vendor/lib64/libmifpext.so',
        'vendor/lib64/mt6789/libcam.utils.sensorprovider.so',
    ): blob_fixup()
        .replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so'),
    'vendor/lib64/libaudio_aidl_conversion_common_ndk-mtk.so': blob_fixup()
        .fix_soname(),
    (
        'vendor/bin/hw/android.hardware.audio.service-aidl.mediatek',
        'vendor/lib64/hw/android.hardware.audio.effect.aidl-impl-mediatek.so',
        'vendor/lib64/hw/android.hardware.soundtrigger3-impl.so',
        'vendor/lib64/soundfx/libaecsw_mtk.so',
        'vendor/lib64/soundfx/libagc1sw_mtk.so',
        'vendor/lib64/soundfx/libagc2sw_mtk.so',
        'vendor/lib64/soundfx/libnssw_mtk.so',
        'vendor/lib64/soundfx/libpreprocessingaidl_mtk.so',
        'vendor/lib64/soundfx/libspatializeraidl.so',
        'vendor/lib64/android.hardware.audio.core-impl-mediatek.so',
    ): blob_fixup()
        .replace_needed('libaudio_aidl_conversion_common_ndk.so', 'libaudio_aidl_conversion_common_ndk-mtk.so'),
    'vendor/lib64/vendor.mediatek.hardware.bluetooth.audio-V1-ndk-mtk.so': blob_fixup()
        .fix_soname(),
    (
        'vendor/lib64/hw/audio.primary.mediatek.so',
        'vendor/lib64/libbluetooth_audio_session_aidl_mtk.so',
        'vendor/lib64/android.hardware.bluetooth.audio-impl-mediatek.so',
    ): blob_fixup()
        .replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V1-ndk-mtk.so'),
    'vendor/lib64/vendor.mediatek.hardware.mtkpower-V2-ndk-mtk.so': blob_fixup()
        .fix_soname(),
    'vendor/lib64/android.hardware.power-service-mediatek.so': blob_fixup()
        .replace_needed('vendor.mediatek.hardware.mtkpower-V2-ndk.so', 'vendor.mediatek.hardware.mtkpower-V2-ndk-mtk.so'),
    'vendor/etc/init/android.hardware.ir-service.example-mtk.rc': blob_fixup()
        .regex_replace('/vendor/bin/hw/android.hardware.ir-service.example', '/vendor/bin/hw/android.hardware.ir-service.example-mtk'),
    'vendor/etc/init/thermal-mediatek.rc': blob_fixup()
        .regex_replace('/vendor/bin/hw/android.hardware.thermal-service.mediatek', '/vendor/bin/hw/android.hardware.thermal-service.mediatek-mtk'),
    'vendor/lib64/libMiPhotoFilter.so': blob_fixup()
        .clear_symbol_version('AHardwareBuffer_allocate')
        .clear_symbol_version('AHardwareBuffer_describe')
        .clear_symbol_version('AHardwareBuffer_isSupported')
        .clear_symbol_version('AHardwareBuffer_lockPlanes')
        .clear_symbol_version('AHardwareBuffer_release')
        .clear_symbol_version('AHardwareBuffer_unlock'),
    'vendor/lib64/libTrueSight.so': blob_fixup()
        .clear_symbol_version('AHardwareBuffer_allocate')
        .clear_symbol_version('AHardwareBuffer_describe')
        .clear_symbol_version('AHardwareBuffer_lock')
        .clear_symbol_version('AHardwareBuffer_lockPlanes')
        .clear_symbol_version('AHardwareBuffer_release')
        .clear_symbol_version('AHardwareBuffer_unlock'),
    'vendor/lib64/libmorpho_Ldc.so': blob_fixup()
        .clear_symbol_version('AHardwareBuffer_acquire')
        .clear_symbol_version('AHardwareBuffer_describe')
        .clear_symbol_version('AHardwareBuffer_lockPlanes')
        .clear_symbol_version('AHardwareBuffer_unlock'),
    'vendor/bin/mnld': blob_fixup()
        .replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so')
        .replace_needed('libmnl.so', 'libmnl-mtk.so'),
    'vendor/lib64/libmnl-mtk.so': blob_fixup()
        .fix_soname(),
    'vendor/lib64/libnotifyaudiohal.so': blob_fixup()
        .fix_soname(),
    'vendor/lib64/hw/sensors.elliptic.so': blob_fixup()
        .fix_soname(),
    'vendor/lib64/libmorpho_video_stabilizer.so': blob_fixup()
        .add_needed('libutils.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'obsidian',
    'xiaomi',
    blob_fixups=blob_fixups,
    namespace_imports=namespace_imports,
    lib_fixups=lib_fixups,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
