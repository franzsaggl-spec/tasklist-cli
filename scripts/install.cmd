@echo off
setlocal

where uv >nul 2>nul
if %errorlevel% neq 0 (
  powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/install.ps1 | iex"
  set "PATH=%USERPROFILE%\.local\bin;%PATH%"
)

uv tool install tasklist-cli --upgrade >nul 2>nul
if %errorlevel% neq 0 (
  echo install failed
  exit /b 1
)

echo tasklist installed. Run: tasklist --help
