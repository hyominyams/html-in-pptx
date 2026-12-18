@echo off
chcp 65001 >nul
rem Removes the "Live Slide" PowerPoint add-in for this Windows user.
reg delete "HKCU\Software\Microsoft\Office\16.0\WEF\Developer" /v "43152b77-bc29-4e0f-8fff-5c99dbe8ffac" /f >nul 2>&1
rmdir /s /q "%LOCALAPPDATA%\LiveSlide\43152b77-bc29-4e0f-8fff-5c99dbe8ffac" >nul 2>&1
echo.
echo  지웠습니다: Live Slide
echo.
pause
