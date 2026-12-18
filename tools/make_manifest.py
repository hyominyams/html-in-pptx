#!/usr/bin/env python3
"""Make your own copy of the Live Slide content add-in: a manifest.xml with a fresh id that
points at the add-in page you host (addin/index.html on any free https host), plus one-click
install / uninstall files for Windows and macOS to hand out with your deck.

Python 3.8+, standard library only.

  python make_manifest.py --host https://YOU.github.io/REPO/addin/ --name "My Live Slides" --out my-addin

writes  my-addin/manifest.xml
        my-addin/install-windows.cmd   my-addin/uninstall-windows.cmd   (CRLF, Korean messages)
        my-addin/install-mac.command   my-addin/uninstall-mac.command   (executable)

To hand a deck to someone, put it in one zip with these files: tools/share_zip.py.
"""
import argparse
import os
import stat
import sys
import uuid
from urllib.parse import urlparse
from xml.sax.saxutils import escape, quoteattr

MANIFEST = """<?xml version="1.0" encoding="UTF-8"?>
<!-- {name}: a content add-in that shows one web page inside a PowerPoint slide.
     Each inserted copy keeps its own page address in the presentation (setting "url"). -->
<OfficeApp xmlns="http://schemas.microsoft.com/office/appforoffice/1.1"
           xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
           xsi:type="ContentApp">
  <Id>{id}</Id>
  <Version>{version}</Version>
  <ProviderName>{provider}</ProviderName>
  <DefaultLocale>ko-KR</DefaultLocale>
  <DisplayName DefaultValue={name_attr}/>
  <Description DefaultValue={desc_attr}/>
  <IconUrl DefaultValue="{host}icon-32.png"/>
  <HighResolutionIconUrl DefaultValue="{host}icon-64.png"/>
  <SupportUrl DefaultValue="{support}"/>
  <AppDomains>
{domains}
  </AppDomains>
  <Hosts>
    <Host Name="Presentation"/>
  </Hosts>
  <DefaultSettings>
    <SourceLocation DefaultValue="{host}"/>
    <RequestedWidth>960</RequestedWidth>
    <RequestedHeight>540</RequestedHeight>
  </DefaultSettings>
  <Permissions>ReadDocument</Permissions>
  <AllowSnapshot>true</AllowSnapshot>
</OfficeApp>
"""

# Windows: PowerPoint loads add-ins listed under this key (per user, no admin rights needed).
# Written with CRLF line endings (LF-only .cmd files break apart after chcp 65001), plain
# goto labels instead of ( ) blocks, and a check for "run from inside the zip".
WIN_INSTALL = r"""@echo off
chcp 65001 >nul
setlocal
rem Installs the "{cmd_name}" PowerPoint add-in for this Windows user (no admin rights needed).
set "ID={id}"
set "SRC=%~dp0manifest.xml"
if not exist "%SRC%" goto :nozip
set "DEST=%LOCALAPPDATA%\LiveSlide\%ID%"
if not exist "%DEST%" mkdir "%DEST%"
copy /y "%SRC%" "%DEST%\manifest.xml" >nul
if errorlevel 1 goto :fail
reg add "HKCU\Software\Microsoft\Office\16.0\WEF\Developer" /v "%ID%" /t REG_SZ /d "%DEST%\manifest.xml" /f >nul
if errorlevel 1 goto :fail
echo.
echo  설치 완료: {cmd_name}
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
"""
WIN_UNINSTALL = r"""@echo off
chcp 65001 >nul
rem Removes the "{cmd_name}" PowerPoint add-in for this Windows user.
reg delete "HKCU\Software\Microsoft\Office\16.0\WEF\Developer" /v "{id}" /f >nul 2>&1
rmdir /s /q "%LOCALAPPDATA%\LiveSlide\{id}" >nul 2>&1
echo.
echo  지웠습니다: {cmd_name}
echo.
pause
"""
# macOS: PowerPoint loads manifests from this folder (sideloading on Mac).
MAC_INSTALL = """#!/bin/sh
# Installs the "{sh_name}" PowerPoint add-in for this Mac user.
SRC="$(cd "$(dirname "$0")" && pwd)/manifest.xml"
DIR="$HOME/Library/Containers/com.microsoft.Powerpoint/Data/Documents/wef"
if [ ! -f "$SRC" ]; then
  echo "manifest.xml 을 찾을 수 없습니다. zip 압축을 먼저 풀고, 풀린 폴더에서 다시 실행해 주세요."
  exit 1
fi
mkdir -p "$DIR" && cp "$SRC" "$DIR/{id}.manifest.xml" || {{ echo "설치하지 못했습니다."; exit 1; }}
echo '설치 완료: {sh_name}'
echo "PowerPoint를 종료했다가 다시 연 뒤 발표 파일을 여세요."
"""
MAC_UNINSTALL = """#!/bin/sh
# Removes the "{sh_name}" PowerPoint add-in for this Mac user.
rm -f "$HOME/Library/Containers/com.microsoft.Powerpoint/Data/Documents/wef/{id}.manifest.xml"
echo '지웠습니다: {sh_name}'
"""


