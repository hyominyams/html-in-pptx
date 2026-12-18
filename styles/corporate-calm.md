# corporate-calm: 코퍼레이트 캄

**흰 배경, 남색, 숫자가 주인공.** 신뢰와 명료함이 목표입니다. 움직임은 "이해를 돕는 만큼만" 씁니다.
- 어울림: 업무 보고, 성과 발표, 공공기관, 학교 운영 보고, 제안서
- 안 어울림: 오프닝 쇼, 아이들 수업

## 토큰
```css
:root {
  --bg: #FFFFFF; --bg2: #F4F6FA; --surface: #FFFFFF;
  --ink: #15233B; --muted: #5B6B84; --line: #DDE3EC;
  --accent: #1F5EFF; --accent2: #12B886;            /* 파랑 + 성장 초록, 경고 #F59F00 */
  --font-display: 'Pretendard', 'Noto Sans KR', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --display-weight: 700; --tracking: -0.025em;
  --font-body: 'Pretendard', 'Noto Sans KR', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 12px; --shadow: 0 2px 10px rgba(21,35,59,.06);
  --ease: cubic-bezier(.45,0,.2,1); --dur: .6s;      /* smooth */
}
```

## 글꼴
- 제목: 700, 72~96px. 위에 **결론 문장**을 쓰고, 그 아래 근거를 둡니다.
- 핵심 숫자: 160~220px, `--accent`, 바로 아래 단위와 기간을 씁니다.
- 본문: 500, 34~38px.

## 레이아웃
- 위에 제목 띠, 가운데 내용, 아래에 출처 한 줄(24px, `--muted`)을 둡니다.
- KPI 카드 3~4개를 가로로 놓고, 카드마다 숫자, 증감(▲▼), 작은 스파크라인을 넣습니다.

## 모션
- **카운트업:** 숫자가 1.2초 동안 0에서 목표값으로 올라갑니다(ease-out).
- **차트:** 막대·선이 왼쪽부터 그려집니다. 강조 막대만 `--accent`, 나머지는 회색으로 둡니다.
- 페이드와 20px 이동만 씁니다. 회전과 튀는 효과는 쓰지 않습니다.

## 인터랙션 아이디어
- 연도 탭을 누르면 같은 차트의 값이 부드럽게 바뀝니다(전환 애니메이션).
- 지도나 조직도에서 구역을 누르면 세부 숫자가 열립니다.
- "만약에" 슬라이더: 예산을 끌면 예상 결과 숫자가 다시 계산됩니다.

## 시그니처 요소
```css
.kpi { background:var(--surface); border:1px solid var(--line); border-radius:var(--radius); padding:40px 44px; box-shadow:var(--shadow); }
.kpi b { display:block; font-size:120px; font-weight:800; color:var(--accent); letter-spacing:-.03em; }
.delta.up { color:var(--accent2); } .delta.down { color:#E03131; }
```

## 피할 것
- 3D 차트와 원그래프(조각 5개 이상)는 쓰지 않습니다. 장식용 아이콘도 넣지 않습니다.
- 한 장에 숫자는 네 개까지만 둡니다. 나머지는 부록으로 보냅니다.
