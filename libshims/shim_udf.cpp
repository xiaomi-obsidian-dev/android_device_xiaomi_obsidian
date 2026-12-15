/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#include <unwindstack/Elf.h>

using unwindstack::Elf;
using unwindstack::MapInfo;

extern "C" uint64_t _ZN11unwindstack3Elf8GetRelPcEmPNS_7MapInfoE(Elf* elf, uint64_t pc,
                                                                 MapInfo* map_info) {
    return elf->GetRelPc(pc, map_info);
}
