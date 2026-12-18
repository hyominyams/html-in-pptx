@echo off
chcp 65001 >nul
setlocal
rem Installs the "Live Slide" PowerPoint add-in for this Windows user (no admin rights needed).
set "ID=43152b77-bc29-4e0f-8fff-5c99dbe8ffac"
set "SRC=%~dp0manifest.xml"
if not exist "%SRC%" goto :nozip
set "DEST=%LOCALAPPDATA%\LiveSlide\%ID%"
if not exist "%DEST%" mkdir "%DEST%"
copy /y "%SRC%" "%DEST%\manifest.xml" >nul
if errorlevel 1 goto :fail
reg add "HKCU\Software\Microsoft\Office\16.0\WEF\Developer" /v "%ID%" /t REG_SZ /d "%DEST%\manifest.xml" /f >nul
if errorlevel 1 goto :fail
echo.
echo  설치 완료: Live Slide
echo  PowerPoint를 모두 닫았다가 다시 연 뒤 발표 파일을 여세요.
echo.
pause
exit /b 0
:nozip
echo.
echo  manifest.xml 을 찾을 수 없습니다.
echo  zip 파일의 압축을 먼저 푼 다음, 풀린 폴더에서 다시 실행해 주세요.
echo.
pause
exit /b 1
:fail
echo.
echo  설치하지 못했습니다. 회사나 학교 PC라면 관리자가 막아 두었을 수 있습니다.
echo  설치하지 않아도 발표 파일은 그림으로 열립니다.
echo.
pause
exit /b 1
