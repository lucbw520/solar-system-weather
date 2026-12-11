#!/bin/bash
# 手工编译 APK（需 JDK 17 + Android SDK build-tools 34 + platform android-34）
set -e
BT=${BT:-$HOME/workspace/android-tools/sdk/build-tools/34.0.0}
AJ=${AJ:-$HOME/workspace/android-tools/sdk/platforms/android-34/android.jar}
cd "$(dirname "$0")"
mkdir -p build/classes build/dex
cp ../index.html assets/index.html
mkdir -p assets/tex && cp ../assets/tex/* assets/tex/
$BT/aapt2 compile --dir res -o build/res.zip
$BT/aapt2 link -o build/unsigned.apk -I $AJ --manifest AndroidManifest.xml -A assets build/res.zip
javac -cp $AJ -d build/classes src/com/blue/solarweather/MainActivity.java
$BT/d8 --lib $AJ --output build/dex build/classes/com/blue/solarweather/MainActivity.class 'build/classes/com/blue/solarweather/MainActivity$1.class'
(cd build/dex && zip -q ../unsigned.apk classes.dex)
$BT/zipalign -f 4 build/unsigned.apk build/aligned.apk
[ -f build/debug.keystore ] || keytool -genkeypair -keystore build/debug.keystore -storepass android -keypass android -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Blue, O=SolarWeather, C=CN"
$BT/apksigner sign --ks build/debug.keystore --ks-pass pass:android --key-pass pass:android --out solar-weather.apk build/aligned.apk
echo "APK: $(pwd)/solar-weather.apk"
