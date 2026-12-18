# 디자인 방향 정하기와 바꾸기

모든 슬라이드는 같은 **토큰 블록**(`:root { --bg … }`)과 **모션 프리셋**을 씁니다. 스타일을 바꾼다는 건 이 둘을 바꾸고, 그 스타일의 **시그니처 요소**를 바꿔 끼우는 일입니다.
내용과 구조는 그대로 둡니다.

- 템플릿(`../template/index.html`)의 `:root`에 토큰 16개가 있고, 기본값은 editorial-bold입니다. 다른 스타일 파일의 토큰 블록을 통째로 붙여 넣으면 색·글꼴·모서리·그림자·움직임이 함께 바뀝니다.
- 9가지 스타일을 한 화면에서 비교: [`gallery.html`](gallery.html) (사용자에게 고르게 할 때 보여 주기)

| 토큰 | 쓰는 곳 | 토큰 | 쓰는 곳 |
|---|---|---|---|
| `--bg` | 슬라이드 배경 | `--font-display` | 제목 글꼴 |
| `--bg2` | 보조 면, 형광펜 | `--display-weight` | 제목 굵기 |
| `--surface` | 카드·패널 | `--tracking` | 제목 자간 |
| `--ink` | 본문 글자 | `--font-body` | 본문 글꼴 |
| `--muted` | 보조 글자, 캡션 | `--radius` | 모서리 |
| `--line` | 선, 테두리 | `--shadow` | 그림자 |
| `--accent` | 강조 한 곳 (브랜드 색) | `--ease` | 기본 이징 |
| `--accent2` | 보조 강조 | `--dur` | 기본 등장 시간 |

새 요소를 만들 때도 색·글꼴·모서리·그림자·이징은 토큰으로만 씁니다. 값을 직접 쓰면 방향을 바꿀 때 그 장만 남습니다.

## 1. 요청에서 신호 읽기

요청 한 줄에서 아래 다섯 가지를 뽑습니다. 빠진 것은 기본값으로 채우고, 정한 내용은 브리프에 적습니다.

| 신호 | 예 | 기본값 |
|---|---|---|
| 청중 | 초등학생, 임원, 투자자, 동료 교사, 일반 대중 | 일반 성인 |
| 목적 | 수업, 보고, 제품 발표, 강연, 행사 오프닝 | 정보 전달 |
| 분위기 형용사 | 고급스럽게, 귀엽게, 미래적, 차분하게, 강렬하게 | 깔끔하고 현대적 |
| 고정 조건 | 브랜드 색, 로고, 학교 색, 지정 글꼴 | 없음 |
| 발표 환경 | 밝은 교실 + 프로젝터, 어두운 강당, 화면 공유 | 밝은 방 |

> 밝은 방에서 프로젝터로 보여 주면 어두운 배경의 섬세한 색은 거의 안 보입니다. 밝은 방이면 밝은 배경을 쓰거나, 다크 스타일이라도 대비를 한 단계 올리세요.

## 2. 스타일 고르기

| 신호 | 1순위 | 2순위 |
|---|---|---|
| 잡지 같은, 세련된, 브랜드 한 색 강조 | [editorial-bold](editorial-bold.md) | swiss-grid |
| 임팩트, 오프닝, 강렬, 시네마틱, 힙한 | [noir-kinetic](noir-kinetic.md) | glass-aurora |
| 정보 많음, 차트, 논리, 디자인 학교 느낌 | [swiss-grid](swiss-grid.md) | corporate-calm |
| 장난스러운, 대담한, 스타트업, 밈 | [neo-brutal](neo-brutal.md) | playful-class |
| 아이들, 수업, 귀여운, 친근한 | [playful-class](playful-class.md) | paper-craft |
| 레트로, 개발자, 해커, 게임, 아스키 | [retro-terminal](retro-terminal.md) | noir-kinetic |
| 미래적, 테크 제품, AI, 부드러운 고급 | [glass-aurora](glass-aurora.md) | noir-kinetic |
| 보고, 회의, 신뢰, 숫자, 공공기관 | [corporate-calm](corporate-calm.md) | swiss-grid |
| 따뜻한, 손맛, 에세이, 독서, 지역·공동체 | [paper-craft](paper-craft.md) | playful-class |

