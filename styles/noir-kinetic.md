# noir-kinetic: 누아르 키네틱

**거의 검은 배경 + 형광 한 색 + 움직이는 타이포.** 흐르는 글자 벽(marquee), 글리치, 스크램블로 "와" 하는 순간을 만듭니다.
- 어울림: 오프닝, 임팩트 장, 행사, 제품 공개
- 안 어울림: 긴 설명, 밝은 교실의 약한 프로젝터

## 토큰
```css
:root {
  --bg: #0C0708; --bg2: #1B1013; --surface: #160D10;
  --ink: #F7F2EE; --muted: #9C8F94; --line: #2A1E22;
  --accent: #FF1F5A; --accent2: #D4FF3A;           /* 형광 핑크 + 라임 */
  --font-display: 'Black Han Sans', 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --display-weight: 900; --tracking: -0.02em;
  --font-body: 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 0px; --shadow: 0 0 40px rgba(255,31,90,.35);
  --ease: cubic-bezier(.7,0,.2,1); --dur: 1.1s;      /* cinematic */
}
```

## 글꼴
- 제목: Black Han Sans 또는 Pretendard 900, 160~260px. 영문 보조 글꼴은 Space Grotesk, JetBrains Mono를 씁니다.
- 라벨: 모노스페이스 22~26px, 대문자, 자간 +12%. 예: `CASE 01 — LIVE`.

## 레이아웃
- 가운데 큰 한 문장, 그 뒤에 흐릿한 글자 벽(투명도 8~14%)을 둡니다.
- 네 모서리에 작은 모노 라벨(장 번호, 제목, 시간)을 둡니다.

## 모션
- **스크램블:** 글자가 무작위 기호(`@#%&*+=`)로 돌다가 제자리를 찾습니다. 0.9초, 글자마다 시작을 늦춥니다.
- **글리치:** `clip-path: inset()` 띠 2~3개를 좌우로 흔듭니다. 0.04초 간격으로 8번, 3~5초마다 한 번씩만 씁니다.
- **글자 벽:** 줄마다 반대 방향으로 흐릅니다. 마우스 속도만큼 빨라지고 기울어집니다(skewX).
- 장 전환 느낌을 낼 때는 흰 플래시(0.85→0, 0.5초)를 씁니다.

## 인터랙션 아이디어
- 클릭하면 플래시가 터지고, 사각 충격파 3겹이 퍼지며 다음 문장이 스크램블로 나옵니다.
- 마우스와 가까운 글자일수록 굵어집니다(가변 굵기).
- 드래그 속도만큼 글자 벽이 빨라집니다.

## 시그니처 요소
```css
.headline.is-glitch { text-shadow: 3px 0 var(--accent), -3px 0 var(--accent2); }
.grain::after { content:''; position:absolute; inset:0; opacity:.06; background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); mix-blend-mode:overlay; }
```

## 피할 것
- 초당 3번 넘게 번쩍이는 효과는 쓰지 않습니다(광과민성).
- 글리치를 쉬지 않고 계속 돌리지 않습니다.
- 회색 글자를 어두운 배경에 작게 쓰지 않습니다. 프로젝터에서는 안 보입니다.
