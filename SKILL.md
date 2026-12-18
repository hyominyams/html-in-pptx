---
name: html-in-pptx
description: PowerPoint(.pptx) 슬라이드 안에 움직이고 클릭되는 HTML 웹 페이지를 넣을 때 사용한다. 인터랙티브 HTML 슬라이드·덱 만들기, 9가지 디자인 스타일 중 고르기와 "더 고급스럽게/귀엽게/강렬하게/차분하게" 같은 디자인 방향 바꾸기, 무료 콘텐츠 추가 기능(Live Slide)으로 PPTX에 내장, GitHub Pages 무료 호스팅, 받는 사람용 한 번 클릭 설치 zip, 끊김 없는 60fps 홍보 영상 렌더링까지 다룬다. "PPT 안에 HTML", "PPTX에 웹 넣기", "인터랙티브 PPT", "움직이는 슬라이드", "슬라이드 디자인·스타일 바꿔줘", "Web Viewer 대신", interactive HTML slides, live web content in PowerPoint, slide design style, no paid add-ins.
---

# HTML in PPTX (Live Slide)

슬라이드 한 장 = https로 올린 웹 페이지 한 개. PowerPoint의 **콘텐츠 추가 기능**이 그 페이지를 슬라이드 위에 띄운다.
유료 추가 기능 대신 이 스킬의 무료 추가 기능 **Live Slide**를 쓴다. 모든 경로는 이 스킬 폴더(저장소 루트) 기준이다.
공개 사본: https://hyominyams.github.io/html-in-pptx/ (저장소 github.com/hyominyams/html-in-pptx)

## 언제 무엇을 쓰나

| 요청 | 할 일 |
|---|---|
| 새 인터랙티브 슬라이드·덱 | 아래 "작업 순서" 전체 (디자인 방향부터) |
| 디자인 방향 바꾸기 ("더 ~하게", "swiss-grid로") | 아래 "방향 바꾸기" |
| 기존 PPTX에 웹 화면 넣기 | `tools/embed.py` |
| 내 추가 기능 / 설치 파일 | `tools/make_manifest.py` |
| 다른 사람에게 보내기 (pptx + 설치 파일) | `tools/share_zip.py` |
| 매끄러운 홍보 영상 | `tools/render_frames.mjs` (화면 녹화 금지: PowerPoint는 추가 기능을 초당 ~15장만 내보냄) |
| 사람에게 설명 | `README.md`를 가리키거나 요약 |

## 작업 순서

1. **디자인 방향 (코드보다 먼저).**
   - `styles/DESIGN.md`를 읽는다. 요청에서 신호 5가지(청중, 목적, 분위기, 고정 조건, 발표 환경)를 뽑고 §2 표로 스타일 하나를 고른다. 섞을 때는 토큰은 한 스타일, 모션은 다른 스타일에서 가져온다.
   - 고른 `styles/<스타일>.md`를 읽는다. 사용자가 직접 고르고 싶어 하면 `styles/gallery.html`(위 공개 사본의 `/styles/gallery.html`)을 보여 준다.
   - §3 형식의 짧은 **디자인 브리프**를 사용자에게 보여 준다.
   - **표지 1장을 먼저** 만들어 스크린샷으로 보여 주고, 확인을 받은 뒤 나머지를 만든다.
