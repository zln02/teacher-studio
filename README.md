# 수업 자료 제작 도구 · 교사 스튜디오

**Claude나 Codex에 수업 주제를 알려 주면 퀴즈 게임과 발표 자료를 만들 수 있어요.** 게임은 HTML 파일 하나로 저장해 인터넷이 없는 교실에서도 실행할 수 있어요.

[**설치하기**](INSTALL.md)　·　[**수업 자료 시연**](https://zln02.github.io/demo.html#s5)　·　[요청 예시](#examples)　·　[검사 방법](#how)　·　[English](README.en.md)

> 5학년 과학 태양계 퀴즈쇼 만들어 줘. 모둠별로 점수를 세고 정답마다 해설도 보여 줘.

<a href="https://zln02.github.io/#studio"><img src="https://zln02.github.io/img/portfolio/studio.png" width="480" alt="수업 자료 요청과 완성된 퀴즈 게임 예시"></a>

## 수업 전에 확인할 것

1. **만들 때**　코드 실행과 파일 저장이 가능한 앱에서 [설치 안내](#install)를 따라 스킬을 설치하고 새 대화에 위 문장을 입력하세요.
2. **게임을 받을 때**　AI가 문제와 해설을 기획하면 미리 시험한 부품으로 게임을 조립해요. 브라우저 검사 환경이 있으면 마지막 문제까지 자동으로 실행해요. 환경이 없으면 이 검사는 건너뛰어요.
3. **교실에서**　저장한 파일을 수업에 쓸 기기에서 열고, 화면과 버튼이 잘 작동하는지 확인하세요. 정답과 해설이 수업 내용에 맞는지도 직접 확인해 주세요.

## 어떤 자료가 필요한가요?

| 하고 싶은 일 | 확인할 예시 |
| --- | --- |
| 수업을 시작하거나 퀴즈를 진행하고 싶어요 | [수업 게임과 발표 자료](#examples) · [요청 문장 모음](docs/prompts.md) |
| 설문을 그래프로 만들고 숫자가 맞는지 점검하고 싶어요 | [합성 설문 보고서](examples/design-review/data-survey.png) · [오류를 넣어 보는 실습](https://zln02.github.io/demo.html#report) |
| 내 환경에서 쓸 수 있는지 확인하고 싶어요 | [앱별 지원 범위](#compatibility) · [설치 방법](#install) · [공유 전 확인](#responsibility) |

교사 스튜디오는 **자료 제작과 점검을 위한 스킬 8개**로 구성돼요. 수업마다 문제와 설명을 바꾸고 글자 겹침과 학생 정보 입력란을 점검할 수 있어요. 과목 소개 영상, 가정통신문·공문, 엑셀·CSV 그래프 보고서도 만들 수 있어요.

별도 서버를 띄우지 않고 앱의 코드 실행 환경에서 자료를 만듭니다. [교실 도구 검사](skills/teacher-class-tools/scripts/check_tool.py#L135-L202)에서는 타이머가 끝나고 초기화되는지, [보고서 검사](skills/teacher-data/scripts/check_report.py#L155-L223)에서는 그래프와 본문 수치가 집계 결과와 맞는지 확인해요.

<details>
<summary><strong>보고서 숫자가 틀리면 어떻게 알 수 있나요?</strong></summary>

합성 설문 84건에서 안전 항목의 합계는 364점입니다. 안전 항목의 평균은 약 4.33점입니다. 그래프 데이터에는 4.33을 저장하고, 그래프 화면과 요약문에는 소수점 한 자리로 반올림한 4.3점을 표시합니다. [검사 코드](tools/test_report_integrity.py)는 이 값을 원자료에서 다시 계산하고, 그래프나 요약 한 곳만 4.2점으로 바꾼 사본을 만들어 해당 오류를 잡는지 확인합니다.

저장소 최상위에서 `python3.12 tools/test_report_integrity.py`를 실행하세요. 합성 설문만 사용하며, 실제 학생 자료나 AI 계정은 필요하지 않습니다. 2026년 12월 Codex의 도움으로 추가한 테스트입니다.

</details>

<details>
<summary><strong>더 간단한 예시로 설치를 확인하려면 5분 타이머를 만들어 보세요</strong></summary>

1. [설치 안내](INSTALL.md)에서 쓰고 있는 앱을 고르고 같은 버전의 스킬 8개를 설치해요. 자료를 만들 때는 코드 실행과 파일 저장 권한이 필요해요.
2. 새 대화에서 **「5분 타이머 만들어 줘」**라고 요청하고 HTML 파일을 저장해요.
3. 수업에 쓸 전자칠판이나 태블릿에서 파일을 열어 숫자가 잘 보이는지, 버튼이 터치로 작동하는지 확인해요.

> 저장한 타이머는 AI 계정이나 인터넷 없이도 열 수 있어요. [타이머 제작 도구](skills/teacher-class-tools/scripts/build_tool.py#L153-L160)는 가능하면 한글 글꼴을 파일에 넣고, 넣지 못하면 기기의 기본 글꼴을 써요. 영상의 MP4 저장 여부는 앱에 따라 달라요. 수업 전에 내용과 출처, 개인정보가 드러나는 부분을 직접 확인해 주세요.

</details>

---

<a id="how"></a>

## 무엇을 자동으로 검사하나요?

중학교에서 AI 교육을 지원하던 박진영이 기획부터 구현과 평가까지 맡은 개인 프로젝트입니다. 수업 중에 게임이 멈춰도 교사가 코드를 고치기는 어렵습니다. 그래서 게임 코드를 매번 새로 생성하는 대신 [검증한 부품을 조립](docs/decisions/0002-ai-writes-short-spec.md)하고 [브라우저에서 게임을 실행](skills/teacher-game/scripts/check_game.py#L363-L430)해 진행 오류와 화면 잘림을 찾도록 했습니다. 새로운 게임 방식을 지원하려면 그에 맞는 부품을 추가해야 합니다.

[설계 과정과 실행 화면](https://zln02.github.io/#studio) · [교사 중심 설계](docs/decisions/0010-identity-teacher-first.md) · [학생 정보 보호 원칙](docs/decisions/0006-student-privacy-no-student-ai.md)

<details>
<summary><strong>일반 AI와 같은 과제를 비교한 결과와 한계</strong></summary>

과제 8개를 두 모델에서 각각 한 번씩 실행했습니다. [공통 자동 검사](docs/research/ceiling-eval-2026-11/README.md)에서 문제가 하나 이상 발견된 자료는 일반 AI가 16개 중 11개, 교사 스튜디오가 16개 중 8개였습니다. **복습 게임만 보면 두 방식 모두 지적이 2건**이었습니다. 실제 수업 중 오류나 교사의 준비 시간이 줄었는지는 측정하지 않았습니다.

어느 방식으로 만든 자료인지 알리지 않고 AI에 채점을 맡겼을 때는 두 방식의 평균 점수가 비슷했습니다. 두 모델에서 모두 교사 스튜디오의 점수가 높았던 과제는 한글 가정통신문, 처음 보는 요청, 복습 게임이었습니다. 일반 AI는 수업 발표 자료, 공공 발표 자료, PDF 안내문에서 앞섰습니다. 홍보 발표 자료와 수학 프로그램은 모델에 따라 달랐습니다. [발표 자료와 PDF를 수정한 뒤 다시 평가한 기록](docs/research/ceiling-eval-2026-11/rerun-ppt-pdf.md)

**고칠 점**

- [ ] 과제마다 한 번씩만 돌렸어요. 여러 번 돌려 평균을 내야 작은 차이를 믿을 수 있어요.
- [ ] 심사도 AI가 했어요. 선생님께 어느 쪽이 나은지 직접 여쭤봐야 해요.
- [ ] 발표자료는 아직 그냥 AI에게 맡기는 편과 비슷해요.

</details>

---

## 👥 누가 쓰나요

선생님을 위해 만든 도구지만 학교 밖에서도 쓸 수 있어요. 용도와 분위기, 누가 볼 자료인지 알려 주세요.

| 누가 | 이렇게 말해 보세요 |
|---|---|
| 👩‍🏫 선생님 | 「5학년 과학 태양계 퀴즈쇼 만들어 줘」 |
| 💼 직장인 | 「팀 워크숍 오프닝 슬라이드 6장, 깔끔하게」 |
| 🏪 자영업자 | 「우리 카페 신메뉴 소개 영상, 따뜻한 느낌으로」 |
| 🎓 학생 | 「동아리 발표 슬라이드 만들어 줘」 <sub>(Claude는 만 18세 이상만 쓸 수 있어요 — 서비스 이용 기준을 확인해 주세요)</sub> |
| 🧑‍💻 개발자·데이터 분석가 | 「이 기능 테스트부터 짜고 구현해 줘」 · 「이 CSV 정리해서 요약해 줘」 <sub>코딩에는 기존 스킬을 활용해요. CSV·엑셀은 `teacher-data`가 원본을 집계해 그래프 보고서로 만들어요.</sub> |
| 🎬 크리에이터 | 「구독자 1만 명 기념 퀴즈 게임, 화려하게」 |

<details>
<summary><b>지금 들어 있는 기능</b></summary>

- 🎮 **게임**: 7가지 방식(퀴즈·서바이벌·방탈출·짝 맞추기·빙고·말판·분류), 요청에 맞는 자동 테마, 정답·축하 연출과 효과음을 더하는 Wow 키트
- 🖥 **슬라이드** · 수업·홍보·기관 보고·개인 용도에 맞춰 웹 발표 자료나 편집 가능한 PPT 파일 만들기
- ✨ **영상·화면** · 과목 소개와 수업 시작 화면 만들기. MP4 저장은 [앱별 지원 범위](#compatibility) 참고
- 📄 **문서**: 공문·가정통신문·안내문·보고서를 한글(HWPX)·워드·PDF로, 받은 양식 채우기·한글 파일 고치기·PDF 합치기 (공문 형식 자동 점검)
- ⚖️ **법률 안내**: 공식 출처에서 최신 법을 찾아 근거와 함께
- 🧰 **수업 도구** · 타이머·번호 뽑기·모둠·대진표·점수판 ([설치 파일](dist/teacher-class-tools.zip))
- 🎞 **영상 눈(video_eyes)**: 내 컴퓨터 안에서만 영상의 장면·자막을 읽어요
- 🧭 **기획** · 요청이 모호하면 추천안을 포함해 세 가지 방향과 미리보기 카드를 제시해요. 질문은 최대 5개를 한꺼번에 드려요. 「네」라고 답하면 추천안을 적용하고 「알아서」라고 하면 바로 만들어요. 기획·조사·분석은 한 장짜리 초안으로 시작해요.
- 🎬 **제작** · 기획과 대본을 정하고 장면 순서를 한 장에 그린 뒤 제작·수정을 거쳐요. 확인은 최대 세 번이고 타이머처럼 간단한 일은 단계를 줄여요. 마지막에는 화면 크기, 휴대폰·TV 표시, 인쇄, 개인정보, 출처를 점검해요. 게시와 전송은 직접 해 주세요.
- 🔎 **추가 도구** · 별도 스킬이 필요하면 저장소와 사용 허가 조건, 최근 업데이트, 설치 명령을 확인해요. 선생님이 동의해야 설치하고 사용한 스킬과 자료 출처를 남겨요.
- 💻 **코딩·문서·웹·보안 점검** · Claude 공식 문서 스킬 등 추천 도구를 활용해요. 알맞은 도구가 없으면 AI가 직접 시도하고 두 번까지 수정해요.
- ⚙️ **첫 설정**: 학교급·과목·기기를 한 번만 물어 내 컴퓨터에 기억해요 · Claude Code는 플러그인 설치도 돼요
</details>

## 🎨 내 양식대로

학교나 회사에서 쓰던 양식, 참고 사진이나 영상이 있다면 함께 주세요. 로고·색·글꼴을 참고해 만들고, 지정한 양식이 없으면 기본 디자인을 써요.

```text
이 파일(우리 회사 발표 양식) 느낌 그대로 슬라이드 만들어 줘.
이 사진 색감으로 우리 반 퀴즈쇼 꾸며 줘.
```

> [!NOTE]
> 올린 양식·참고 자료의 저작권과 상표는 내가 써도 되는 것인지 확인해 주세요. 파일 자체를 그대로 옮겨 주는 변환이 아니라, 그 느낌을 참고해 새로 만들어요.

---

## ✨ 어떻게 이렇게 되나요

| 1️⃣ 수업 방식을 알려 주세요 | 2️⃣ AI가 자료를 만들어요 | 3️⃣ 수업 전에 확인해요 |
|---|---|---|
| 「5학년 과학 태양계 퀴즈쇼」에 모둠 수나 해설 방식을 덧붙여 보세요. | 스킬이 요청에 맞는 도구를 고르고, 미리 시험해 둔 게임 틀에 문제와 해설을 넣어요. | 도구가 구형 크롬 호환성, 글자 겹침, 학생 정보 입력란을 점검해요. 선생님은 정답과 해설을 검토하고 실제 기기에서 열어 보세요. |

---

<a id="examples"></a>

## 💬 이렇게 말하면, 이렇게 나와요

아래는 **한 줄 요청을 받아 실제로 만든 결과**를 그대로 녹화한 거예요. 요청 문장과 만든 방법은 [docs/examples.md](docs/examples.md)에 모두 적어 두었어요.

<table>
<tr>
<td width="50%">

> **「5학년 과학 태양계 퀴즈쇼 만들어 줘」**

<img src="docs/gallery/ex-quiz-solar-system.gif" alt="태양계 퀴즈쇼 플레이 화면">

<sub>🎮 로봇 진행자 · 모둠 점수 · 정답마다 정거장 불이 켜지고 마지막엔 워프 · 해설 포함 6문제</sub>

</td>
<td width="50%">

> **「3학년 분리배출 게임 만들어 줘, 태블릿으로」**

<img src="docs/gallery/ex-drag-recycle.gif" alt="분리배출 로봇 공장 게임 화면">

<sub>🎮 끌어서 분류하는 공장 · 정답마다 로봇 배터리 충전 · 10개 물건 · 해설 카드</sub>

</td>
</tr>
<tr>
<td>

> **「6학년 과학 광합성 수업 슬라이드 만들어 줘」**

<img src="docs/gallery/ex-slides-photosynthesis.gif" alt="광합성 칠판 슬라이드">

<sub>🖥 글씨가 칠판에 써지는 8장 · 카드·단계·정답 공개 퀴즈 · 선생님 메모 · PDF 인쇄</sub>

</td>
<td>

> **「1학년 영어 과목 소개 영상 만들어 줘, 뉴스처럼」**

<img src="docs/gallery/ex-intro-english.gif" alt="영어 과목 소개 뉴스 영상">

<sub>✨ 뉴스 속보 방송 스타일 약 44초 영상 · MP4로도 저장 (여기선 하이라이트만)</sub>

</td>
</tr>
<tr>
<td>

> **「수업 시작할 때 띄울 화면 만들어 줘, 오늘은 분수의 덧셈」**

<img src="docs/gallery/ex-opening-fractions.gif" alt="분수의 덧셈 수업 시작 화면">

<sub>⏱ 카운트다운 5→1 · 오늘의 주제와 목표 · 누르면 「수업 시작!」</sub>

</td>
<td valign="middle">

**📋 요청·내용 전체 기록**

위 5개를 만든 요청 문장, 내용 파일, 점검 결과(모두 통과)와 다시 만드는 명령을 모아 두었어요.

→ [docs/examples.md](docs/examples.md)

</td>
</tr>
</table>

> [!NOTE]
> 문제와 설명은 AI가 쓴 초안이에요. 수업에 쓰기 전에 한 번 확인해 주세요. 용량 때문에 GIF는 핵심 장면만 보여 드려요.

<details>
<summary><b>🎨 다른 디자인 더 보기</b></summary>

&nbsp;

<table>
<tr>
<td width="50%"><img src="docs/gallery/quiz-show-tv-studio.gif" alt="퀴즈쇼 방송국 디자인"><br><sub><b>🎮 퀴즈쇼</b> · 방송국 — 진행자·박수 전광판·팀 단상</sub></td>
<td width="50%"><img src="docs/gallery/subject-intro-science-neon.gif" alt="과학 과목 소개 영상"><br><sub><b>✨ 과목 소개 영상</b> · 과학 네온 — MP4로도 저장</sub></td>
</tr>
<tr>
<td><img src="docs/gallery/lesson-deck-clean-keynote.gif" alt="깔끔한 발표 슬라이드"><br><sub><b>🖥 수업 슬라이드</b> · 키노트형 — 한 줄씩 등장·퀴즈 공개</sub></td>
<td><img src="docs/gallery/subject-intro-korean-brush.gif" alt="국어 과목 소개 영상"><br><sub><b>✨ 과목 소개 영상</b> · 국어 붓글씨 — 먹 번짐·낙관</sub></td>
</tr>
<tr>
<td colspan="2"><img src="docs/gallery/lesson-opening-bold-pop.gif" alt="수업 시작 화면 팝 디자인" width="50%"><br><sub><b>⏱ 수업 시작 화면</b> · 팝 — 색이 확 바뀌는 카운트다운</sub></td>
</tr>
</table>

**게임 9종 (퀴즈쇼 · 방탈출 · 끌어서 보내기, 각 3가지 디자인)**

| 퀴즈쇼 | 방탈출 | 끌어서 보내기 |
|---|---|---|
| <img src="docs/gallery/play-quiz-show-tv-studio.jpg" alt="방송국"><br><sub>방송국</sub> | <img src="docs/gallery/title-escape-room-joseon.jpg" alt="거북선 작전실"><br><sub>거북선 작전실</sub> | <img src="docs/gallery/play-drag-deliver-post-office.jpg" alt="달밤 우체국"><br><sub>달밤 우체국 (영어 발음)</sub> |
| <img src="docs/gallery/play-quiz-show-golden-bell.jpg" alt="강당 종 울리기"><br><sub>강당 종 울리기</sub> | <img src="docs/gallery/title-escape-room-lab.jpg" alt="해독제 실험실"><br><sub>해독제 실험실</sub> | <img src="docs/gallery/play-drag-deliver-cell-feed.jpg" alt="세포 먹이 주기"><br><sub>세포 먹이 주기</sub> |
| <img src="docs/gallery/play-quiz-show-space-quiz.jpg" alt="우주 정거장"><br><sub>우주 정거장</sub> | <img src="docs/gallery/title-escape-room-temple.jpg" alt="태양 신전"><br><sub>태양 신전</sub> | <img src="docs/gallery/play-drag-deliver-recycle.jpg" alt="분리수거 로봇"><br><sub>분리수거 로봇</sub> |

</details>

---

<a id="install"></a>

## 🚀 시작하기 (주문 한 줄)

쓰는 AI의 대화창에 **이 문장 하나만** 붙여 넣으세요. 내려받기, 설치, 설정은 AI가 알아서 해요.

```text
https://github.com/zln02/teacher-studio 를 내려받아 START.md대로 준비해 줘. 나는 선생님이고 코딩은 몰라. 설치와 설정은 네가 알아서 해 줘.
```

- **Claude**(무료 포함): 설정 → Capabilities에서 코드 실행이 켜져 있어야 해요. 채팅에서는 설치 없이 바로 쓰고, 새 대화를 열면 문장을 한 번 더 붙여요.
- **ChatGPT**: 컴퓨터용 앱의 **Codex**에서 붙여요. 한 번만 하면 계속 남아요.
- AI가 「내려받을 수 없다」고 하면 [가방 파일](dist/teacher-studio-bag.zip)을 받아 대화창에 끌어다 놓고 「START.md대로 준비해 줘」라고 말하세요.

<details>
<summary><b>다른 방법으로 설치하기</b></summary>

앱에서 사용할 수 있는 방법 **하나**를 고르세요. 도구 8개는 서로 연결돼 있어서 같은 버전으로 전부 설치해야 해요.

| 사용하는 환경 | 설치 방법 |
|---|---|
| Claude Code · Codex | 아래 문장을 붙여 넣으세요. 설치 과정에 Python 3.9 이상과 파일 저장 권한이 필요해요. |
| Claude 앱·웹에서 스킬 파일을 올릴 수 있는 경우 | [배포 폴더](dist/)의 ZIP 8개를 하나씩 올려요. 자료를 만들려면 코드 실행도 켜야 해요. |
| 직접 설치하거나 업데이트할 때 | [설치 안내](INSTALL.md)에서 Windows 또는 macOS 절차와 설치 확인 방법을 보세요. |

</details>

<details>
<summary><b>💻 Claude Code 또는 Codex에 직접 설치하는 경우</b></summary>

```text
https://github.com/zln02/teacher-studio 의 INSTALL.md를 읽고 그대로 설치해 줘. 나는 선생님이고 코딩은 몰라.
```

설치가 끝나면 새 대화에서 **「교사 스튜디오 시작」**이라고 말하거나, 만들고 싶은 걸 바로 말하세요.
</details>

<details>
<summary>명령창이나 폴더 복사로 직접 설치할 때</summary>

- 명령창에서 `npx skills add zln02/teacher-studio`를 쓰는 경우 8개 모두 선택해요.
- Claude Code의 플러그인 설치 명령은 `/plugin install teacher-studio --marketplace zln02/teacher-studio`예요.
- 직접 복사할 때는 [skills](skills/)의 폴더 8개를 함께 복사해요. 기존 설치본이 있으면 먼저 따로 보관하고 [설치 안내](INSTALL.md)에서 앱별 위치를 확인하세요.
</details>

<details>
<summary><b>🧭 앱별 설치 방법 한눈에 보기</b> (2026-12-23 기준 · 앱 버전과 관리자 설정에 따라 달라질 수 있어요)</summary>

| 쓰는 곳 | 방법 | 알아 둘 점 |
|---|---|---|
| Claude 앱·웹 (Chat, Cowork) | 왼쪽 메뉴의 Plugins → Add → Add marketplace → Add from a repository → `zln02/teacher-studio` | [공식 안내](https://support.claude.com/en/articles/13837440-use-plugins-in-claude-cowork)로는 플러그인을 모든 요금제에서 써요(Cowork 탭은 Pro 이상). Team·Enterprise는 관리자 허용이 필요해요 |
| 주소로 안 붙을 때 | [가방 파일](dist/teacher-studio-bag.zip)을 대화창에 끌어다 놓고 「이 파일을 풀어서 START.md대로 준비해 줘」라고 말하기 | 예전 화면이면 Customize → Skills → + → Create skill → Upload a skill에서 ZIP 8개를 하나씩 올려요 |
| ChatGPT 개인 계정 | **Codex 앱**: 스킬 폴더 `~/.agents/skills`, skill-installer에 GitHub 폴더 주소, 또는 플러그인 | 일반 ChatGPT 화면에는 개인용 설치가 없어요 |
| ChatGPT Business·Enterprise·Edu | Skills 파일 업로드 | 관리자가 허용해야 해요 |
| Gemini 앱 | SKILL.md 형식 Skills 업로드 (2026-10부터) | 도구(스크립트)를 못 돌리면 결과가 제한적이에요 |
| Google Antigravity | 작업 폴더의 `.agents/skills`에 스킬 폴더 8개를 넣는 방식 | **아직 끝까지 시험하지 못했어요.** 개인 구글 계정은 무료로 쓰고, 학교 Workspace 요금제에는 들어 있지 않아요. 예전 Gemini CLI의 개인 무료 사용은 2026-06-18에 끝났어요 |
</details>

<details>
<summary><b>💬 Claude 앱 Chat(claude.ai)을 쓰는 경우</b></summary>

1. 왼쪽 메뉴의 **Plugins → Add → Add marketplace → Add from a repository** 에 `zln02/teacher-studio` 를 넣습니다. 목록에 나온 「교사 스튜디오」를 추가합니다.
2. 안 되면 [가방 파일](dist/teacher-studio-bag.zip)을 받아 대화창에 끌어다 놓고 「이 파일을 풀어서 START.md대로 준비해 줘」라고 말합니다. (왼쪽에 Customize만 보이는 예전 화면이면 [`dist/`](dist/)의 ZIP 8개를 Customize → Skills → + → Create skill → Upload a skill에서 하나씩 올립니다)
3. **설정 → Capabilities** 에서 코드 실행·파일 만들기(Code execution and file creation)가 켜져 있는지 확인합니다. AI가 도구를 직접 돌려 파일을 만들기 때문입니다.
4. 새 대화에서 **「교사 스튜디오 시작」** 이라고 말합니다.
</details>

### 💬 설치 후 첫 화면

```text
🎉 교사 스튜디오 준비 완료!
· 지금 쓰는 곳: Claude Code          · 결과 보기: 크롬 창으로 자동으로 열어요
· 영상: MP4 영상 파일까지 바로 만들어요   · 나누기: 학교 드라이브·USB로 / 링크는 Claude 앱 '게시'

무엇을 만들까요? 번호나 말로 편하게 말씀해 주세요.
1. 🎮 수업 게임 — 퀴즈쇼·종 울리기 / 방탈출 / 끌어서 보내기(단어·분류)
2. 🖥 수업 슬라이드 — 칠판 / 깔끔한 발표 / 파스텔 노트
3. ✨ 과목 소개 영상 — 첫 시간에 틀 30~40초 영상
4. ⏱ 수업 시작 화면 — 카운트다운 + 오늘의 주제
5. 💬 그냥 말로 할게요 (예: 「중2 과학 빛과 파동 방탈출, 칠판용」)
```

이미 원하는 걸 말했다면 메뉴 없이 바로 만들고, **이 환경에서 안 되는 기능이 있으면 한 줄로 먼저 알려 드려요.**

---

## 🧰 안에 무엇이 들어 있나요

<details>
<summary><b>🧰 지금 바로 만들 수 있는 것 (펼쳐서 보기)</b></summary>

| 분야 | 만들 수 있는 것 | 고를 수 있는 디자인 | 이럴 때 |
|---|---|---|---|
| 🎮 수업 게임 | **퀴즈쇼** | 방송국 · 강당 종 울리기 · 우주 정거장 | 퀴즈·OX·종 울리기, 칠판 모둠전 |
| | **방탈출** | 거북선 작전실 · 해독제 실험실 · 태양 신전 | 단원 마무리, 반 전체 협동 (3~6단계) |
| | **끌어서 보내기** | 달밤 우체국 · 세포 먹이 · 분리수거 로봇 | 단어 뜻, 분류, 짝 맞추기, 태블릿 |
| 🖥 슬라이드 | **짧은 JSON → 디자인된 발표** (13 스타일 × 장 23종, QR·타이머·그래프·수식·표, 편집되는 PPT) | 용도 4가지: 수업·홍보·기관 보고·개인 | 수업·연수·설명회·회사·모임 |
| 📄 문서 | **공문·가정통신문·안내문·보고서** (한글 HWPX·워드·PDF) | 공문 형식(1. 가. 1) …·끝·붙임·날짜) 자동, 양식 채우기·원본 서식 유지 고치기 | 교무 업무, 학부모 안내, PDF 정리 |
| 🧰 수업 도구 | **타이머 · 뽑기 · 모둠 · 대진표 · 점수판** | 오프라인 HTML 1개 | 교실, 가족·동호회 |
| 📊 자료 분석 | **엑셀·CSV → 쉬운 그래프 보고서** | 점수·설문·가계부·매출 | 이름은 가리고 숫자는 대조 |
| ✨ 영상·화면 | **과목 소개 영상** | 과학 네온 · 국어 붓글씨 · 영어 뉴스 | 첫 시간, 과목 홍보 |
| | **수업 시작 화면** | 팝 · 종이 | 집중시키기, 오늘의 주제 |
| ⚖️ 법률 안내 | **「이거 써도 돼요?」 답 카드** | 저작권·개인정보·AI 규정·생기부 | 그때그때 공식 출처에서 최신 법을 찾아 근거 링크와 함께 |

> [!NOTE]
> 디자인은 출발점일 뿐이에요. **어디에 쓸지, 어떤 느낌인지, 참고 사진·영상**을 주시면 색·글씨·속도를 그 느낌으로 바꿔 만들어요.
> 목록에 없는 요청도 같은 부품과 자동 점검으로 직접 만들어 드려요 (조금 더 걸려요).

**준비 중인 전용 도구** · 영상 편집(자르기·자막·사진 영상) · 학습지 · 자료 조사. [기능별 진행 상황](MAP.md)에서 확인할 수 있어요.

</details>

---

<a id="compatibility"></a>

## ✅ 어디서 무엇이 되나요

| | Claude 앱·웹 | Claude Code | Codex |
|---|---|---|---|
| 설치 | Plugins에 주소 한 줄 (안 되면 한 파일 묶음 올리기) | 설치 한 줄 → `~/.claude/skills` | 설치 한 줄 → `~/.agents/skills` |
| 만들기 + 자동 점검 | ✅ 코드 실행(AI가 도구를 직접 돌리는 기능) 켜기 | ✅ | ✅ |
| 결과 받는 법 | 오른쪽 미리보기·다운로드 (클라우드에서 만들어 내 컴퓨터 폴더에는 직접 못 써요) | 내 컴퓨터에 파일로 저장, 크롬 자동 열기 | 내 컴퓨터에 파일로 저장, 크롬 열기 |
| 공유 링크·QR | ✅ 「게시」 | ➖ 파일로 전달 | ➖ 파일로 전달 |
| 영상 파일 | 🎥 크롬 녹화(.webm) — 인터넷이 제한돼 MP4 변환 도구(ffmpeg)는 안 될 가능성이 커요 | ✅ MP4 (처음 요청할 때 영상 도구(ffmpeg) 설치, 약 150MB) | ✅ MP4 (처음 요청할 때 설치, 인터넷 허용 필요) |
| 법률 안내 최신 확인 | ✅ 웹 검색 켜기 | ✅ 기본 내장 | ⚠️ 「live」 웹 검색 필요 |
| 무료 요금제 (2026-12-23 기준) | 스킬·코드 실행 지원, Cowork는 유료 Pro 이상 | Pro 이상 구독 또는 API 키(프로그램 연결용 열쇠) 필요 | 무료·Go 포함, 가벼운 Luna 모델 (순서대로 열리는 중) |

> 🧭 **Codex 팁** · 학교 관리 기기에서는 허용된 권한 안에서 설치하세요. 웹 검색, 파일 저장, 미리 보기는 각각 사용할 수 있는지 확인해 주세요. [설치 후 확인 방법](INSTALL.md)

설치가 끝나면 AI가 **이 표 중 지금 환경에 맞는 줄**을 골라 한 번에 알려 드려요. 「여기서 영상 돼?」처럼 물어봐도 돼요.
(2026-11-18 공식 문서 기준: [Claude 스킬](https://support.claude.com/en/articles/12512180) · [Claude Code 스킬](https://code.claude.com/docs/en/skills) · [Codex 스킬](https://learn.chatgpt.com/docs/build-skills) · [Codex 승인·보안](https://learn.chatgpt.com/docs/agent-approvals-security))

---

## 🗣 이렇게 말해 보세요

```text
중2 과학 「빛과 파동」 방탈출 만들어 줘. 칠판에 띄워서 반 전체가 풀 거야. 긴장감 있게!
중1 영어 단어 12개로 모둠 게임. 단어: apple 사과, library 도서관, …
과학 과목 소개 영상 만들어 줘. 첫 시간에 틀 거고 멋있게. 중학교 1학년.
이 학습지(PDF)로 퀴즈쇼 만들어 줘. 태블릿으로 각자 할 거야.
학부모 설명회 슬라이드 8장. 따뜻한 느낌으로. 이 사진 느낌 참고해 줘.
더 화려하게 / 글씨가 뒤에서 안 보여 / 아까가 나았어
```

더 많은 예시 → **[docs/prompts.md](docs/prompts.md)**

---

## ⚙️ 어떻게 동작하나요

```mermaid
flowchart LR
  T["👩‍🏫 선생님 말 한 줄"] --> S["교사 스튜디오<br/>준비 카드 · 환경 확인"]
  S --> M{"어느 분야?"}
  M --> G["🎮 게임 도구"]
  M --> D["🖥 슬라이드 도구"]
  M --> V["✨ 영상·화면 도구"]
  G & D & V --> C["내용 파일<br/>(바뀌는 내용만)"]
  C --> F["조립 + 자동 점검"]
  F --> R["✅ HTML 파일 하나<br/>칠판·태블릿에서 바로"]
```

- **게임과 수업 화면** · 미리 시험한 틀에 수업 내용과 디자인을 적용해요.
- **파일 구성** · 게임 틀, 무대 화면, 움직임 효과([anime.js](https://animejs.com)), 효과음, 그림을 HTML 한 파일에 담아요. Google 글꼴을 불러올 수 없으면 기본 글꼴로 열려요.
- **자동 점검** · 교사용 표현 사전과 교실 화면 기준을 두고 구형 크롬 호환성, 외부 자료 호출, 학생 정보 입력란 등을 확인해요.
- **교사 검토** · AI가 만든 초안의 내용과 출처는 수업·공개 전에 선생님이 확인해 주세요.

개발자용 구조 설명(코딩을 아는 분만) → **[docs/how-it-works.md](docs/how-it-works.md)** · 전체 지도 → **[MAP.md](MAP.md)**

---

## 🗺 로드맵

- [x] 게임 3종 × 디자인 9
- [x] 슬라이드 (디자인 3), 과목 소개 영상·수업 시작 화면 (디자인 5)
- [x] 설치 한 줄 + 준비 카드 + 환경 확인
- [x] 📄 가정통신문·공문 (한글 파일(HWPX), 공문 규칙 자동 점검)
- [ ] 🎬 영상 편집 (사진 슬라이드쇼·자르기·자막·세로 숏폼)
- [x] 📊 편집 가능한 PPT 파일 만들기
- [ ] 📊 PPT의 한글 글꼴 깨짐 방지
- [x] 🧰 타이머·번호 뽑기·모둠 나누기·대진표·점수판
- [ ] 🧰 자리 바꾸기
- [ ] 🎮 게임 추가 (보드게임·타워 디펜스·탐험 지도)
- [ ] 🖼 참고 사진·영상 → 새 디자인 자동 만들기

원하는 기능이 있으면 [요청하기](https://github.com/zln02/teacher-studio/issues/new/choose)로 알려 주세요.

---

## ❓ 자주 묻는 질문

<details><summary><b>무료 계정으로도 되나요?</b></summary>

저장한 HTML 파일은 계정 없이 열 수 있어요. 자료를 만드는 데 필요한 기능은 요금제와 관리자 설정에 따라 달라져요. 아래는 2026-12-23 공식 안내 기준이에요.

- **Claude** · 스킬, 플러그인, 코드 실행은 무료 요금제에서도 쓸 수 있어요. Cowork 탭과 Claude Code는 Pro 이상이고, Team·Enterprise에서는 관리자 허용이 필요해요. [스킬 안내](https://support.claude.com/en/articles/12512180) · [플러그인 안내](https://support.claude.com/en/articles/13837440-use-plugins-in-claude-cowork) · [파일 만들기](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- **ChatGPT와 Codex** · 개인 계정은 무료·Go 요금제에서도 Codex 앱을 쓸 수 있었어요. 일반 ChatGPT의 Skills는 Business·Enterprise·Edu에서 관리자가 허용할 때 이용할 수 있었어요. [요금 안내](https://learn.chatgpt.com/docs/pricing)

사용량이 제한된 환경을 고려해 게임과 발표 자료는 미리 준비한 틀에 내용을 넣는 방식으로 만들어요.
</details>

<details><summary><b>인터넷이 안 되는 교실에서도 열리나요?</b></summary>

게임과 수업 도구는 **HTML 파일 하나**로 저장하면 크롬에서 열 수 있어요. 다만 예쁜 한글 글씨체는 보는 기기가 열 때 Google에 접속해 받아 와요. 인터넷이 없으면 기본 글씨체로 열려요. USB나 학교 드라이브에 넣어 두세요.
</details>

<details><summary><b>학생 이름이나 점수가 저장되나요?</b></summary>

게임에는 학생 이름·학번·사진 입력란과 기록 저장 기능을 넣지 않도록 정해 두었어요. 기본 팀 이름은 동물 이름이에요. 실제 학생 정보를 넣기 전에 완성된 파일에 어떤 입력란이 있는지 확인해 주세요.
</details>

<details><summary><b>노래·글씨체·사진을 넣어도 되나요?</b></summary>

수업 중 사용과 학교 밖 공유의 기준은 다를 수 있어요. 자료를 올리기 전에 사용할 권한이 있는지 확인해 주세요. 필요한 경우 출처나 저작권 안내를 결과물에 붙일 수 있어요.
</details>

<details><summary><b>오래된 전자칠판에서도 되나요?</b></summary>

구형 크롬에서 지원하지 않는 기능을 자동으로 점검하고, 화면이 느려지면 가벼운 모드로 전환해요. 수업에 쓸 전자칠판에서 먼저 열어 보세요.
</details>

<details><summary><b>다른 선생님께 나눠 줄 수 있나요?</b></summary>

Claude 앱에서는 「게시」로 링크·QR을, 그 밖에는 HTML 파일을 그대로 보내면 돼요. 받은 선생님도 자기 AI에 올려 고칠 수 있어요.
</details>

---

<a id="responsibility"></a>

## ⚖️ 할 수 없는 것 · 책임은 선생님께

- **학생 개인정보**: 이름·학번·사진·성적을 넣는 칸을 만들거나 저장하지 않아요. 학생 이름·성적·상담 내용은 채팅에 붙여 넣지 말고 가명으로 바꿔 주세요.
- **학생이 AI를 직접 쓰는 흐름은 만들지 않아요.** Claude는 만 18세 이상만 쓸 수 있어요 ([연령 기준](https://support.claude.com/en/articles/13117299-minimum-age-requirement-access-restriction)).
- **실제 방송·캐릭터·브랜드는 흉내 내지 않아요.** 비슷한 분위기의 오리지널로 만들어요.
- **남의 그림·글·음악이 든 자료**는 공개 링크로 올리기 전에 한 번 확인해 주세요.
- **평가·생기부 문구**는 AI가 확정하지 않아요. 선생님이 직접 검토·확정해 주세요.
- **확인하지 못한 사실은 지어내지 않아요.** 통계·인용·법 조문 같은 사실은 빼고 마지막 안내에 알려요. 선생님만 아는 값(날짜·장소·비용)은 그럴듯한 예시로 채우고, 파일에 한 줄 표시한 뒤 마지막 안내에 「바꿔 넣을 곳」으로 모두 적어 드려요. 손으로 쓰는 회신서·신청서 칸만 빈칸이에요.

**법률 문제는 ⚖️ 법률 안내에 물어보세요.** 그때그때 공식 출처(국가법령정보센터 등)에서 최신 법을 찾아 근거 링크와 함께 알려 드려요. 법률 자문이 아니며 최종 판단과 책임은 선생님께 있어요.

**그 밖에**: 어디서든 [Agent Skills](https://agentskills.io) 표준(AI 도구들이 함께 쓰는 스킬 규격, SKILL.md)으로 동작해요 — Claude·Codex 등 같은 폴더.

## 🤝 함께 만들기

- 💡 [기능 요청](https://github.com/zln02/teacher-studio/issues/new?template=request.yml) — 선생님 말로 적어 주세요
- 🐞 [안 되는 부분 알리기](https://github.com/zln02/teacher-studio/issues/new?template=bug.yml) — 캡처 한 장이면 충분해요
- 🛠 개발 참여: [docs/how-it-works.md](docs/how-it-works.md) · [CHANGELOG](CHANGELOG.md)

## 👤 만든 사람

박진영 ([zln02](https://github.com/zln02))

이 이름과 배너는 원작자 허락 없이 원본처럼 쓸 수 없어요 (Apache-2.0 제6조 — 상표 사용권은 주지 않아요).

<details>
<summary>프로젝트 배너</summary>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
  <img src="docs/assets/banner-light.svg" alt="교사 스튜디오 · 수업 자료 만들기" width="100%">
</picture>

</details>

## 📜 라이선스·고마운 분들

- 코드: [Apache-2.0](LICENSE) · 제3자 고지: [NOTICE](NOTICE)
- [anime.js](https://github.com/juliangarnier/anime) (MIT) · [Kenney](https://kenney.nl) 그림·소리 (CC0) · 글씨체: Google Fonts (OFL, 열 때 불러옴)

<div align="center"><sub>Anthropic·OpenAI와 제휴하지 않은 비공식 오픈소스 프로젝트예요.<br>대한민국 선생님들을 위해 · Made with Claude</sub></div>
