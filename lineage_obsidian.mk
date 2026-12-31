#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-FileCopyrightText: 2026 LightningOS
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit from device makefile.
$(call inherit-product, device/xiaomi/obsidian/device.mk)

# MiuiCamera
$(call inherit-product-if-exists, device/xiaomi/obsidian-miuicamera/device.mk)

# Inherit some common LineageOS stuff.
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

# Lightning OS
WITH_GMS := false
LIGHTNINGOS_MAINTAINER := Ripp3r

PRODUCT_NAME := lineage_obsidian
PRODUCT_DEVICE := obsidian
PRODUCT_BRAND := Redmi
PRODUCT_MANUFACTURER := Xiaomi
PRODUCT_MODEL := Redmi Note 14 Pro

PRODUCT_GMS_CLIENTID_BASE := android-xiaomi

PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildDesc="missi-user 16 BP2A.250605.031.A3 OS3.0.305.0.WOFMIXM release-keys" \
    BuildFingerprint=Redmi/obsidian_global/obsidian:16/BP2A.250605.031.A3/OS3.0.305.0.WOFMIXM:user/release-keys \
    DeviceProduct=obsidian_global
