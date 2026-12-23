# LCARS watch face

A TNG-style watch face for the Galaxy Watch 5 Pro, built with Google's Watch Face Format, version 1 (Wear OS 4 and later). Personal use only.

It shows the time, date, stardate, steps, heart rate, battery, active time and unread notifications. The WORKOUT and ALARM panels are shortcuts.

- `tools/generate_face.py` writes `watchface/src/main/res/raw/watchface.xml`, the whole design. Change the script, not the XML.
- `tools/build_preview.py` writes `preview.html`, which draws the face in a browser.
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

The font is Antonio, under the SIL Open Font License (`watchface/FONT-LICENSE-OFL.txt`), with its line metrics changed so that text centres in the bars. The bell is the notifications icon from Google Material Icons (Apache 2.0).