2. **페이지 작성.** `template/index.html`을 장마다 복사한다(예: `slides/01-cover/index.html`).
   - `:root` 토큰 블록(16개)을 고른 스타일의 블록으로 **통째로** 바꾼다. 색, 글꼴, 모서리, 그림자, 이징은 토큰으로만 쓴다.
   - 그 스타일의 모션과 시그니처 요소를 쓴다. 시그니처는 장마다 같은 자리에 둔다. DESIGN.md §5 공통 규칙(글자 크기, 대비, 등장 1.2초 이내, 번쩍임 금지, 가장자리 96px)을 지킨다.
   - 런타임 블록(`Live: tiny runtime (keep)`)은 그대로 두고 content 부분만 바꾼다.
   - 디자인 캔버스는 1920×1080 고정이다. 좌표는 `Live.toStage()`, 포인터는 `Live.pointer`로 받는다.
   - 움직임은 `Live.loop((dt, t) => …)`, CSS 애니메이션·트랜지션, GSAP만 쓴다. `setTimeout`, `setInterval`, `Date.now`, `performance.now`로 움직임을 만들지 않는다(녹화 시계를 안 따름).
   - 등장 효과는 `Live.onEnter`나 `.enter` 클래스에 건다. 다시 보일 때마다 재생된다.
   - `?still`이면 완성 상태가 바로 보여야 한다(대체 그림 캡처용). 등장 효과가 끝 상태로 가는지 확인한다.
   - 글꼴, 이미지, 라이브러리는 같은 사이트에 둔다. 외부 CDN에 기대지 않는다. 글꼴 받는 곳은 DESIGN.md §5.
   - 스크린샷: 깔린 Chrome/Edge를 `--headless=new --window-size=1920,1080 --virtual-time-budget=4000 --screenshot=out.png "<주소>?still"`로 실행한다(`embed.py`의 `capture()`와 같은 방식). 로컬 파일은 `file:///` 주소로 된다.
3. **호스팅.** 무료 https 호스팅(GitHub Pages: Settings → Pages → main, `/` 또는 `/docs`)에 올린다. 주소는 반드시 `https://`.
4. **추가 기능.**
   - 공용: `addin/manifest.xml`과 `addin/install-*`. 이 저장소의 GitHub Pages(`/addin/`)에서 서비스된다.
   - 전용(오래 쓸 덱에 권장): `addin/` 폴더를 사용자의 Pages에 올리고 `python tools/make_manifest.py --host https://…/addin/ --name "…" --out my-addin`. 새 id와 설치·삭제 파일이 생긴다. 이미 배포한 id는 `--id`로 유지한다.
   - 설치: Windows `install-windows.cmd`(HKCU\Software\Microsoft\Office\16.0\WEF\Developer, 관리자 불필요), Mac `install-mac.command`(~/Library/Containers/com.microsoft.Powerpoint/Data/Documents/wef), 웹은 삽입 → 추가 기능 → 내 추가 기능 업로드. 설치 뒤 PowerPoint를 다시 연다.
5. **PPTX에 넣기.**
   `python tools/embed.py in.pptx out.pptx --manifest <설치한 manifest.xml> --urls urls.txt --capture`
   - urls.txt는 N번째 줄이 N번 슬라이드 주소다. 빈 줄이나 `-`는 건너뛴다. 한 장씩은 `--url N=https://…`로 준다.
   - `--capture`는 깔린 Chrome/Edge로 대체 그림을 찍는다. 캡처 주소에 `?still`을 붙인다. 브라우저가 없는 환경이면 `--image N=그림`을 준다.
   - `--box l,t,w,h`(%)는 일부 영역에만 넣을 때 쓴다. 원래 슬라이드 내용은 그 아래 남는다. 표준 라이브러리만 쓴다.
6. **보내기.** `python tools/share_zip.py out.pptx --manifest <같은 manifest.xml> [--site https://…]`
   - pptx, manifest, 설치·삭제 파일, 한국어 README.txt를 한 zip에 담는다. pptx의 추가 기능 id가 manifest와 다르면 멈춘다.
   - 손으로 zip을 만들 때: `.command`는 실행 권한이 남아야 한다(Python `ZipInfo.create_system = 3`, `external_attr = 0o100755 << 16`). `.cmd`는 CRLF여야 한다. Windows 탐색기로 압축하면 권한이 사라진다.
   - 받는 사람 첫 실행: Windows는 SmartScreen("Windows의 PC 보호" → 추가 정보 → 실행), Mac은 Gatekeeper(시스템 설정 → 개인정보 보호 및 보안 → 그래도 열기, 또는 `sh install-mac.command`). README.txt에 적혀 있다.
7. **검증.** 아래 "확인"을 끝까지 한다.

## 방향 바꾸기

사용자가 "더 고급스럽게", "아이들용으로", "다른 스타일로" 등을 말하면:

