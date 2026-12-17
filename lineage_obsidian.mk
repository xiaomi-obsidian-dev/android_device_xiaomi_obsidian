#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit from device makefile.
$(call inherit-product, device/xiaomi/obsidian/device.mk)

# MiuiCamera
$(call inherit-product-if-exists, device/xiaomi/obsidian-miuicamera/device.mk)

WITH_GMS ?= false
LUNARIS_BUILD_TYPE := UNOFFICIAL
TARGET_CUSTOM_UDFPS := true
PRODUCT_PRODUCT_PROPERTIES += ro.lunaris.maintainer=Ripp3r

# Inherit some common LineageOS stuff.
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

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
