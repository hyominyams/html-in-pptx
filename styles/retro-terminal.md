# retro-terminal: 레트로 터미널

**CRT 모니터, 초록·호박색 글자, 아스키 아트.** 타자 치듯 글자가 찍히고, 스캔라인이 흐릅니다.
- 어울림: 코딩·AI 수업, 개발자 발표, 게임·해커톤, 역사(컴퓨터의 역사)
- 안 어울림: 따뜻한 감성, 공식 보고

## 토큰
```css
:root {
  --bg: #050A06; --bg2: #0B140D; --surface: #08100A;
  --ink: #B8FFC9; --muted: #5FA572; --line: #1B3322;
  --accent: #39FF6A; --accent2: #FFB000;            /* 초록 인광 + 호박색 경고 */
  --font-display: 'Galmuri11', 'D2Coding', Consolas, Menlo, monospace;
  --display-weight: 700; --tracking: 0;
  --font-body: 'D2Coding', 'JetBrains Mono', Consolas, Menlo, monospace;
  --radius: 0px; --shadow: 0 0 12px rgba(57,255,106,.55);
  --ease: steps(6); --dur: .4s;                      /* mechanical */
}
```

## 글꼴
- 제목: Galmuri(픽셀) 또는 D2Coding 700, 96~140px. `text-shadow`로 은은한 빛번짐을 줍니다.
- 본문: D2Coding, 34~40px. 프롬프트 기호(`>`, `$`)로 줄을 시작합니다.

## 레이아웃
- 터미널 창 하나가 화면을 거의 채웁니다. 위에 제목 막대(`● ● ●  session — 80×24`)를 둡니다.
- 아스키 아트는 `<pre>` 대신 캔버스에 문자로 그리면 실시간으로 움직일 수 있습니다.

## 모션
- **타이핑:** 글자가 한 자씩 찍히고(0.03초 간격), 끝에서 커서 █가 깜빡입니다(0.5초 주기).
- **스캔라인 + 깜빡임:** 반복 그라디언트를 깔고, 밝기를 98~100%로 아주 약하게 흔듭니다.
- 등장은 `steps()`로 끊어서 합니다. 부드러운 이징은 쓰지 않습니다.

## 인터랙션 아이디어
- 실시간 아스키 3D: 문자 밝기표 `" .:-=+*#%@"`로 3D 물체를 그리고, 드래그로 돌립니다.
- 명령어를 입력하면 답이 찍힙니다(청중 질문을 미리 준비).
- 클릭하면 "부팅" 화면이 지나가고 다음 내용이 나타납니다.

## 시그니처 요소
```css
.crt::before { content:''; position:absolute; inset:0; pointer-events:none;
  background:repeating-linear-gradient(to bottom, rgba(0,0,0,.28) 0 2px, transparent 2px 4px); }
.cursor { display:inline-block; width:.6em; height:1em; background:var(--accent); animation:blink 1s steps(1) infinite; }
@keyframes blink { 50% { opacity:0; } }
```

## 피할 것
- 초록 글자를 한 장 가득 채우지 않습니다. 강조할 곳만 밝게 둡니다.
- 프로젝터에서는 진한 초록이 뭉개집니다. 본문은 `--ink`(밝은 초록)로 씁니다.
