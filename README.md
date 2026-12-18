# html-in-pptx: PPTX 안에 살아 있는 HTML 슬라이드 넣기

PowerPoint 슬라이드 안에 **움직이고 클릭되는 웹 페이지**를 그대로 띄워 발표하는 Claude 스킬입니다.
모든 과정은 **무료 도구**만 쓰고, Windows·Mac·PowerPoint 웹 어디서나 됩니다.

- 스타일 갤러리: https://hyominyams.github.io/html-in-pptx/styles/gallery.html
- 시작 템플릿: https://hyominyams.github.io/html-in-pptx/template/
- 무료 추가 기능 Live Slide: [`addin/`](addin/) 폴더(`manifest.xml`, 설치 파일). 추가 기능 페이지 주소는 `https://hyominyams.github.io/html-in-pptx/addin/`

```
html-in-pptx/
├─ SKILL.md      Claude용 작업 지침
├─ README.md     (이 문서)
├─ index.html    GitHub Pages 첫 화면 (링크 모음)
├─ addin/        무료 콘텐츠 추가 기능 "Live Slide" (페이지·매니페스트·설치 파일)
├─ template/     슬라이드 한 장짜리 시작 템플릿 (디자인 토큰 16개 + PowerPoint 대응 런타임)
├─ styles/       디자인 가이드: DESIGN.md, 스타일 9개, gallery.html
└─ tools/
   ├─ make_manifest.py   나만의 추가 기능 매니페스트 + 설치 파일 만들기
   ├─ embed.py           아무 .pptx의 원하는 장에 라이브 웹 화면 넣기
   ├─ share_zip.py       받는 사람용 zip 만들기 (pptx + 설치 파일 + 안내문)
   └─ render_frames.mjs  끊김 없는 60fps 홍보 영상 렌더링
```

## Claude 스킬로 설치하기

### Claude Code

```
git clone https://github.com/hyominyams/html-in-pptx ~/.claude/skills/html-in-pptx
```

Windows PowerShell에서는 이렇게 합니다. 폴더는 `%USERPROFILE%\.claude\skills\html-in-pptx`입니다.

```
git clone https://github.com/hyominyams/html-in-pptx "$env:USERPROFILE\.claude\skills\html-in-pptx"
```

- 새 세션을 열고 "이 발표 내용을 움직이는 HTML 슬라이드로 만들어서 PPTX에 넣어줘"처럼 말하면 스킬이 쓰입니다.
- 업데이트: `git -C ~/.claude/skills/html-in-pptx pull`

### Claude 앱 (웹·데스크톱): zip 올리기

