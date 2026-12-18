# paper-craft: 페이퍼 크래프트

**종이 질감, 크림·흙색, 손글씨 강조, 살짝 기운 사진.** 따뜻하고 사람 냄새 나는 발표입니다.
- 어울림: 독서·인문 수업, 지역·공동체 이야기, 에세이형 강연, 회고
- 안 어울림: 테크 제품, 숫자 중심 보고

## 토큰
```css
:root {
  --bg: #F5EEDC; --bg2: #EADFC6; --surface: #FFFBF2;
  --ink: #3B2F25; --muted: #7A6A58; --line: #D8C9AB;
  --accent: #C8553D; --accent2: #588B8B;            /* 테라코타 + 청록, 보조 #F2C14E */
  --font-display: 'Gowun Batang', 'Noto Serif KR', 'Batang', 'AppleMyungjo', serif;
  --display-weight: 700; --tracking: -0.02em;
  --font-body: 'Gowun Dodum', 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 4px; --shadow: 0 6px 18px rgba(59,47,37,.18);
  --ease: cubic-bezier(.45,0,.2,1); --dur: .9s;      /* smooth */
}
```

## 글꼴
- 제목: Gowun Batang 또는 Noto Serif KR 700, 100~150px.
- 손글씨 강조: Nanum Pen Script 또는 Gaegu, `--accent`, 살짝 기울입니다(-3°).
- 본문: Gowun Dodum, 36~42px.

## 레이아웃
- 배경에 종이 결(노이즈 PNG 또는 SVG `feTurbulence`)을 깝니다.
- 사진은 폴라로이드 프레임에 넣어 -4°~4° 기울이고, 마스킹 테이프를 붙입니다.
- 손으로 그린 듯한 밑줄·동그라미(SVG path)로 강조합니다.

## 모션
- **손으로 그리기:** SVG 밑줄이 `stroke-dashoffset`으로 그려집니다(0.8초).
- **종이 내려놓기:** 사진이 살짝 회전하며 위에서 내려와 놓입니다(그림자가 짙어졌다 옅어짐).
- **넘기기:** 장 안 전환은 종이를 넘기는 `rotateY`로 합니다.

## 인터랙션 아이디어
- 사진을 끌어 옮기면 테이프가 붙은 채 흔들립니다(스프링).
- 클릭하면 접힌 쪽지가 펼쳐지며 인용문이 나옵니다.
- 지도 위 핀을 누르면 그곳 이야기 카드가 나옵니다.

## 시그니처 요소
```html
<svg class="scribble" viewBox="0 0 600 40"><path d="M5 30 C 150 5, 300 40, 595 12" fill="none" stroke="var(--accent)" stroke-width="8" stroke-linecap="round" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:1;animation:draw .8s var(--ease) .4s forwards"/></svg>
<style>@keyframes draw { to { stroke-dashoffset: 0; } }</style>
```

## 피할 것
- 손글씨 글꼴로 본문을 쓰지 않습니다. 강조 몇 단어에만 씁니다.
- 질감을 너무 진하게 깔지 않습니다(투명도 10% 이하).
- 기울기는 4°까지만 줍니다.
