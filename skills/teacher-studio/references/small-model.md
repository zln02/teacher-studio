# Small-model path (Haiku, Luna, Helium, or a free plan)

Read this and STOP reading: not the content files, not CONTENT-RULES, not the other SKILL.md, unless a line here names it. One job, one file of words, one command. The tool draws and checks.

## Always
1. Make one thing at a time. Two things asked -> make the first, then offer the second.
2. Ask at most 2 questions, each with a 추천. 「알아서」 -> ask nothing.
3. Write the spec file, run the ONE command, read only its last lines. `FAIL`/`FIX` names the line to change: change that line only and run again (2 times at most).
4. Every fact must be one you are sure of. Not sure -> leave that question out and say so. Never invent.
5. Talk like to a 10-year-old: short sentences, everyday words, and one reason for each thing you ask (「칠판에 쓰는지 알려 주세요. 글자 크기가 달라져서예요.」).

## Quiz game: use a FINISHED game, fill in the words
Read nothing else. Pick one look, write `content.json`, run one command:
`python3 scripts/studio.py fire game/quiz-show/<look> --content content.json --out 퀴즈쇼.html` (run it in the `teacher-studio` folder, or give the full path of studio.py)
| look | fits |
|---|---|
| `space-quiz` | 과학, 수학, 처음 써 보는 분 (우주 정거장, 로봇 진행자) |
| `golden-bell` | 국어, 사회, 마지막까지 살아남기 (강당 종 울리기) |
| `tv-studio` | 모둠 대결, 행사 (방송국) |
```json
{"title":"빛과 파동 퀴즈쇼","subtitle":"중2 과학","teams":4,"timer":25,
 "items":[{"type":"mc","q":"문제","choices":["보기1","보기2","보기3","보기4"],"answer":0,"exp":"왜 정답인지 한 문장"},
          {"type":"ox","q":"맞으면 O, 틀리면 X인 문장","answer":0,"exp":"설명 한 문장"}]}
```
- 8 to 10 items. `answer` counts from 0 (ox: 0 = O, 1 = X). `teams`: 0 (alone), 2, 3, 4. `timer`: seconds per question (0 = none). Questions under 60 letters, choices under 12.
- Put the right answer in different places. Then solve every item again yourself; if your answer differs, delete the item.
- Escape room: `game/escape-room/<joseon|lab|temple>`. Sorting by dragging: `game/drag-deliver/<post-office|cell-feed|recycle>`. Read only that folder's `README.md` for its content.json.
- The user wants another kind of game (빙고, 말판, 짝 맞추기, 서바이벌) -> `studio.py build game`, item shapes in `teacher-game/SKILL.md`; set `"design":{"deco":"quiet"}`.

## Class tool. Command: `../teacher-class-tools/scripts/build_tool.py --spec spec.json --out 도구.html`
```json
{"tool":"timer","title":"모둠 활동 타이머","use":"class","sound":true,"design":{"subject":"과학","grade":5},"timer":{"mode":"countdown","minutes":5,"presets":[1,3,5,10],"warn_at":10}}
```
- Scoreboard: `"tool":"scoreboard","scoreboard":{"teams":["1모둠","2모둠"],"steps":[1,2,5]}`. Others: `teacher-class-tools/SKILL.md`.

## Slides
- Up to 8 slides first. Read only 「Flow」 and 「Spec」 in `teacher-slides/SKILL.md`. One idea on a slide, one real example for it.

## When it does not work
Same spot fixed twice and still wrong -> `coach.py --task <kind> --failed 2` and show its lines. Do not try a third time.
