/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

package org.lineageos.obsidian.parts;

import android.app.Application;
import android.content.ContentResolver;
import android.database.ContentObserver;
import android.hardware.biometrics.BiometricStateListener;
import android.hardware.fingerprint.FingerprintManager;
import android.os.Handler;
import android.os.IBinder;
import android.os.Looper;
import android.os.Parcel;
import android.os.RemoteException;
import android.os.ServiceManager;
import android.provider.Settings;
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

    private static final String TOUCH = "vendor.xiaomi.hw.touchfeature.ITouchFeature";
    private static final int TOUCH_SET_MODE_VALUE = 9;
    private static final int TOUCH_ID = 0;
    private static final int TOUCH_MODE_DOUBLE_TAP = 14;

    private static final int FAST_CHARGE = 2;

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

        getContentResolver().registerContentObserver(
                Settings.Secure.getUriFor(Settings.Secure.DOUBLE_TAP_TO_WAKE), false,
                new ContentObserver(new Handler(Looper.getMainLooper())) {
                    @Override
                    public void onChange(boolean selfChange) {
                        updateDoubleTapToWake();
                    }
                });
        updateDoubleTapToWake();

        getContentResolver().registerContentObserver(
                Settings.System.getUriFor(Settings.System.PEAK_REFRESH_RATE), false,
                new ContentObserver(new Handler(Looper.getMainLooper())) {
                    @Override
                    public void onChange(boolean selfChange) {
                        updateRefreshRate();
                    }
                });
        updateRefreshRate();

        setDefaultChargingSpeed();
    }

    // Lineage defaults to the fastest mode, which runs this phone hot
    private void setDefaultChargingSpeed() {
        try {
            Class<?> system = Class.forName("lineageos.providers.LineageSettings$System");
            String key = (String) system.getField("FAST_CHARGE_MODE").get(null);
            ContentResolver resolver = getContentResolver();
            if (system.getMethod("getString", ContentResolver.class, String.class)
                    .invoke(null, resolver, key) == null) {
                system.getMethod("putInt", ContentResolver.class, String.class, int.class)
                        .invoke(null, resolver, key, FAST_CHARGE);
            }
        } catch (ReflectiveOperationException e) {
            Log.i(TAG, "No Lineage charging speed setting");
        }
    }

    // Minimum equals peak so the panel never switches modes, switching flickers.
    private void updateRefreshRate() {
        float peak = Settings.System.getFloat(getContentResolver(),
                Settings.System.PEAK_REFRESH_RATE,
                getResources().getInteger(
                        com.android.internal.R.integer.config_defaultPeakRefreshRate));
        Settings.System.putFloat(
                getContentResolver(), Settings.System.MIN_REFRESH_RATE, Math.max(peak, 60f));
    }

    private void updateDoubleTapToWake() {
        int enabled = Settings.Secure.getInt(
                getContentResolver(), Settings.Secure.DOUBLE_TAP_TO_WAKE, 0);
        transact(TOUCH, TOUCH_SET_MODE_VALUE, TOUCH_ID, TOUCH_MODE_DOUBLE_TAP, enabled);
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
