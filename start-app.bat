@echo off
title SDMCET ISE Department Portal - Dev Launcher
color 0A

echo ====================================================================
echo  SDMCET Department of Information Science ^& Engineering Portal
echo  Launching Spring Boot Backend (Port 8080) ^& Expo Mobile (Port 8081)
echo ====================================================================
echo.

:: 1. Launch Spring Boot Server in a new window
echo [*] Starting Spring Boot Server (MySQL / REST APIs)...
start "SDMCET Spring Boot Server" cmd /k "cd /d %~dp0server && mvn spring-boot:run"

:: Wait 4 seconds for backend to bootstrap
timeout /t 4 /nobreak >nul

:: 2. Launch Expo Mobile Dev Server in a new window
echo [*] Starting Expo Mobile Application (Web ^& Mobile Metro Bundler)...
start "SDMCET Expo Mobile" cmd /k "cd /d %~dp0mobile-app && npx expo start"

echo.
echo ====================================================================
echo  [SUCCESS] Both servers are launching in separate windows!
echo  - Spring Boot API: http://localhost:8080/api
echo  - Mobile Browser Preview: http://localhost:8081
echo  - Web Portal: cd client ^&^& npm run dev (http://localhost:5173)
echo ====================================================================
echo.
pause
