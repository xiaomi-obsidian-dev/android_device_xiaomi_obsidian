/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

package org.lineageos.obsidian.parts;

import android.app.Application;
import android.hardware.biometrics.BiometricStateListener;
import android.hardware.fingerprint.FingerprintManager;
import android.os.IBinder;
import android.os.Parcel;
import android.os.RemoteException;
import android.os.ServiceManager;
import android.util.Log;

/** Drives the Xiaomi vendor services the way MIUI does. */
public class ObsidianParts extends Application {
    private static final String TAG = "ObsidianParts";
    private static final String FINGERPRINT =
            "vendor.xiaomi.hardware.fingerprintextension.IXiaomiFingerprint";

    private static final int COMMAND_ENROLLED = 1;
    private static final int COMMAND_SCAN = 4;
    private static final int SCAN_AUTH = 1;
    private static final int SCAN_IDLE = 2;
    private static final int SCAN_ENROLL = 3;

    private final BiometricStateListener mListener = new BiometricStateListener() {
        @Override
        public void onStateChanged(int state) {
            extCmd(COMMAND_SCAN, state == STATE_IDLE ? SCAN_IDLE
                    : state == STATE_ENROLLING ? SCAN_ENROLL : SCAN_AUTH);
        }

        @Override
        public void onEnrollmentsChanged(int userId, int sensorId, boolean hasEnrollments) {
            // Keeps the sensor touch armed while the screen is off.
            // Never send 0, it also disables the touch needed to enroll again.
            if (hasEnrollments) {
                extCmd(COMMAND_ENROLLED, 1);
            }
        }
    };

    @Override
    public void onCreate() {
        super.onCreate();
        FingerprintManager manager = getSystemService(FingerprintManager.class);
        if (manager != null) {
            manager.registerBiometricStateListener(mListener);
        }
    }

    private void extCmd(int command, int value) {
        // Fingerprint HAL: transaction 1 is extCmd(command, value)
        transact(FINGERPRINT, IBinder.FIRST_CALL_TRANSACTION, command, value);
    }

    private static void transact(String descriptor, int code, int... args) {
        IBinder binder = ServiceManager.getService(descriptor + "/default");
        if (binder == null) {
            Log.w(TAG, "Missing service: " + descriptor);
            return;
        }
        Parcel data = Parcel.obtain();
        Parcel reply = Parcel.obtain();
        try {
            data.writeInterfaceToken(descriptor);
            for (int arg : args) {
                data.writeInt(arg);
            }
            binder.transact(code, data, reply, 0);
            reply.readException();
        } catch (RemoteException | RuntimeException e) {
            Log.w(TAG, descriptor + " transaction " + code + " failed", e);
        } finally {
            reply.recycle();
            data.recycle();
        }
    }
}
