#!/bin/sh
# Crea Tombola.apk. Su Debian/Ubuntu servono:
#   apt install aapt apksigner zipalign dalvik-exchange libandroid-23-java default-jdk-headless
# Uso: KEYSTORE=/percorso/chiave.jks KEYSTORE_PASS=... ./build.sh
set -e
cd "$(dirname "$0")"
: "${KEYSTORE:?indica il file della chiave di firma}" "${KEYSTORE_PASS:?indica la password della chiave}"
J=${ANDROID_JAR:-/usr/lib/android-sdk/platforms/android-23/android.jar}
export KEYSTORE_PASS
rm -rf build; mkdir -p build/cls build/assets
cp ../app/index.html ../app/voce-*.js ../app/cartelle.js build/assets/
javac -nowarn -source 8 -target 8 -bootclasspath "$J" -d build/cls src/it/tombola/sacchetto/Main.java
dalvik-exchange --dex --min-sdk-version=24 --output=build/classes.dex build/cls
aapt package -f -M AndroidManifest.xml -S res -A build/assets -I "$J" -F build/u.apk
(cd build && aapt add u.apk classes.dex && zipalign -f 4 u.apk a.apk)
apksigner sign --ks "$KEYSTORE" --ks-pass env:KEYSTORE_PASS --out ../Tombola.apk build/a.apk
rm -f ../Tombola.apk.idsig
echo "Fatto: Tombola.apk"