1. DESIGN.md §4 표에서 그 말에 맞는 조정과 목표 스타일을 찾는다. 무엇을 바꿀지 한두 줄로 먼저 말한다.
2. **모든 장**에 같은 순서로 적용한다: 토큰 블록 → 모션(`--ease`, `--dur`, 등장 방식) → 시그니처 요소. 내용과 구조는 그대로 둔다.
3. 표지와 가장 복잡한 장 하나를 `?still`로 찍어 보여 주고 확인을 받는다.
4. 다시 올리면(push) 라이브 화면은 저절로 바뀐다. **대체 그림만** 새로 찍는다. **원본 pptx**로 `embed.py --capture`를 다시 돌린다(이미 넣은 파일에 또 돌리면 프레임이 두 겹). 보낸 zip이 있으면 `share_zip.py`도 다시 돌린다.

## 확인

- `out.pptx`를 다시 열어 본다(가능하면 PowerPoint에서). 라이브 개체는 PowerPoint COM에서 `Shape.Type == 27`(msoContentApp)로 보인다.
- 슬라이드쇼에서 장마다 확인한다:
  - 페이지가 보이는지(빈 화면 아님)
  - 클릭·드래그가 되는지
  - 클릭 뒤에도 방향키로 넘어가는지
  - 다른 장에 갔다가 돌아와도 정상인지
- 추가 기능이 없는 상태도 생각한다. 대체 그림이 그 장의 내용을 대신 전하는지 본다.
- 사용자 화면이나 모니터를 쓰는 확인은 먼저 사용자에게 묻는다. 헤드리스 브라우저 확인은 화면을 쓰지 않는다.

## 함정 (실제로 겪은 것)

- PowerPoint는 페이지를 **숨긴 채 0×0으로 먼저 로드**한다. 이때 캔버스 크기를 재거나 0 크기 캔버스를 `drawImage`하면 예외가 나서 루프가 죽는다. 템플릿은 보일 때까지 기다리고, 루프 오류를 잡는다.
- 보였다 숨었다 하면서 **등장 애니메이션이 중간에 끊긴다.** GSAP `from()`이 중간 상태를 시작값으로 잡아 요소가 뒤집힌 채 남을 수 있다. 다시 보일 때는 이전 인트로를 끝내고 새로 재생한다.
- 웹 화면을 클릭하면 **키 입력을 페이지가 가져간다.** 페이지에서 `parent.postMessage({type:'live-slide', action:'next'|'prev'}, '*')`로 넘긴다(템플릿에 포함).
- **https만 된다.** 다른 사이트를 띄우면 `X-Frame-Options`/`frame-ancestors`로 막힐 수 있다.
- 매니페스트 **id가 바뀌면** 기존 PPTX의 라이브 개체가 그 추가 기능을 못 찾는다. 배포한 id는 바꾸지 않는다.
- Windows Office 2016/2019 일부는 구형 웹 엔진이라 최신 JS가 안 돌 수 있다. Office 2021 / Microsoft 365를 권한다.
- 한 굵기만 있는 글꼴(Black Han Sans, Do Hyeon, Jua)에 큰 `--display-weight`를 주면 가짜 굵게가 생긴다. 템플릿의 `font-synthesis: none`을 지운다면 주의한다.
- **영상:** PowerPoint 화면 녹화는 끊긴다. `render_frames.mjs`는 `?rec=step` 페이지를 1/60초씩 넘기며 찍는다.
  - 다른 런타임이면 `--step`/`--ready` 식을 넘긴다. 디버깅 포트는 빈 포트를 스스로 고른다(`--port`로 지정 가능).
  - `?rec=step`에서는 새로 생긴 CSS 애니메이션도 다음 스텝까지 멈춰 있어야 한다(템플릿의 `holdNew`).

## 하지 않을 것

- 유료 추가 기능 구독·결제를 권하거나 진행하지 않는다.
- 사용자 PC의 Office 보안 설정을 낮추지 않는다. 설치는 사용자 권한의 사이드로드만 쓴다.
- 받는 사람이 설치 파일을 실행하는지는 그 사람이 정한다. 대체 그림만으로도 파일이 온전하게 만든다.