def cmd_safe(text):
    """make a name safe inside cmd echo/rem lines"""
    text = text.replace('%', '%%').replace('"', "'")
    for ch in '^&|<>':
        text = text.replace(ch, '^' + ch)
    return text


def installer_files(add_id, name):
    """{file name: text} for the four install / uninstall files (use the newline rule in write_installers)"""
    f = dict(id=add_id, cmd_name=cmd_safe(name), sh_name=name.replace("'", "'\\''"))
    return {
        'install-windows.cmd': WIN_INSTALL.format(**f),
        'uninstall-windows.cmd': WIN_UNINSTALL.format(**f),
        'install-mac.command': MAC_INSTALL.format(**f),
        'uninstall-mac.command': MAC_UNINSTALL.format(**f),
    }


def to_bytes(name, text):
    """CRLF for .cmd, LF for everything else; UTF-8 without BOM (a BOM breaks @echo off)"""
    text = text.replace('\r\n', '\n')
    if name.endswith('.cmd'):
        text = text.replace('\n', '\r\n')
    return text.encode('utf-8')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--host', required=True, help='https address of the folder serving addin/index.html (ends with /)')
    ap.add_argument('--name', default='Live Slide', help='name shown in PowerPoint')
    ap.add_argument('--provider', default=None, help='provider name (default: the add-in name)')
    ap.add_argument('--description', default='슬라이드 안에 웹 페이지를 그대로 띄웁니다.')
    ap.add_argument('--id', default=None, help='keep an existing add-in id (default: a new one)')
    ap.add_argument('--version', default='1.0.0.0')
    ap.add_argument('--domain', action='append', default=[], help='extra https origin the add-in may navigate to')
    ap.add_argument('--out', default='.', help='folder to write into')
    a = ap.parse_args()

    host = a.host if a.host.endswith('/') else a.host + '/'
    u = urlparse(host)
    if u.scheme != 'https' or not u.netloc:
        sys.exit('--host must be an https:// address (PowerPoint only loads add-ins over https)')
    add_id = a.id or str(uuid.uuid4())
    origins = [f'https://{u.netloc}'] + [d.rstrip('/') for d in a.domain]
    domains = '\n'.join(f'    <AppDomain>{escape(d)}</AppDomain>' for d in dict.fromkeys(origins))
    fields = dict(id=add_id, version=a.version, name=escape(a.name), provider=escape(a.provider or a.name),
                  name_attr=quoteattr(a.name), desc_attr=quoteattr(a.description), host=escape(host),
                  support=escape(host), domains=domains)

    os.makedirs(a.out, exist_ok=True)
    files = {'manifest.xml': MANIFEST.format(**fields)}
    files.update(installer_files(add_id, a.name))
    for name, text in files.items():
        path = os.path.join(a.out, name)
        with open(path, 'wb') as f:
            f.write(to_bytes(name, text))
        if name.endswith('.command'):
            os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    print(f'add-in id {add_id}')
    print(f'wrote {", ".join(files)} to {os.path.abspath(a.out)}')


if __name__ == '__main__':
    main()