두 스타일을 섞을 때는 **토큰(색·글꼴)은 한 스타일에서, 모션은 다른 스타일에서** 가져옵니다. 예: corporate-calm 색 + editorial-bold 모션 = "단정하지만 힘 있는 보고".
세 개 이상 섞으면 흐려집니다.

## 3. 디자인 브리프 (작업 전에 사용자에게 보여 주기)

```
스타일   : editorial-bold (+ 모션은 noir-kinetic의 글자 등장)
팔레트   : --bg #FBF7F2  --ink #1A1416  --accent #BB2649 (브랜드)
글꼴     : 제목 Pretendard 900 / 본문 Pretendard 500
모션     : 등장 0.9s expo.out, 클릭 반응 0.12s 이내
시그니처 : 화면 밖으로 넘치는 큰 숫자 + 속이 빈 사각형
```

브리프를 정하면 **표지 1장을 먼저 만들어** 보여 주고(헤드리스 브라우저로 `?still` 스크린샷), 확인을 받은 뒤 나머지를 만듭니다.

## 4. 방향 바꾸기: 사용자 말 → 조정

| 사용자가 이렇게 말하면 | 이렇게 바꾼다 |
|---|---|
| 더 고급스럽게 | 색 수 줄이기(무채색 + 1색), 세리프 또는 얇은 제목, 여백 1.5배, 모션 느리게(1.2s, ease-in-out), 장식 제거 → editorial-bold / glass-aurora |
| 더 귀엽게, 아이들용 | 둥근 모서리(24px+), 밝은 원색 3~4개, 통통 튀는 모션(back.out, elastic), 큰 글자(본문 40px+) → playful-class |
| 더 강렬하게, 임팩트 | 대비 최대(검정 + 형광 1색), 글자 크기 두 배, 빠른 모션(0.4s, expo), 글리치·흔들림 → noir-kinetic / neo-brutal |
| 더 차분하게, 전문적으로 | 채도 낮추기, 직선·격자, 모션 거리 줄이기(이동 20px 이하, 페이드 위주) → corporate-calm / swiss-grid |
| 더 밝게, 산뜻하게 | 밝은 배경, 파스텔 보조색, 그림자 대신 면 → playful-class / paper-craft |
| 더 어둡게, 시네마틱 | 거의 검정 배경, 빛번짐(radial glow), 느린 줌·패럴랙스 → noir-kinetic / glass-aurora |
| 레트로하게 | 모노스페이스·픽셀 글꼴, 스캔라인, 계단식 모션(steps()) → retro-terminal |
| 미래적으로 | 그라디언트 오로라, 유리 패널(backdrop-filter), 부드러운 스프링 → glass-aurora |
| 따뜻하게, 손맛 | 종이 질감, 크림·흙색, 손글씨 강조, 살짝 기울기 → paper-craft |
| 브랜드 색으로 | 그 색을 `--accent`로 두고, `--accent`의 밝기·채도에 맞춰 `--bg`·`--ink`를 다시 고름(대비 4.5:1 확인) |
| 글자가 너무 많아요 | 장 나누기, 한 장 한 메시지, 핵심 숫자만 크게 |
| 움직임이 과해요 | 인트로 시간 절반, 무한 반복 모션 제거, 반응형 인터랙션만 남기기 |

방향을 바꿀 때 지킬 것:

- **모든 장을 한 번에** 바꿉니다. 일부 장만 바뀐 덱이 가장 어색합니다.
- 토큰 블록 → 모션 프리셋 → 시그니처 요소 순서로 바꿉니다.
- 바꾼 뒤 표지와 가장 복잡한 장 하나를 먼저 보여 주고 확인을 받습니다.
- 페이지를 다시 올리면(push) 라이브 화면은 주소가 같아서 저절로 바뀝니다. **대체 그림만 다시 찍으면** 됩니다: **원본 pptx**에 `embed.py --capture`를 다시 돌립니다. 이미 넣은 파일에 또 돌리면 프레임이 두 겹이 됩니다.

