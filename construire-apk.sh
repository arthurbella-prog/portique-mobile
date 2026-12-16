#!/bin/sh
# Construction de l'APK Portique Mobile (Linux / macOS). Prérequis : Node.js 20+, JDK 21, SDK Android (ANDROID_HOME).
set -e
cd "$(dirname "$0")"
npm install
npx cap sync android
cd android && chmod +x gradlew && ./gradlew assembleDebug && cd ..
cp android/app/build/outputs/apk/debug/app-debug.apk Portique-3.1.apk
echo "APK prêt : $(pwd)/Portique-3.1.apk"
