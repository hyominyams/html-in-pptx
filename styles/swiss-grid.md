# swiss-grid: 스위스 그리드

**격자, 굵은 산세리프, 빨강 한 점.** 정보가 많아도 질서 있게 보입니다. 장식 대신 정렬이 디자인입니다.
- 어울림: 데이터, 비교, 프로세스, 설명형 강의
- 안 어울림: 감성 스토리, 아이들 수업

## 토큰
```css
:root {
  --bg: #F2F0EB; --bg2: #E6E3DC; --surface: #FFFFFF;
  --ink: #111111; --muted: #5C5C5C; --line: #111111;
  --accent: #E3001B; --accent2: #111111;
  --font-display: 'Pretendard', 'IBM Plex Sans KR', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --display-weight: 800; --tracking: -0.03em;
  --font-body: 'IBM Plex Sans KR', 'Pretendard', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 0px; --shadow: none;
  --ease: cubic-bezier(.45,0,.2,1); --dur: .7s;      /* smooth */
}
```

## 글꼴
- 제목: 800, 120~160px, 왼쪽 위에 둡니다. 숫자 장 번호(01, 02…)는 제목과 같은 크기로 씁니다.
- 본문: IBM Plex Sans KR 400/600, 34~40px, 줄 간격 1.45.

## 레이아웃
- 12열 × 8행 격자(열 120px, 간격 24px). 모든 요소가 격자선에 맞습니다.
- 2px 검은 선으로 구역을 나눕니다. 그림자와 둥근 모서리는 쓰지 않습니다.
- 표와 차트는 축 이름을 직접 붙이고, 범례는 되도록 쓰지 않습니다.

## 모션
- **선 긋기:** 구분선이 왼쪽에서 오른쪽으로 그어집니다(`scaleX` 0→1, 0.6초).
- **막대:** 아래에서 자라고, 값 라벨은 막대 끝을 따라갑니다.
- 등장 이동 거리는 24px 이하로 둡니다. 화려하지 않게, 또렷하게 움직입니다.

## 인터랙션 아이디어
- 클릭하면 표가 같은 자리에서 막대 차트로 바뀝니다(같은 숫자, 다른 보기).
- 마우스를 올린 행이나 열만 진하게 하고, 나머지는 30%로 흐리게 합니다.
- 단계 번호를 클릭하면 그 단계 설명이 격자 칸 안에서 펼쳐집니다.

## 시그니처 요소
```css
.grid-lines { background-image: linear-gradient(to right, rgba(0,0,0,.06) 1px, transparent 1px); background-size: 144px 100%; }
.dot { width:28px; height:28px; border-radius:50%; background:var(--accent); } /* 장마다 하나 */
```

## 피할 것
- 아이콘을 남발하지 않고, 그라디언트를 쓰지 않습니다.
- 격자에서 1~2px 어긋난 배치는 바로 티가 납니다.
- 빨강은 "지금 볼 곳" 한 군데에만 씁니다.
