Device tree for Redmi Note 14 Pro 4G (obsidian)
===============================================

The Redmi Note 14 Pro 4G (codenamed _"obsidian"_) is a mid-range smartphone
from Xiaomi.

| Basic                   | Spec Sheet                              |
| ----------------------: | :-------------------------------------- |
| Model                   | 24116RACCG                              |
| CPU                     | Octa-core, up to 2.2 GHz                |
| Chipset                 | MediaTek Helio G100-Ultra (MT6789)      |
| GPU                     | Mali-G57 MC2                            |
| Memory                  | 8/12 GB RAM                             |
| Shipped Android Version | 14                                      |
| Storage                 | 256/512 GB                              |
| Battery                 | 5500 mAh, 45 W charging                 |
| Display                 | 6.67" AMOLED, 1080 x 2400, 120 Hz       |
| Rear cameras            | 200 MP main, 8 MP ultrawide, 2 MP macro |
| Front camera            | 32 MP                                   |

## Building

Add the [local manifest](https://github.com/xiaomi-obsidian-dev/android_local_manifests)
to a LineageOS based source tree, sync, then run:

    source build/envsetup.sh
    breakfast obsidian
    brunch obsidian

**Copyright 2026 The LineageOS Project**