## 5. 모든 스타일 공통 규칙 (1920×1080 기준)

- **글자 크기:** 제목 96~180px, 본문 36px 이상, 캡션 24px 이상. 강당 뒤에서도 읽혀야 합니다.
- **대비:** 본문 4.5:1 이상. 색만으로 의미를 구분하지 않습니다.
- **한 장 한 메시지.** 글꼴은 두 가지까지만 씁니다.
- **모션:**
  - 등장은 1.2초 안에 끝냅니다.
  - 클릭·드래그 반응은 0.1초 안에 시작합니다.
  - 초당 3번 넘게 번쩍이지 않습니다(광과민성).
- **여백:** 화면 가장자리에서 96px 안쪽에 주요 내용을 둡니다. 프로젝터는 가장자리를 자르기도 합니다.
- **글꼴은 직접 올리기:** 아래 무료(OFL) 글꼴 파일을 슬라이드와 같은 사이트(예: `fonts/`)에 두고 `@font-face`로 씁니다. 외부 CDN은 발표장에서 막힐 수 있습니다.
  - 토큰의 글꼴 목록 끝에는 시스템 글꼴(맑은 고딕, Apple SD 산돌고딕 Neo 등)이 있어서, 파일이 없어도 깨지지 않습니다.
  - 한 굵기만 있는 글꼴(Black Han Sans, Do Hyeon, Jua)은 `--display-weight`가 커도 가짜 굵게가 생기지 않게 `.stage { font-synthesis: none }`을 둡니다(템플릿에 있음).
  - 한글 글꼴 파일은 큽니다. 쓰는 굵기만 `woff2`로 올립니다.

```css
@font-face { font-family: 'Pretendard'; src: url(../fonts/Pretendard-Black.woff2) format('woff2'); font-weight: 900; font-display: swap; }
```

| 용도 | 무료 글꼴 (한글 지원) | 받는 곳 (공식) |
|---|---|---|
| 기본 산세리프 | Pretendard, SUIT, Noto Sans KR, IBM Plex Sans KR | GitHub `orioncactus/pretendard`·`sun-typeface/SUIT` Releases, Google Fonts |
| 굵은 제목·디스플레이 | Black Han Sans, Do Hyeon, Pretendard 900 | Google Fonts |
| 귀여운·손글씨 | Jua, Gowun Dodum, Nanum Pen Script, Gaegu | Google Fonts |
| 세리프(명조) | Noto Serif KR, Gowun Batang, Nanum Myeongjo | Google Fonts |
| 모노·픽셀 | D2Coding, Galmuri, JetBrains Mono(영문), IBM Plex Mono(영문) | GitHub `naver/d2codingfont`·`quiple/galmuri`·`JetBrains/JetBrainsMono` Releases, Google Fonts |

## 6. 모션 프리셋

스타일 파일의 `--ease`, `--dur`가 이 중 하나를 가리킵니다. GSAP를 쓰면 괄호 안 이름을 씁니다.

| 이름 | CSS | GSAP | 느낌 |
|---|---|---|---|
| snappy | `cubic-bezier(.2,.8,.2,1)` 0.5s | `expo.out` | 빠르고 또렷 |
| smooth | `cubic-bezier(.45,0,.2,1)` 0.9s | `power3.inOut` | 매끄럽고 차분 |
| bouncy | `cubic-bezier(.34,1.56,.64,1)` 0.7s | `back.out(2)` / `elastic.out(1,.5)` | 통통 튐 |
| cinematic | `cubic-bezier(.7,0,.2,1)` 1.4s | `expo.inOut` | 느린 시작, 큰 한 방 |
| mechanical | `steps(6)` 0.4s | `steps(6)` | 끊기는 기계·레트로 |
