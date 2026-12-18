#!/bin/sh
# Installs the "Live Slide" PowerPoint add-in for this Mac user.
SRC="$(cd "$(dirname "$0")" && pwd)/manifest.xml"
DIR="$HOME/Library/Containers/com.microsoft.Powerpoint/Data/Documents/wef"
if [ ! -f "$SRC" ]; then
  echo "manifest.xml 을 찾을 수 없습니다. zip 압축을 먼저 풀고, 풀린 폴더에서 다시 실행해 주세요."
  exit 1
fi
mkdir -p "$DIR" && cp "$SRC" "$DIR/43152b77-bc29-4e0f-8fff-5c99dbe8ffac.manifest.xml" || { echo "설치하지 못했습니다."; exit 1; }
echo '설치 완료: Live Slide'
echo "PowerPoint를 종료했다가 다시 연 뒤 발표 파일을 여세요."
