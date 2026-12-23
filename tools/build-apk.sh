#!/bin/sh
# Builds the APK without Gradle. Needs aapt2, zipalign and apksigner.
# Usage: tools/build-apk.sh path/to/android.jar
set -e
cd "$(dirname "$0")/.."
B=$(mktemp -d)
aapt2 compile --dir watchface/src/main/res -o "$B/res.zip"
sed 's/<manifest /<manifest package="com.tyler.lcarswatchface" /' watchface/src/main/AndroidManifest.xml > "$B/AndroidManifest.xml"
aapt2 link -I "$1" --manifest "$B/AndroidManifest.xml" \
  --min-sdk-version 33 --target-sdk-version 34 --version-code 1 --version-name 1.0.0 \
  -o "$B/raw.apk" "$B/res.zip"
zipalign -f 4 "$B/raw.apk" lcars-watchface.apk
apksigner sign --ks signing/debug.keystore --ks-pass pass:android lcars-watchface.apk