1. zip을 준비합니다. **zip을 열면 `html-in-pptx/` 폴더 하나가 있고, 그 안에 `SKILL.md`가 있어야 합니다.** 폴더 이름은 스킬 이름과 같아야 합니다.
   - 가장 쉬운 길: [Releases](https://github.com/hyominyams/html-in-pptx/releases)에서 `html-in-pptx.zip`을 받습니다.
   - 최신 내용으로 직접 만들기: 저장소를 받은 뒤 `git archive --format=zip --prefix=html-in-pptx/ -o html-in-pptx.zip HEAD`
   - GitHub의 Code → Download ZIP으로 받았다면, 압축을 풀고 폴더 이름 `html-in-pptx-main`을 `html-in-pptx`로 바꿔 다시 압축합니다.
2. 설정 → Capabilities에서 **코드 실행과 파일 만들기**(Code execution and file creation)를 켭니다.
3. 사이드바 **Customize → Skills → + → Upload a skill**(새 화면에서는 **Plugins → Add → Upload plugin**)에서 zip을 올립니다. 메뉴 이름은 앱 업데이트에 따라 조금 다를 수 있습니다.

> Claude 앱의 실행 환경에는 Chrome·PowerPoint가 없을 수 있습니다. 슬라이드 페이지와 pptx는 만들 수 있지만, 대체 그림 자동 캡처(`--capture`)와 영상 렌더링은 내 PC에서 돌리세요.

## 디자인 스타일 9가지

[갤러리](https://hyominyams.github.io/html-in-pptx/styles/gallery.html)에서 한눈에 비교하고, 카드를 눌러 움직임을 볼 수 있습니다.

| 스타일 | 느낌 | 어울리는 곳 |
|---|---|---|
| [editorial-bold](styles/editorial-bold.md) | 잡지 표지, 아주 큰 글자 + 한 색 | 브랜드 소개, 강연, 포트폴리오 |
| [noir-kinetic](styles/noir-kinetic.md) | 검은 배경, 형광 한 색, 움직이는 글자 | 오프닝, 임팩트 장, 제품 공개 |
| [swiss-grid](styles/swiss-grid.md) | 격자, 굵은 산세리프, 빨강 한 점 | 데이터, 비교, 설명형 강의 |
| [neo-brutal](styles/neo-brutal.md) | 두꺼운 테두리, 원색, 딱딱한 그림자 | 스타트업 피치, 동아리, 해커톤 |
| [playful-class](styles/playful-class.md) | 둥글고 통통하고 밝게 | 초·중등 수업, 퀴즈, 캠프 |
| [retro-terminal](styles/retro-terminal.md) | CRT, 초록 인광, 타이핑 | 코딩·AI 수업, 개발자 발표 |
| [glass-aurora](styles/glass-aurora.md) | 오로라 그라디언트 + 유리 패널 | AI·테크 소개, 비전 발표 |
| [corporate-calm](styles/corporate-calm.md) | 흰 배경, 남색, 숫자가 주인공 | 업무 보고, 성과 발표, 공공기관 |
| [paper-craft](styles/paper-craft.md) | 종이 질감, 손글씨 강조, 기운 사진 | 독서·인문 수업, 지역 이야기, 회고 |

- 모든 스타일은 같은 **토큰 16개**(`--bg`, `--ink`, `--accent`, `--font-display`, `--ease` …)로 되어 있습니다. 토큰 블록만 바꿔 붙여도 색·글꼴·모서리·그림자·움직임이 함께 바뀝니다.
- Claude에게 "더 고급스럽게", "아이들용으로 귀엽게", "더 강렬하게"처럼 말하면, [styles/DESIGN.md](styles/DESIGN.md)의 표대로 **모든 장**의 토큰 → 모션 → 시그니처 요소를 바꿉니다.
- 새 덱을 만들 때 Claude는 먼저 짧은 **디자인 브리프**(스타일, 팔레트, 글꼴, 모션, 시그니처)를 보여 주고, 표지 1장을 만들어 확인을 받은 뒤 나머지를 만듭니다.

## 무료 글꼴

글꼴 파일은 이 저장소에 들어 있지 않습니다. 템플릿과 갤러리는 시스템 글꼴(맑은 고딕, Apple SD 산돌고딕 Neo 등)로도 보기 좋게 나옵니다.
원래 글꼴을 쓰려면 공식 배포처에서 받아 **슬라이드와 같은 사이트에 올리고** `@font-face`로 불러옵니다. 외부 CDN은 발표장 네트워크에서 막힐 수 있습니다.

| 글꼴 | 받는 곳 |
|---|---|
| Pretendard | GitHub [orioncactus/pretendard](https://github.com/orioncactus/pretendard/releases) Releases |
| SUIT | GitHub [sun-typeface/SUIT](https://github.com/sun-typeface/SUIT/releases) Releases |
| D2Coding | GitHub [naver/d2codingfont](https://github.com/naver/d2codingfont/releases) Releases |
| Galmuri | GitHub [quiple/galmuri](https://github.com/quiple/galmuri/releases) Releases |
| JetBrains Mono | GitHub [JetBrains/JetBrainsMono](https://github.com/JetBrains/JetBrainsMono/releases) Releases |
| Noto Sans KR, Noto Serif KR, IBM Plex Sans KR, Black Han Sans, Do Hyeon, Jua, Gowun Dodum, Gowun Batang, Nanum Pen Script, Gaegu, Nanum Myeongjo, IBM Plex Mono, Space Grotesk | [Google Fonts](https://fonts.google.com/) (글꼴 페이지의 다운로드) |

```css
/* slides/fonts/Pretendard-Black.woff2 를 같이 올렸을 때 */
@font-face { font-family: 'Pretendard'; src: url(../fonts/Pretendard-Black.woff2) format('woff2'); font-weight: 900; font-display: swap; }
```

한글 글꼴 파일은 큽니다. 실제로 쓰는 굵기만 `woff2`로 올리세요. 모두 무료(SIL Open Font License) 글꼴입니다.

---

# 사람을 위한 안내

## 원리

PowerPoint에는 **콘텐츠 추가 기능(Office Add-in)**이라는 공식 기능이 있습니다. 슬라이드 위에 작은 웹 브라우저 창을 놓는 것입니다.
Windows는 WebView2(Edge), Mac은 WebKit, PowerPoint 웹은 브라우저 자체로 그립니다.
"Web Viewer" 같은 유료 추가 기능도 결국 이 창에 주소를 띄우는 것이라서, 이 스킬은 그 역할을 하는 **Live Slide**라는 무료 추가 기능을 직접 둡니다.

```
[ .pptx ] ─ 슬라이드마다 "Live Slide" 개체 (주소는 파일 안에 저장)
     │
     ▼  PowerPoint가 추가 기능 페이지를 엶 (https)
[ addin/index.html ] ─ iframe ─▶ [ 내 슬라이드 페이지 https://… ]
```

추가 기능이 없는 PC에서는 같은 자리에 **대체 그림**(페이지 스크린샷)이 보입니다. 그래서 파일이 깨지지 않습니다.

## 필요한 것 (모두 무료)

| 무엇 | 왜 | 비고 |
|---|---|---|
| PowerPoint | 발표 | Windows는 Office 2021 또는 Microsoft 365 권장(WebView2), Mac 2016 이후, PowerPoint 웹 |
| https 호스팅 | 페이지를 올릴 곳 | GitHub Pages(무료). Netlify·Cloudflare Pages 무료 요금제도 가능 |
| Python 3.8+ | `make_manifest.py`, `embed.py`, `share_zip.py` | 표준 라이브러리만 사용, `pip install` 필요 없음 |
| Chrome 또는 Edge | 대체 그림 자동 캡처 (선택) | 이미 깔린 것 사용 |
| Node.js 22+, ffmpeg | 홍보 영상 렌더링 (선택) | |

## 빠른 길: 5단계

### 1. 슬라이드 페이지 만들기

[`template/index.html`](template/index.html)을 장마다 복사해서 `content` 부분만 바꿉니다.
맨 위 `:root`의 토큰 블록을 [스타일 파일](styles/)의 블록으로 바꾸면 디자인이 통째로 바뀝니다(기본값은 editorial-bold).
템플릿의 런타임이 **PowerPoint에서만 생기는 문제**를 이미 처리합니다.

- **1920×1080 고정 캔버스**를 상자 크기에 맞춰 줄이고 늘립니다(레터박스).
- PowerPoint는 페이지를 **숨긴 채로, 0×0 크기로 먼저 불러오기도 합니다.** 이때 캔버스 크기를 재면 0이 되어 그림이 사라집니다. 템플릿은 보일 때까지 기다립니다.
- **애니메이션 루프는 하나**만 돌고, 한 프레임에서 오류가 나도 멈추지 않습니다.
- 슬라이드를 넘겼다 돌아오면 페이지가 살아 있는 채로 다시 보일 수 있습니다. 이때 `Live.onEnter`로 **등장 효과를 다시 재생**합니다.
- 페이지를 클릭하면 키 입력이 페이지로 갑니다. 템플릿은 **클리커·방향키를 PowerPoint로 넘깁니다**(`postMessage`).
- `?still`을 붙이면 등장 효과 없이 완성 화면이 나옵니다(대체 그림 캡처용).
- `?rec=step`을 붙이면 프레임 단위 녹화 모드가 됩니다(영상 렌더링용).

직접 만들 때 지킬 것:

- 움직임은 `Live.loop`, CSS 애니메이션, GSAP로 만듭니다. `setTimeout`, `setInterval`, `Date.now`로 움직이면 녹화 시계를 따르지 않습니다.
- 글꼴·이미지·라이브러리는 **같은 사이트에 함께 올립니다.** 외부 CDN은 발표장 네트워크에서 막힐 수 있습니다.
- 다른 사이트를 iframe으로 띄우려면 그 사이트가 프레임을 허용해야 합니다(`X-Frame-Options` 없음).

### 2. 무료로 올리기 (GitHub Pages)

1. GitHub에서 새 저장소를 만들고 슬라이드 폴더를 올립니다. 예: `slides/01/index.html`.
2. **Settings → Pages → Branch: `main`, 폴더 `/ (root)` 또는 `/docs`** 를 고르고 저장합니다.
3. 1~2분 뒤 `https://아이디.github.io/저장소/slides/01/` 주소로 열리면 끝입니다.

PowerPoint 추가 기능은 **https 주소만** 엽니다.

### 3. 추가 기능 설치

**가장 쉬운 길: 공용 Live Slide.** 이 저장소의 GitHub Pages가 무료로 서비스하는 추가 기능입니다.
[`addin/`](addin/) 폴더에서 운영체제에 맞는 설치 파일을 받아 실행하고, PowerPoint를 다시 엽니다.

| 환경 | 방법 |
|---|---|
| Windows | `install-windows.cmd` 실행 → PowerPoint 다시 열기. 관리자 권한 필요 없음(현재 사용자 레지스트리). 지우기: `uninstall-windows.cmd` |
| Mac | `install-mac.command` 더블클릭(또는 터미널에서 `sh install-mac.command`) → PowerPoint 다시 열기. 지우기: `uninstall-mac.command` |
| PowerPoint 웹 | **삽입 → 추가 기능 → 내 추가 기능 → 내 추가 기능 업로드** → `manifest.xml` 선택 |

설치 파일은 `manifest.xml`과 같은 폴더에 있어야 합니다. zip 안에서 바로 실행하면 "압축을 먼저 푸세요"라고 알려 줍니다.

**나만의 추가 기능**(권장: 공용 주소가 사라져도 내 발표는 그대로)은 이렇게 만듭니다.

```
# 1) addin/ 폴더를 내 GitHub Pages에 그대로 올린다 → https://아이디.github.io/저장소/addin/
# 2) 그 주소로 매니페스트와 설치 파일을 만든다 (새 id가 생김)
python tools/make_manifest.py --host https://아이디.github.io/저장소/addin/ --name "우리 반 라이브 슬라이드" --out my-addin
```

`my-addin/`에 `manifest.xml`과 Windows·Mac 설치·삭제 파일이 생깁니다. 한 번 나눠 준 id는 바꾸지 마세요(`--id`로 유지).

> 회사·학교 PC에서 관리자가 추가 기능을 막아 두었으면 설치가 안 될 수 있습니다. 그래도 대체 그림으로 발표는 됩니다.

### 4. PPTX에 넣기

**자동(권장):** 이미 만든 아무 `.pptx`(PowerPoint, Keynote·Google Slides에서 내보낸 것 포함)의 원하는 장에 라이브 화면을 얹습니다. 원래 내용은 그 아래 그대로 남습니다.

```
# urls.txt: N번째 줄 = N번 슬라이드 주소, 비우거나 '-' 이면 보통 슬라이드
python tools/embed.py 발표.pptx 발표-live.pptx --manifest addin/manifest.xml --urls urls.txt --capture
```

- `--capture`: 이미 깔린 Chrome/Edge로 각 페이지를 찍어 **대체 그림**으로 넣습니다. 주소에 `?still`을 붙여 두면 완성 화면이 찍힙니다.
- `--url 3=https://…`: 한 장씩 지정합니다(여러 번 사용 가능).
- `--image 3=그림.png`: 대체 그림을 직접 지정합니다.
- `--box 50,0,50,100`: 슬라이드 일부에만 둡니다(왼쪽, 위, 너비, 높이를 %로). 기본값은 전체입니다.
- `--manifest`에는 실제로 설치한 추가 기능의 매니페스트를 줍니다. 그 안의 id로 연결됩니다.
- 디자인을 바꾼 뒤 대체 그림을 새로 찍을 때는 **원본** `발표.pptx`에 다시 돌립니다. `발표-live.pptx`에 또 돌리면 프레임이 두 겹이 됩니다.

**수동:** PowerPoint에서 **삽입 → 추가 기능 → 내 추가 기능**(Windows는 "개발자 추가 기능" 탭)에서 Live Slide를 고르고, 주소를 넣은 뒤 크기를 맞춥니다.
주소는 파일에 저장되고, 편집 화면에서 왼쪽 위 **주소 바꾸기**로 고칩니다.

### 5. 발표

- **인터넷이 필요합니다.** 오프라인이면 대체 그림이 보입니다.
- 처음 열 때 몇 초 걸릴 수 있습니다. 시작 전에 슬라이드쇼를 한 바퀴 돌려 두면 빠릅니다.
- 웹 화면을 클릭한 뒤에도 클리커·방향키·스페이스는 다음/이전 장으로 넘어갑니다(템플릿 기준). Esc는 웹 화면 밖을 한 번 클릭한 뒤 누르세요.
- 페이지에서 직접 다음 장으로 넘기기: `parent.postMessage({ type: 'live-slide', action: 'next' }, '*')` (`'prev'`도 가능).

## 다른 사람에게 보내기

- **PPTX만 보내면** 받는 사람 PowerPoint에는 **대체 그림**이 보입니다(파일은 정상).
- **살아 움직이게 하려면** 설치 파일을 같이 보내서 한 번 실행하게 합니다. 한 번에 묶으려면:

```
python tools/share_zip.py 발표-live.pptx --manifest addin/manifest.xml --site https://아이디.github.io/저장소/
```

  `발표-live-share.zip` 하나에 pptx, `manifest.xml`, Windows·Mac 설치·삭제 파일, 한국어 `README.txt`가 들어갑니다. pptx가 쓰는 추가 기능 id가 manifest와 다르면 알려 줍니다.
- 받는 사람이 처음 실행할 때 확인 창이 한 번 뜹니다. 인터넷에서 받은 서명 없는 파일이라 그렇습니다. `README.txt`에 방법이 적혀 있습니다.
  - Windows SmartScreen: "Windows의 PC 보호" → **추가 정보** → **실행**
  - Mac Gatekeeper: 시스템 설정 → 개인정보 보호 및 보안 → **그래도 열기**, 또는 터미널에서 `sh install-mac.command`
- zip을 직접 만든다면: Windows 탐색기로 압축하면 `.command`의 실행 권한이 사라집니다. Python으로 만들 때 항목마다 `ZipInfo.create_system = 3`, `external_attr = 0o100755 << 16`을 주세요(`share_zip.py`가 이렇게 합니다). `.cmd` 파일은 줄바꿈이 CRLF여야 한글 안내가 깨지지 않습니다.
- 가장 확실한 공유는 **슬라이드 주소(https 링크)를 같이 주는 것**입니다. 브라우저에서 바로 열립니다.

## 끊김 없는 홍보 영상 만들기

PowerPoint 슬라이드쇼를 화면 녹화하면 끊깁니다. **PowerPoint가 추가 기능 화면을 초당 15장 정도만** 내보내기 때문이라, 어떤 녹화 프로그램을 써도 마찬가지입니다.
대신 페이지를 **화면 없는 브라우저에서 1/60초씩 한 장씩 그려 찍습니다.** 컴퓨터 속도와 상관없이 매끄러운 60fps가 나옵니다.

```
node tools/render_frames.mjs https://아이디.github.io/저장소/slides/01/ 6 slide01.mp4
```

- 템플릿 페이지는 그대로 됩니다(`?rec=step`과 `window.__liveStep()`을 템플릿이 제공).
- 직접 만든 런타임이면 `--step "내함수()"`와 `--ready "준비됐는지()"`로 알려 줍니다.
- 브라우저는 임시 프로필과 빈 포트를 씁니다. 이미 켜 둔 브라우저와 부딪히지 않습니다.
- 장면 영상들을 ffmpeg로 이어 붙이고(`concat`), 배속(`setpts`)과 음악을 입히면 됩니다.

## 문제 해결

| 증상 | 원인과 해결 |
|---|---|
| 슬라이드 자리에 그림만 보이고 안 움직임 | 추가 기능 미설치, 또는 매니페스트 id가 PPTX에 넣은 id와 다름 → 같은 매니페스트로 설치·삽입 |
| 하얗거나 까만 빈 화면 | 주소가 https가 아님 / 사이트가 프레임을 막음(`X-Frame-Options`) / 페이지가 0×0에서 크기를 재다 오류 → 템플릿 런타임 사용 |
| 일부 장만 비어 있음 | 캔버스를 0 크기로 그리다 예외가 나서 루프가 멈춤 → 루프 안 오류 처리(템플릿 방식) |
| 돌아왔더니 애니메이션이 이상한 중간 상태 | 숨겨진 채 등장 효과가 끊김 → `onEnter`에서 처음부터 다시 재생 |
| 클리커가 안 먹음 | 웹 화면이 키를 가져감 → 템플릿처럼 키를 `postMessage`로 넘기기 |
| 글자가 다른 글꼴로 보임 | 글꼴을 같은 사이트에 올리고 `@font-face`로 불러오기 |
| 설치 파일을 눌러도 아무 일이 없음 | zip 안에서 실행함 → 압축을 풀고 다시 실행 / Mac은 `sh install-mac.command` |
| 회사 PC에서만 안 됨 | 추가 기능·외부 사이트 차단 정책 → 대체 그림으로 발표하거나 관리자에게 문의 |

## 시험한 범위

- **Windows PowerPoint 2021(데스크톱)**: 같은 추가 기능 코드로 레지스트리 설치, `embed.py` 자동 삽입, 슬라이드쇼 재생, 클리커 전달, 페이지에서 다음 장 넘기기를 `Viva Magenta Live` 덱으로 확인했습니다.
- `embed.py`로 만든 파일은 Office 스키마 검사를 통과했고, PowerPoint가 라이브 개체로 인식하는 것을 확인했습니다.
- 이 저장소 주소(`hyominyams.github.io/html-in-pptx`)의 공용 추가 기능은 서비스 응답, `embed.py`, 스키마 검사, 헤드리스 브라우저까지 확인했습니다.
- **Mac·PowerPoint 웹** 설치는 Microsoft 공식 사이드로드 방식을 따랐지만, 직접 시험하지는 않았습니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 보세요. 글꼴은 이 저장소에 들어 있지 않으며, 각 글꼴의 라이선스를 따릅니다.
