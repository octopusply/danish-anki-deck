@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Dansk A2-B2 (full deck): generating sentence audio and building the deck. This takes 15-30 minutes.
set "PY="
for %%P in ("%USERPROFILE%\miniforge3\python.exe" "%USERPROFILE%\anaconda3\python.exe" "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" "%LOCALAPPDATA%\Programs\Python\Python311\python.exe") do (
  if not defined PY if exist %%P set "PY=%%~P"
)
if not defined PY where py >nul 2>nul && set "PY=py"
if not defined PY (
  echo Python not found. Install Python from python.org, then run this again.
  goto :fail
)
"%PY%" -m pip --version >nul 2>nul
if errorlevel 1 "%PY%" -m ensurepip --upgrade
"%PY%" -m pip install --quiet --user edge-tts genanki
if errorlevel 1 goto :fail
"%PY%" add_audio.py --entries work\entries_full.json --media media_full
if errorlevel 1 goto :fail
"%PY%" build.py --entries work\entries_full.json --media media_full --out dist\Dansk_A2-B2.apkg --tsv dist\Dansk_A2-B2.tsv
if errorlevel 1 goto :fail
echo.
echo SUCCESS. Now import dist\Dansk_A2-B2.apkg into Anki.
pause
exit /b 0
:fail
echo.
echo FAILED. If some audio files failed, just run this again. Otherwise send Claude a screenshot.
pause
exit /b 1
