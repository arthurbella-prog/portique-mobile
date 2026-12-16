@echo off
chcp 65001 >nul
rem Lance Portique Mobile dans le navigateur de l'ordinateur (et des téléphones du même réseau Wi-Fi).
cd /d "%~dp0www"
set PY=python
if exist "%~dp0..\runtime\python.exe" set "PY=%~dp0..\runtime\python.exe"
echo Ouvrez http://localhost:8080 (ou http://ADRESSE-IP-DU-PC:8080 sur le telephone).
start "" http://localhost:8080
"%PY%" -m http.server 8080
