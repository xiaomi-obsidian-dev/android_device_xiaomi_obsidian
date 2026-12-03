#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

# Stock layout: boot is kernel only and there is no init_boot, so the generic
# ramdisk ships inside the platform ramdisk of vendor_boot.
GENERIC_RAMDISK_MERGE_STAMP := $(call intermediates-dir-for,PACKAGING,vendor_boot)/generic_ramdisk.stamp

$(GENERIC_RAMDISK_MERGE_STAMP): $(INSTALLED_RAMDISK_TARGET) $(INTERNAL_VENDOR_RAMDISK_FILES)
	@mkdir -p $(dir $@) $(TARGET_VENDOR_RAMDISK_OUT)
	cp -af $(TARGET_RAMDISK_OUT)/. $(TARGET_VENDOR_RAMDISK_OUT)/
	@touch $@

$(INTERNAL_VENDOR_RAMDISK_TARGET): $(GENERIC_RAMDISK_MERGE_STAMP)
# target_files waits on the bootconfig, so this also orders the merge before it
$(INTERNAL_VENDOR_BOOTCONFIG_TARGET): $(GENERIC_RAMDISK_MERGE_STAMP)

INTERNAL_BOOTIMAGE_ARGS := $(filter-out --ramdisk $(INSTALLED_RAMDISK_TARGET),$(INTERNAL_BOOTIMAGE_ARGS))

$(INSTALLED_BOOTIMAGE_TARGET): $(MKBOOTIMG) $(AVBTOOL) $(INSTALLED_KERNEL_TARGET) $(BOARD_AVB_BOOT_KEY_PATH)
	$(call pretty,"Target boot image: $@")
	$(call build_boot_from_kernel_avb_enabled,$@,$(INSTALLED_KERNEL_TARGET))

$(call declare-container-license-metadata,$(INSTALLED_BOOTIMAGE_TARGET),SPDX-license-identifier-GPL-2.0-only SPDX-license-identifier-Apache-2.0,restricted notice,$(BUILD_SYSTEM)/LINUX_KERNEL_COPYING build/soong/licenses/LICENSE,"Boot Image",boot)
$(call declare-container-license-deps,$(INSTALLED_BOOTIMAGE_TARGET),$(INSTALLED_KERNEL_TARGET),$(PRODUCT_OUT)/:/)

UNMOUNTED_NOTICE_VENDOR_DEPS += $(INSTALLED_BOOTIMAGE_TARGET)

.PHONY: bootimage-nodeps
bootimage-nodeps: $(MKBOOTIMG) $(AVBTOOL) $(BOARD_AVB_BOOT_KEY_PATH)
	$(call build_boot_from_kernel_avb_enabled,$(INSTALLED_BOOTIMAGE_TARGET),$(INSTALLED_KERNEL_TARGET))
