# glass-aurora: 글래스 오로라

**천천히 흐르는 오로라 그라디언트 위에 반투명 유리 패널.** 부드럽고 미래적인 제품 발표 느낌입니다.
- 어울림: AI·테크 소개, 제품·서비스 공개, 비전 발표
- 안 어울림: 표가 많은 장, 아주 밝은 방

## 토큰
```css
:root {
  --bg: #070B1A; --bg2: #121A3A; --surface: rgba(255,255,255,.08);
  --ink: #F2F5FF; --muted: #A9B3D6; --line: rgba(255,255,255,.16);
  --accent: #7C5CFF; --accent2: #22D3EE;            /* 보라 + 시안, 보조 #FF6FD8 */
  --font-display: 'Pretendard', 'SUIT', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --display-weight: 700; --tracking: -0.035em;
  --font-body: 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 28px; --shadow: 0 30px 80px rgba(0,0,0,.45);
  --ease: cubic-bezier(.45,0,.2,1); --dur: 1s;       /* smooth */
}
```

## 글꼴
- 제목: Pretendard 700, 120~170px. 그라디언트 글자는 핵심 단어 하나에만 씁니다.
- 본문: Pretendard 400, 36px, `--muted`.

## 레이아웃
- 배경: 큰 원형 그라디언트 3개가 천천히 떠다닙니다(blur 120px).
- 앞: `backdrop-filter: blur(24px)` 유리 카드 1~3개, 1px 밝은 테두리.

## 모션
- **떠오름:** 투명도 0→1, `translateY(40px)`→0, blur 12px→0.
- **오로라:** 원들이 20~40초 주기로 아주 천천히 움직입니다(`Live.loop` 안에서 sin/cos 사용).
- 마우스를 따라 카드가 살짝 기웁니다(`rotateX/Y` 최대 6°, 부드럽게 따라가기).

## 인터랙션 아이디어
- 마우스 위치에 빛(radial highlight)이 유리 위를 따라다닙니다.
- 클릭하면 카드가 앞으로 나오며 펼쳐집니다(FLIP 애니메이션).
- 슬라이더를 끌면 "지금 vs 미래" 화면이 바뀝니다.

## 시그니처 요소
```css
.glass { background:var(--surface); border:1px solid var(--line); border-radius:var(--radius);
  backdrop-filter:blur(24px) saturate(140%); box-shadow:var(--shadow); }
.blob { position:absolute; width:900px; height:900px; border-radius:50%; filter:blur(120px); opacity:.55; }
```

## 피할 것
- 유리 위에 작은 회색 글자를 두지 않습니다(대비 부족).
- `backdrop-filter`를 화면 전체 크기로 여러 겹 쓰지 않습니다. 느려집니다. 카드에만 씁니다.
- 대체 그림 캡처(`?still`)에서 블롭 위치가 예쁘게 나오는지 확인합니다.
