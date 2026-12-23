# LCARS watch face

A TNG-style watch face for the Galaxy Watch 5 Pro, built with Google's Watch Face Format, version 1 (Wear OS 4 and later). Personal use only.

It shows the time, date, stardate, steps, heart rate, battery and active time, with one spare data slot.

- `watchface/src/main/res/raw/watchface.xml` is the whole design.
- `tools/build-apk.sh` builds the APK without Gradle.
- `CHANGELOG.md` lists what changed in each version.

The Gradle files come from Google's sample project (Apache 2.0) so that the folder opens in Android Studio. The Gradle build has not been run.

## Signing key

The key is not in this repository. The build expects it at `signing/debug.keystore`. The watch accepts an update only from the key that signed the installed version, so keep a backup.

## Install

    adb pair WATCH_IP:PAIRING_PORT
    adb connect WATCH_IP:PORT
    adb install -r lcars-watchface.apk

## Credits

The font is Antonio, under the SIL Open Font License (`watchface/FONT-LICENSE-OFL.txt`), with its line metrics changed so that text centres in the bars.
