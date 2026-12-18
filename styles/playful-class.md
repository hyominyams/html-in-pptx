# playful-class: 놀이터 교실

**둥글고 통통하고 밝은** 수업용 스타일입니다. 아이들이 직접 눌러 보고 맞혀 보게 만듭니다.
- 어울림: 초등·중등 수업, 퀴즈, 학부모 설명회, 캠프
- 안 어울림: 임원 보고, 투자 발표

## 토큰
```css
:root {
  --bg: #FFF9EC; --bg2: #E8F6FF; --surface: #FFFFFF;
  --ink: #2B2A3A; --muted: #6A6880; --line: #EDE6D6;
  --accent: #FF7A59; --accent2: #4CC3FF;            /* 보조: #FFD23F 노랑, #7BD88F 초록, #B78CFF 보라 */
  --font-display: 'Jua', 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --display-weight: 700; --tracking: 0;
  --font-body: 'Gowun Dodum', 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 32px; --shadow: 0 10px 0 rgba(43,42,58,.12);
  --ease: cubic-bezier(.34,1.56,.64,1); --dur: .7s;  /* bouncy */
}
```

## 글꼴
- 제목: Jua, 110~170px.
- 본문: Gowun Dodum 또는 Pretendard 600, **40~52px**. 교실 뒤에서도 읽혀야 합니다.
- 한 장의 글은 세 줄 안쪽으로 씁니다.

## 레이아웃
- 큰 둥근 카드 2~4개를 둡니다. 카드마다 색이 다르고, 아이콘이나 이모지가 하나씩 들어갑니다.
- 캐릭터나 마스코트(간단한 SVG 얼굴)를 화면 모서리에 두고, 장마다 표정을 바꿉니다.

## 모션
- **팡!:** 0에서 1.15를 거쳐 1로 커지며 등장합니다(back.out). 카드마다 0.1초씩 늦춥니다.
- **흔들흔들:** 정답은 위아래로 콩콩, 오답은 좌우로 도리도리(0.4초).
- 축하할 때는 색종이(confetti) 파티클을 1.5초 동안만 뿌립니다.

## 인터랙션 아이디어
- 퀴즈 카드: 누르면 뒤집혀(rotateY 180°) 답이 보입니다. 맞으면 색종이가 터집니다.
- 끌어서 짝 맞추기: 그림을 알맞은 칸에 놓으면 "딱" 붙습니다(스냅).
- 숫자 세기: 누를 때마다 사과가 하나씩 떨어집니다(물리 효과는 Matter.js).
- 비밀 상자: 여러 번 누르면 점점 흔들리다가 열립니다.

## 시그니처 요소
```css
.card { background:var(--surface); border-radius:var(--radius); box-shadow:var(--shadow); padding:48px; }
.card:nth-child(4n+1){background:#FFE3DA} .card:nth-child(4n+2){background:#DDF3FF}
.card:nth-child(4n+3){background:#FFF2C4} .card:nth-child(4n){background:#DDF6E2}
```

## 피할 것
- 작은 글씨, 얇은 선, 어두운 배경은 쓰지 않습니다.
- 정답·오답을 색만으로 알리지 않습니다(✓/✗ 모양도 함께).
- 소리 효과는 선생님이 켤 수 있게 기본은 꺼 둡니다.
