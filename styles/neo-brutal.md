# neo-brutal: 네오 브루탈

**두꺼운 검은 테두리, 원색 면, 딱딱한 그림자.** 일부러 투박하고 장난스럽습니다. 버튼이 "눌리는" 맛이 있습니다.
- 어울림: 스타트업 피치, 아이디어 발표, 동아리, 해커톤, 밈이 섞인 발표
- 안 어울림: 격식 있는 보고, 추모·공식 행사

## 토큰
```css
:root {
  --bg: #FFF4E0; --bg2: #FFE08A; --surface: #FFFFFF;
  --ink: #000000; --muted: #333333; --line: #000000;
  --accent: #FF5C35; --accent2: #3D7BFF;            /* 보조: #22C55E, #FFD400 */
  --font-display: 'Do Hyeon', 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --display-weight: 900; --tracking: -0.01em;
  --font-body: 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 14px; --shadow: 10px 10px 0 #000;
  --ease: cubic-bezier(.34,1.56,.64,1); --dur: .5s;  /* bouncy */
}
```

## 글꼴
- 제목: Do Hyeon 또는 Pretendard 900, 130~200px.
- 본문: Pretendard 600, 36~44px. 강조는 형광펜 배경(`background: var(--bg2)`)으로 합니다.

## 레이아웃
- 카드마다 `border: 6px solid #000` + 딱딱한 그림자(`--shadow`)를 줍니다. 카드끼리 살짝 겹치게 둡니다.
- 1~3도 기울인 스티커(라벨, 별, 화살표)를 한 장에 1~2개 붙입니다.

## 모션
- **도장 찍기:** `scale(1.4)` → 1로 bouncy하게 떨어지고, 그림자가 0에서 10px로 생깁니다.
- **눌림:** 클릭하면 `translate(10px,10px)` + 그림자 0으로 바뀝니다(실제 버튼 느낌).
- 계단식 등장: 카드가 0.06초 간격으로 툭툭 나타납니다.

## 인터랙션 아이디어
- 카드를 드래그해 순서를 바꾸면 빈자리가 bouncy하게 메워집니다.
- 투표 버튼을 누를 때마다 막대가 튀어 오릅니다(청중 참여).
- 스티커를 클릭하면 뒤집히며 정답이나 숨은 메시지가 나옵니다.

## 시그니처 요소
```css
.card { background:var(--surface); border:6px solid var(--ink); border-radius:var(--radius); box-shadow:var(--shadow); transition:transform .12s, box-shadow .12s; }
.card:active { transform:translate(10px,10px); box-shadow:0 0 0 #000; }
```

## 피할 것
- 부드러운 그림자, 그라디언트, 얇은 선은 쓰지 않습니다(스타일이 섞여 보임).
- 원색은 한 장에 세 가지까지만 씁니다.
