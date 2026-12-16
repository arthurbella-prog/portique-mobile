@echo off
chcp 65001 >nul
title Construction de l'APK Portique Mobile
cd /d "%~dp0"
echo ==============================================================
echo   PORTIQUE MOBILE 3.1 - construction de l'APK Android
echo   Prerequis : Node.js 20+ et Android Studio (SDK + JDK 21)
echo ==============================================================
where node >nul 2>nul || (echo [!] Node.js introuvable : installez-le depuis https://nodejs.org puis relancez. & pause & exit /b 1)
if not defined JAVA_HOME if exist "%ProgramFiles%\Android\Android Studio\jbr\bin\java.exe" set "JAVA_HOME=%ProgramFiles%\Android\Android Studio\jbr"
if not defined ANDROID_HOME if exist "%LOCALAPPDATA%\Android\Sdk" set "ANDROID_HOME=%LOCALAPPDATA%\Android\Sdk"
if not defined ANDROID_HOME (echo [!] SDK Android introuvable : ouvrez une fois Android Studio pour l'installer. & pause & exit /b 1)
echo JAVA_HOME    = %JAVA_HOME%
echo ANDROID_HOME = %ANDROID_HOME%
call npm install || (pause & exit /b 1)
call npx cap sync android || (pause & exit /b 1)
pushd android
call gradlew.bat assembleDebug || (popd & pause & exit /b 1)
popd
copy /y "android\app\build\outputs\apk\debug\app-debug.apk" "Portique-3.1.apk" >nul
echo.
echo  APK pret : %CD%\Portique-3.1.apk
echo  Copiez-le sur le telephone (cable, WhatsApp, Drive...) puis ouvrez-le
echo  (autorisez l'installation d'applications de sources inconnues).
pause
