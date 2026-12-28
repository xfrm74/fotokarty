#!/bin/sh
# Sestaví APK bez Gradlu. Potřebuje Android SDK (ANDROID_HOME) a JDK 17+.
#   KLIC=cesta/klic.jks HESLO=cesta/heslo.txt sh android/sestav.sh [vystup.apk]
# Nová verze jde nainstalovat přes starou jen se stejným klíčem.
set -eu
: "${ANDROID_HOME:?}" "${KLIC:?}" "${HESLO:?}"
koren=$(cd "$(dirname "$0")/.." && pwd)
vystup=$(realpath -m "${1:-fotoprirucka.apk}")
nastroje=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)
sdk=$(ls "$ANDROID_HOME"/platforms/*/android.jar | sort -V | tail -1)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

mkdir -p "$tmp/assets/obsah/scripts" "$tmp/classes" "$tmp/dex"
cp -r "$koren/android/web" "$tmp/assets/web"
cp -r "$koren/karty" "$koren/kresby" "$koren/zaklady" "$tmp/assets/obsah/"
cp "$koren/scripts/sceny.txt" "$tmp/assets/obsah/scripts/"

"$nastroje/aapt2" compile --dir "$koren/android/res" -o "$tmp/res.zip"
"$nastroje/aapt2" link -I "$sdk" --manifest "$koren/android/AndroidManifest.xml" \
    -A "$tmp/assets" -o "$tmp/zaklad.apk" "$tmp/res.zip"
javac -nowarn --release 17 -classpath "$sdk" -d "$tmp/classes" "$koren"/android/java/cz/fotoprirucka/*.java
"$nastroje/d8" --release --min-api 29 --lib "$sdk" --output "$tmp/dex" $(find "$tmp/classes" -name '*.class')
(cd "$tmp/dex" && zip -q "$tmp/zaklad.apk" classes.dex)
"$nastroje/zipalign" -f 4 "$tmp/zaklad.apk" "$tmp/zarovnane.apk"
"$nastroje/apksigner" sign --ks "$KLIC" --ks-pass "file:$HESLO" --out "$vystup" "$tmp/zarovnane.apk"
"$nastroje/apksigner" verify "$vystup"
echo "$vystup"
