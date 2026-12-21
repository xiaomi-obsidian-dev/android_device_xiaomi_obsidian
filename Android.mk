#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

LOCAL_PATH := $(call my-dir)

ifeq ($(TARGET_DEVICE),obsidian)

ZENITH_IMAGE := $(ZENITH_OUT)/dist/Image.lz4

BOARD_SYSTEM_KERNEL_MODULES_LOAD := $(strip $(shell cat $(KERNEL_PATH)/modules/system_dlkm/modules.load))
BOARD_SYSTEM_KERNEL_MODULES := $(addprefix $(ZENITH_OUT)/dist/,$(BOARD_SYSTEM_KERNEL_MODULES_LOAD))

$(ZENITH_IMAGE): $(wildcard $(ZENITH_PATH)/common/.git/HEAD)
	$(hide) cd $(ZENITH_PATH) && env -i HOME="$$HOME" PATH=/usr/bin:/bin ./tools/bazel \
		--output_user_root=$(abspath $(ZENITH_OUT))/bazel \
		run \
		--defconfig_fragment=//common:arch/arm64/configs/noksu.fragment \
		//common:kernel_aarch64_dist \
		-- --destdir=$(abspath $(ZENITH_OUT))/dist
	$(hide) touch $@

$(BOARD_SYSTEM_KERNEL_MODULES): $(ZENITH_IMAGE)
	@true

$(PRODUCT_OUT)/kernel: $(ZENITH_IMAGE)
	$(copy-file-to-target)

endif
