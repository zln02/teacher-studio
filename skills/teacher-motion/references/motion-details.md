# 영상·화면 자세한 설명 (motion details)

(Moved out of SKILL.md so the first read stays short. Paths are written from the skill folder. Open only the part you need.)

## 미사일이 없을 때 직접 제작 (STAGE)
**`assets/stage.html`을 다시 타이핑하지 않는다.** `doc.json` + `show.js`(+`extra.css`)만 쓰고 조립한다:
`python3 scripts/build_stage.py --data doc.json --show show.js --css extra.css --out page.html`
- 무대: 1920×1080 고정 좌표(화면에 자동 맞춤). 안전 여백 96px 이상. `body[data-skin]`, CSS 변수(`DOC.vars` → `--이름`).
- `window.DOC` = 모든 글자(제목·문구·스킨·vars). show.js에 과목 문구를 직접 쓰지 않는다.
- `window.SHOW = {start(), onKey?(e)→처리했으면 true, toText?()}`
- STAGE 함수: `h(tag, attrs, html)` 요소 만들기 · `esc(s)` · `split(el)` 글자 단위(단어는 안 끊김) / `split(el,"word")` 단어 단위 · `fitText(el,max,min)` 상자에 맞게 글씨 줄이기 · `setVars` · `bg(fn(ctx,t,W,H))` 배경 캔버스(매 프레임, **t만으로 결정**) · `timeline(tl, ms)` **모든 움직임 등록**(재생·멈춤·녹화·MP4가 이걸로 동작) · `now()` · `clear()` · `toast()` · `el.scene/stage/bg`
- anime.js 4.5.0 (`window.anime`): `anime.createTimeline({autoplay:true}).add(대상, {속성:[시작,끝], duration, delay: anime.stagger(40), ease:"outExpo"}, 위치ms)`, `anime.svg.createDrawable(path)` + `{draw:["0 0","0 1"]}` 선 그리기, `anime.utils.set()`, ease: outExpo·outBack(1.7)·outElastic(1,.6)·inOutQuad·inOutSine.
- 함정(실제로 겪은 것):
  1. anime는 트윈이 **시작될 때까지 시작값을 칠하지 않는다** → `anime.utils.set(대상, 시작값)`을 먼저(미사일 show.js의 `add()` 도우미 참고). 안 하면 그림·글자가 처음부터 보임.
  2. 한 요소의 같은 속성에 트윈 두 개 금지(뒤로 감기 깨짐) → 들어오기는 바깥 div, 나가기는 안쪽 div.
  3. flex 상자 안에서 `split`하면 단어마다 줄이 바뀜 → 글자는 안쪽 블록(div)에 넣고 split.
  4. 반복(loop) 움직임은 `STAGE.timeline(anim, 1)`로 등록(길이 무한대 방지). setTimeout/setInterval로 연출하지 않는다.
  5. 영상 길이 = `STAGE.timeline(tl, 총ms)`. 웹 글꼴이 늦게 오면 `document.fonts` 'loadingdone'에서 fitText 다시.

