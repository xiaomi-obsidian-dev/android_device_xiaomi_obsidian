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
    # Stock's lowest point reaches the panel as 1/4095 here, which is black
    'product/etc/displayconfig/display_id_4627039422300187648.xml': blob_fixup()
        .regex_replace('<value>0.001709819</value>', '<value>0.0039</value>'),
    'system_ext/lib64/libsink.so': blob_fixup()
        .add_needed('libaudioclient_shim.so'),
    'system_ext/lib64/libmtk_vt_service.so': blob_fixup()
        .add_needed('libshim_vtservice.so')
        .binary_regex_replace(b'\x00\x8e\x80\x52', b'\x00\xc0\x80\x52'),
    'vendor/lib64/mt6789/libmtkcam_hal_aidl_common.so': blob_fixup()
        .remove_needed('android.hardware.camera.common-V2-ndk.so'),
    'vendor/lib64/mt6789/libmtkcam_grallocutils.so': blob_fixup()
        .replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
    (
        'vendor/bin/hw/mt6789/android.hardware.graphics.allocator-V2-service-mediatek.mt6789',
        'vendor/lib/hw/mt6789/mapper.mediatek.so',
        'vendor/lib/libgpud.so',
        'vendor/lib/vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
        'vendor/lib64/hw/mt6789/android.hardware.graphics.allocator-V2-mediatek.so',
        'vendor/lib64/hw/mt6789/mapper.mediatek.so',
        'vendor/lib64/libcodec2_fsr.so',
        'vendor/lib64/libcodec2_vpp_AIMEMC_plugin.so',
        'vendor/lib64/libcodec2_vpp_AISR_plugin.so',
        'vendor/lib64/libgpud.so',
        'vendor/lib64/vendor.mediatek.hardware.camera.isphal-V1-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V3-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
    ): blob_fixup()
        .replace_needed('android.hardware.graphics.common-V6-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
    'vendor/lib64/hw/hwcomposer.mtk_common.so': blob_fixup()
        .replace_needed('android.hardware.graphics.common-V6-ndk.so', 'android.hardware.graphics.common-V7-ndk.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-mtk.so'),
    'vendor/lib64/hw/mt6789/vendor.mediatek.hardware.pq_aidl-impl.so': blob_fixup()
        .replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-mtk.so'),
    (
        'vendor/lib64/libmifpext.so',
        'vendor/lib64/mt6789/libcam.utils.sensorprovider.so',
    ): blob_fixup()
        .replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so'),
    (
        'vendor/lib/libaudioutils-mtk.so',
        'vendor/lib/libmisoundcrossfade.so',
        'vendor/lib/libnir_neon_driver_ndk.mtk.vndk.so',
        'vendor/lib/libspeech_enh_lib.so',
        'vendor/lib/libtinyxml2-mtk.so',
        'vendor/lib64/hw/sensors.elliptic.so',
        'vendor/lib64/hw/sensors.mt6789.so',
        'vendor/lib64/libaudio_aidl_conversion_common_ndk-mtk.so',
        'vendor/lib64/libaudioutils-mtk.so',
        'vendor/lib64/libmisoundcrossfade.so',
        'vendor/lib64/libmnl-mtk.so',
        'vendor/lib64/libnir_neon_driver_ndk.mtk.vndk.so',
        'vendor/lib64/libnotifyaudiohal.so',
        'vendor/lib64/libspeech_enh_lib.so',
        'vendor/lib64/libtinyxml2-mtk.so',
        'vendor/lib64/vendor.mediatek.hardware.bluetooth.audio-V1-ndk-mtk.so',
        'vendor/lib64/vendor.mediatek.hardware.mtkpower-V2-ndk-mtk.so',
    ): blob_fixup()
        .fix_soname(),
    (
        'vendor/bin/hw/android.hardware.audio.service-aidl.mediatek',
        'vendor/lib64/android.hardware.audio.core-impl-mediatek.so',
        'vendor/lib64/soundfx/libaecsw_mtk.so',
        'vendor/lib64/soundfx/libagc1sw_mtk.so',
        'vendor/lib64/soundfx/libagc2sw_mtk.so',
        'vendor/lib64/soundfx/libnssw_mtk.so',
        'vendor/lib64/soundfx/libpreprocessingaidl_mtk.so',
        'vendor/lib64/soundfx/libspatializeraidl.so',
    ): blob_fixup()
        .replace_needed('libaudio_aidl_conversion_common_ndk.so', 'libaudio_aidl_conversion_common_ndk-mtk.so')
        .replace_needed('libaudioutils.so', 'libaudioutils-mtk.so'),
    'vendor/lib64/hw/android.hardware.audio.effect.aidl-impl-mediatek.so': blob_fixup()
        .replace_needed('libaudio_aidl_conversion_common_ndk.so', 'libaudio_aidl_conversion_common_ndk-mtk.so')
        .replace_needed('libaudioutils.so', 'libaudioutils-mtk.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-mtk.so'),
    'vendor/lib64/hw/android.hardware.soundtrigger3-impl.so': blob_fixup()
        .replace_needed('libaudio_aidl_conversion_common_ndk.so', 'libaudio_aidl_conversion_common_ndk-mtk.so'),
    'vendor/lib64/hw/audio.primary.mediatek.so': blob_fixup()
        .replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V1-ndk-mtk.so')
        .replace_needed('libaudioutils.so', 'libaudioutils-mtk.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-mtk.so')
        .sig_replace('F6 03 03 2A 68 17 40 F9 F4 03 02 AA F5 03 01 2A',
                     'F6 03 03 2A 68 17 40 F9 F4 03 02 AA AC 17 0A 14')
        .sig_replace('20 02 1F D6' + ' 00' * 24,
                     '20 02 1F D6 F5 03 01 2A 81 00 00 35 DF 0A 00 71 41 00 00 54 D5 00 80 52 50 E8 F5 17')
        .sig_replace('69 46 45 B9 08 00 40 F9 49 01 00 34 08 59 40 F9',
                     '69 46 45 B9 08 00 40 F9 49 01 00 34 08 0D 40 F9'),
    (
        'vendor/lib64/android.hardware.bluetooth.audio-impl-mediatek.so',
        'vendor/lib64/libbluetooth_audio_session_aidl_mtk.so',
    ): blob_fixup()
        .replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V1-ndk-mtk.so'),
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
    'vendor/lib64/libmorpho_video_stabilizer.so': blob_fixup()
        .add_needed('libutils.so'),
    (
        'vendor/lib/libdlbpreg.so',
        'vendor/lib/libmtkspparser.so',
        'vendor/lib/libspeechparser_vendor.so',
        'vendor/lib/soundfx/libaecsw_mtk.so',
        'vendor/lib/soundfx/libagc1sw_mtk.so',
        'vendor/lib/soundfx/libagc2sw_mtk.so',
        'vendor/lib/soundfx/libdlbvolaidl.so',
        'vendor/lib/soundfx/libmisoundfx_aidl.so',
        'vendor/lib/soundfx/libnssw_mtk.so',
        'vendor/lib/soundfx/libpreprocessingaidl_mtk.so',
        'vendor/lib/soundfx/libspatializer.so',
        'vendor/lib/soundfx/libspatializeraidl.so',
        'vendor/lib/soundfx/libswdapaidl.so',
        'vendor/lib/soundfx/libswgamedapaidl.so',
        'vendor/lib/soundfx/libswspatializeraidl.so',
        'vendor/lib64/libdlbpreg.so',
        'vendor/lib64/libmtkspparser.so',
        'vendor/lib64/libspeechparser_vendor.so',
        'vendor/lib64/soundfx/libdlbvolaidl.so',
        'vendor/lib64/soundfx/libmisoundfx_aidl.so',
        'vendor/lib64/soundfx/libspatializer.so',
        'vendor/lib64/soundfx/libswdapaidl.so',
        'vendor/lib64/soundfx/libswgamedapaidl.so',
        'vendor/lib64/soundfx/libswspatializeraidl.so',
    ): blob_fixup()
        .replace_needed('libaudioutils.so', 'libaudioutils-mtk.so'),
    'vendor/lib/hw/android.hardware.audio.effect.aidl-impl-mediatek.so': blob_fixup()
        .replace_needed('libaudioutils.so', 'libaudioutils-mtk.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-mtk.so'),
    (
        'vendor/bin/hw/vendor.xiaomi.sensor.citsensorservice.aidl',
        'vendor/lib/librt_extamp_intf.so',
        'vendor/lib64/hw/displayfeature.default.so',
        'vendor/lib64/lib_power_applist.so',
        'vendor/lib64/libpowerhal.so',
        'vendor/lib64/libpqxmlflagparser.so',
        'vendor/lib64/libpqxmlparser.so',
        'vendor/lib64/librt_extamp_intf.so',
        'vendor/lib64/libsilkybrightnesscore.so',
    ): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-mtk.so'),
    (
        'vendor/lib/libtflite_mtk.so',
        'vendor/lib64/libtflite_mtk.so',
    ): blob_fixup()
        .clear_symbol_version('AHardwareBuffer_allocate')
        .clear_symbol_version('AHardwareBuffer_lock')
        .clear_symbol_version('AHardwareBuffer_release')
        .clear_symbol_version('AHardwareBuffer_unlock'),
    (
        'vendor/lib/mt6789/libneuron_adapter_mgvi.so',
        'vendor/lib64/mt6789/libneuron_adapter_mgvi.so',
    ): blob_fixup()
        .clear_symbol_version('AHardwareBuffer_describe')
        .clear_symbol_version('AHardwareBuffer_lock')
        .clear_symbol_version('AHardwareBuffer_unlock'),
    'vendor/lib64/libmialgoengine.so': blob_fixup()
        .add_needed('libshim_mialgo.so'),
    'vendor/lib64/libudf.so': blob_fixup()
        .add_needed('libshim_udf.so'),
    'vendor/etc/vintf/manifest/vendor.xiaomi.hardware.vibratorfeature.service.xml': blob_fixup()
        .regex_replace('IVibrator/vibratorfeature', 'IVibrator/default'),
    'vendor/bin/hw/vendor.xiaomi.hardware.vibratorfeature.service': blob_fixup()
        .binary_regex_replace(b'/vibratorfeature\x00', b'/default\x00\x00\x00\x00\x00\x00\x00\x00\x00'),
    'vendor/etc/sensors/hals.conf': blob_fixup()
        .add_line_if_missing('sensors.xiaomi.v2.so'),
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
