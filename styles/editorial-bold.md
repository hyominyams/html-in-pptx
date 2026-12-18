# editorial-bold: 에디토리얼 볼드

잡지 표지처럼 **아주 큰 글자 + 브랜드 한 색**. 여백이 넓고, 사진·도형이 화면 밖으로 넘칩니다.
- 어울림: 브랜드 소개, 강연, 포트폴리오, 행사 오프닝
- 안 어울림: 표가 많은 보고

## 토큰
```css
:root {
  --bg: #FBF7F2; --bg2: #F3E9E1; --surface: #FFFFFF;
  --ink: #1A1416; --muted: #6B5E63; --line: #E4D8D0;
  --accent: #BB2649; --accent2: #F6D3DB;          /* 브랜드 색으로 바꿔 쓰기 */
  --font-display: 'Pretendard', 'Noto Sans KR', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --display-weight: 900; --tracking: -0.045em;
  --font-body: 'Pretendard', 'Noto Sans KR', system-ui, -apple-system, 'Segoe UI', 'Malgun Gothic', 'Apple SD Gothic Neo', sans-serif;
  --radius: 0px; --shadow: none;
  --ease: cubic-bezier(.2,.8,.2,1); --dur: .9s;      /* snappy */
}
```
다크 버전: `--bg:#0C0708; --ink:#FBF7F2; --muted:#A8989E; --line:#2A2226`.

## 글꼴
- 제목: Pretendard 900, 140~220px, 자간 -4%. 두 줄까지만 씁니다.
- 본문: Pretendard 500, 36~44px.
- 숫자: 제목 글꼴로 300px 이상 크게 씁니다. 화면 밖으로 조금 잘려도 됩니다.

## 레이아웃
- 12열 격자, 바깥 여백 120px. 제목은 왼쪽 정렬로 화면 높이 1/3 지점에 둡니다.
- 한 장에 강조색 면은 하나만 씁니다(큰 사각형, 반쪽 패널 등).
- 사진은 화면 끝까지 꽉 채우고(bleed), 글자를 사진 위에 겹쳐도 됩니다.

## 모션
- **글자 등장:** 줄 단위로 아래에서 위로(`translateY(100%)` → 0) 마스크 안에서 올라옵니다. 0.08초 간격으로 순서를 둡니다.
- **면 전환:** 강조색 면이 한쪽에서 쓸고 지나갑니다(`scaleX` 0→1→원점 반대쪽).
- **숫자:** 0에서 목표값까지 카운트업 1.2초.

## 인터랙션 아이디어
- 마우스를 따라 큰 글자의 굵기가 바뀝니다(가변 글꼴 `font-weight`를 거리로 계산).
- 클릭하면 강조색 면이 펼쳐지며 다음 문장으로 바뀝니다.
- 이미지 위를 지나가면 강조색 원이 따라오며 그 안에서만 컬러로 보입니다(`clip-path: circle()`).

## 시그니처 요소
```html
<i class="mark"></i>  <!-- 속이 빈 사각형: 장마다 같은 자리에 반복 -->
<style>.mark{position:absolute;left:120px;top:110px;width:56px;height:56px;border:10px solid var(--accent);}</style>
```

## 피할 것
- 강조색을 세 군데 넘게 쓰지 않습니다. 한 장에 글꼴 굵기는 세 가지까지만 씁니다.
- 가운데 정렬 본문, 그림자, 둥근 카드는 쓰지 않습니다.