## 프리셋 E 움직임 낱말 · 고명 (직접 만들 때 · 클릭으로 넘기는 화면)
- **움직임 낱말** `shared/design/motion_e.js` (ES2017, 라이브러리 없음): `preset_e.motion_js()`를 show.js 앞에 붙이고, 요소에 `data-e="..."` + `data-b="몇 번째 클릭"`만 적으면 돼요. `big` 큰 글자(음절마다 45ms 간격으로 떨어지며 흐림→또렷) · `pen` 펜 선 긋기(`data-e-marks`로 글자를 찾아 동그라미·밑줄·화살표 + 짧은 메모) · `note` 손글씨 메모 · `pills` 단계 알약 · `hl` 근거 한 줄 낱말씩 밝히기(숫자는 강조색) · `dot` 주홍 점이 떨어져 밑줄이 됨 · `drag` 이름표 붙은 커서 여러 개가 끌어다 놓기(맞춤선·선택 테두리, **끝은 진짜 결과물** `data-e-result`) · `cursor` 시연 커서 하나(점 따라 이동·클릭, 끝은 진짜 결과물) · `TSE.hud(장, i, n)` HUD 틀. 클릭 덱이 아니면 `TSE.auto()` (→ / 클릭 = 다음, ← = 끝 모습으로 뒤로).
- 값(`preset_e.MOTION`): 들어오기 120~260ms, 움직이는 동안만 흐림, 닿으면 가만히. 뒤로 가기 · 인쇄 · `?static=1` · 움직임 줄이기 = 끝 모습 바로. CSS transition 대신 스크립트 움직임만 (녹화기가 시계를 멈추면 transition은 반쯤에서 찍혀요).
- 장면 규칙: 큰 글자는 핵심 문장에만, 한 장면에 하나, 비유는 진짜 화면을 먼저 보여 준 뒤, 같은 판을 여러 번 보여 주지 말고 이름표만 바꾸기, 커서 장면은 진짜 결과로 끝나고 「몇 초 만에」 같은 속도 주장 금지 (`../teacher-slides/references/content-slides.md` 「Scene rules」).
- **고명(그림 바탕)**: 마지막에, 읽기를 해치지 않는 곳에만. `py shared/design/garnish.py env` → Codex가 있으면 같은 화풍 바탕 2~3장(글자·로고·얼굴 없음, 왼쪽 55% 어둡게; 명령은 `garnish.py plan`이 보여 주고, 꼭 필요하지 않아요), 없으면 `garnish.svg_backdrop()`(코드로 그린 바탕)이나 무료 그림 모음. 그림은 파일 안에 넣고 글 뒤에서 어둡게.

## 파일 안내 (필요할 때만 읽기)
| 파일 | 언제 |
|---|---|
| `references/teacher-language.md` | **항상**: 선생님 말 → 작업, 개발 용어 → 선생님 말 |
| `assets/missiles/<미사일>/README.md` | 미사일 쏠 때 그것 하나만 |
| `assets/missiles/<미사일>/skins/*.json` | 스킨 기본 문구·색 전체 목록이 필요할 때 |
| `assets/missiles/<미사일>/show.js` | 직접 제작 때 수준 기준점·도우미(add/box/fit) 참고 |
| `references/legal-advisory.md` | 음악·글꼴·사진·초상권 권고 문장 |
| `references/motion-prompts.md` | 요청 한 줄을 장면표로 바꿀 때 참고하는 구성 5가지 (출처: awesome-opus5-5-videos, MIT, 우리 말로 고쳐 씀) |
| `assets/missiles/event-promo/README.md` | 행사 오프닝·홍보 30초 (큰 글자 → 그림 → 날짜 → 카드 → 끝 카드, MP4) |
| `../../shared/tools/sound_ears.py` | after exporting a video with narration/BGM: extract the audio (ffmpeg `-vn`, wav) and run `py sound_ears.py listen audio.wav`; fix by lowering BGM under the voice (BGM about 10-15 dB below narration), keep peaks <= -1 dB, no clipping. Optional ears (earshot) install only after consent; without it the basic check still runs. |
| `scripts/build_stage.py` · `scripts/check_page.py` · `scripts/render_mp4.py` | 조립 / 점검 / MP4 (`--yes`: 동의 뒤 작은 도구 설치, 시스템 크롬·ffmpeg 먼저) |
| `shared/` (자동 복사본) | 디자인 `design/design.py --use present --mood 차분`로 색·글꼴 정하기, 부품 `vendor/inline.py`(`build_stage.py --libs chartjs,katex,lucide`), 글꼴 넣기(build가 자동, `--no-fonts`로 끔), 설치 `tools/ensure.py`. 더 화려한 움직임이 꼭 필요하면 GSAP을 공식 CDN에서 보는 순간 불러오는 길만 (저장소에 없음, 기본은 anime.js·CSS. Motion은 2020년 이전 크롬에서 안 돌아가서 `--allow-modern`을 줄 때만 들어가요) |
| 「만든 표시」 | 파일 속 보이지 않는 정보로 `교사 스튜디오 · 박진영`이 자동으로 들어가요(화면에는 안 보임). **선생님이 원할 때만** `build_stage.py --credit`으로 마지막 화면에 작게 「교사 스튜디오로 만듦」을 넣어요 (기본은 끔, 먼저 권하지 않아요) |
| `assets/stage.html` | 읽지 않는다(조립 스크립트가 그대로 복사) |
