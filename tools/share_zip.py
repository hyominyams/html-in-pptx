#!/usr/bin/env python3
"""Pack a live deck for someone else: one zip with the deck, the add-in manifest, one-click
install / uninstall files and a Korean README.txt. Python 3.8+, standard library only.

  python share_zip.py talk-live.pptx --manifest addin/manifest.xml --out talk-share.zip
  python share_zip.py talk-live.pptx --manifest addin/manifest.xml --site https://you.github.io/talk/

The zip unpacks to one folder named after the deck:
    talk-live/
      talk-live.pptx
      README.txt                 (UTF-8 with BOM + CRLF, so Windows Notepad shows Korean right)
      manifest.xml               (copied unchanged: its <Id> must be the one embed.py used)
      install-windows.cmd  uninstall-windows.cmd       (CRLF)
      install-mac.command  uninstall-mac.command       (stored as executable, unix mode 755)

The .command files keep their executable bit only because each zip entry is written with
create_system = 3 (unix) and external_attr = 0o100755 << 16. Zipping the folder with
Windows Explorer loses it, and the Mac user then has to run `sh install-mac.command`.
"""
import argparse
import os
import re
import sys
import time
import zipfile
from xml.etree import ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_manifest import installer_files, to_bytes  # noqa: E402  (same folder)

README = """{title}
{rule}

■ 그냥 열기
  {deck} 를 열면 됩니다.
  아래 설치를 하지 않으면 움직이는 화면 대신 완성 화면 그림이 보입니다.

■ 움직이게 하기 (처음 한 번만)

  [Windows]
  1. zip 파일의 압축을 풉니다. (압축 파일 안에서 바로 실행하면 안 됩니다)
  2. install-windows.cmd 를 더블클릭합니다.
     "Windows의 PC 보호" 창이 뜨면 [추가 정보] → [실행]을 누릅니다.
     (인터넷에서 받은 파일이라 처음 한 번 나오는 확인 창입니다)
  3. PowerPoint를 모두 닫았다가 다시 열고, {deck} 로 슬라이드 쇼를 합니다.

  [Mac]
  1. zip 파일의 압축을 풉니다.
  2. install-mac.command 를 더블클릭합니다.
     "확인되지 않은 개발자" 경고로 열리지 않으면:
     시스템 설정 → 개인정보 보호 및 보안 → 아래쪽 [그래도 열기]
     또는 터미널에 sh 와 빈칸 하나를 입력하고, install-mac.command 를 터미널 창에 끌어다 놓은 뒤 Enter
  3. PowerPoint를 종료했다가 다시 엽니다.

  [PowerPoint 웹]
  삽입 → 추가 기능 → 내 추가 기능 → 내 추가 기능 업로드 → manifest.xml 선택

■ 필요한 것
  - 인터넷 연결: 슬라이드 화면을 https 웹 주소에서 불러옵니다.
  - Windows는 Microsoft 365 또는 Office 2021 이후를 권장합니다.
  - 회사나 학교 PC는 관리자가 추가 기능을 막아 두었을 수 있습니다. 그래도 그림으로 발표는 됩니다.

■ 발표 팁
  - 화면을 클릭하거나 끌어 보세요.
  - 화면을 클릭한 뒤에도 클리커·방향키로 다음 장에 넘어갑니다.
  - 처음 열 때 몇 초 걸릴 수 있습니다. 발표 전에 슬라이드 쇼를 한 바퀴 넘겨 두세요.

■ 지우기
  uninstall-windows.cmd 또는 uninstall-mac.command 를 실행합니다.
{site}"""


def manifest_info(path):
    root = ET.parse(path).getroot()
    ns = {'o': 'http://schemas.microsoft.com/office/appforoffice/1.1'}
    add_id = (root.findtext('o:Id', namespaces=ns) or '').strip()
    if not add_id:
        sys.exit(f'{path}: no <Id> — is this an Office add-in manifest?')
    dn = root.find('o:DisplayName', ns)
    return add_id, (dn.get('DefaultValue') if dn is not None else 'Live Slide')


def deck_addin_ids(path):
    """add-in ids the deck's live frames point at"""
    with zipfile.ZipFile(path) as z:
        xml = ''.join(z.read(n).decode('utf-8', 'ignore') for n in z.namelist()
                      if re.match(r'ppt/webextensions/webextension\d+\.xml$', n))
    return set(re.findall(r'<we:reference\b[^>]*\bid="([^"]+)"', xml))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('deck', help='the .pptx made by embed.py')
    ap.add_argument('--manifest', required=True, help='the manifest.xml whose id embed.py used')
    ap.add_argument('--out', help='zip to write (default: <deck>-share.zip next to the deck)')
    ap.add_argument('--title', help='first line of README.txt (default: the deck name)')
    ap.add_argument('--site', help='https address where the slides can also be opened in a browser')
    a = ap.parse_args()

    add_id, name = manifest_info(a.manifest)
    used = deck_addin_ids(a.deck)
    if not used:
        print(f'warning: {a.deck} has no live frames (run embed.py first?)')
    elif add_id not in used:
        sys.exit(f'{a.deck} uses add-in id {", ".join(sorted(used))}, but {a.manifest} is {add_id}.\n'
                 'Give the manifest you passed to embed.py, or the slides will not come alive.')

    deck_file = os.path.basename(a.deck)
    stem = os.path.splitext(deck_file)[0]
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.deck)), stem + '-share.zip')
    title = a.title or stem
    site = f'\n■ 설치 없이 브라우저에서 보기\n  {a.site}\n' if a.site else ''
    readme = README.format(title=title, rule='=' * max(20, len(title) * 2), deck=deck_file, site=site)

    def add(z, entry, data, mode=0o644):
        info = zipfile.ZipInfo(f'{stem}/{entry}', time.localtime()[:6])
        info.compress_type = zipfile.ZIP_DEFLATED
        info.create_system = 3                          # unix, so macOS keeps the mode bits
        info.external_attr = (0o100000 | mode) << 16    # regular file + permissions
        z.writestr(info, data)

    with zipfile.ZipFile(out, 'w') as z:
        with open(a.deck, 'rb') as f:
            add(z, deck_file, f.read())
        add(z, 'README.txt', '\ufeff'.encode('utf-8') + readme.replace('\n', '\r\n').encode('utf-8'))
        with open(a.manifest, 'rb') as f:
            add(z, 'manifest.xml', f.read())
        for fname, text in installer_files(add_id, name).items():
            add(z, fname, to_bytes(fname, text), 0o755 if fname.endswith('.command') else 0o644)
    print(f'wrote {out} ({os.path.getsize(out) / 1e6:.1f} MB): {deck_file} + add-in "{name}" {add_id}')


if __name__ == '__main__':
    main()
