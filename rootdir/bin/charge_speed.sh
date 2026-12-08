#!/vendor/bin/sh
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#
# mi_thermald resets the charge limit, so keep it at least as strict as the
# speed picked in Settings. A stricter thermal limit is left alone.

NODE=/sys/class/power_supply/battery/charge_control_limit
SPEED=/data/vendor/charge_speed

last=0
while true; do
    want=$(cat $SPEED)
    want=${want:-$last}
    now=$(cat $NODE)
    if [ $now -lt $want ] || { [ $want -lt $last ] && [ $now -eq $last ]; }; then
        echo $want > $NODE
    fi
    last=$want
    sleep 5
done
