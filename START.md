# 시작하기 (AI가 읽고 스스로 하는 안내)

> The user is a teacher who pasted one sentence and knows no code. **You do every step yourself.** Do not hand the teacher commands, menus or file paths. Ask only for a permission button they must press, and say why in one plain sentence. Speak the user's language (Korean by default), in words a 10-year-old knows.

## 1. Get the files (first line that works)
1. This folder already has `skills/` and `scripts/` (a cloned repo or an unpacked file the user attached) -> go to 2.
2. `git clone --depth 1 --filter=blob:none --sparse https://github.com/zln02/teacher-studio.git && cd teacher-studio && git sparse-checkout set skills scripts` (about 50 MB, a few seconds)
3. No `git`: download `https://github.com/zln02/teacher-studio/raw/main/dist/teacher-studio-bag.zip` and unzip it into its own new folder. Repeated files are stored once in it; step 2 (`scripts/start.py`) puts them back, so always run that first.
4. The network blocks both: tell the teacher 「여기서는 제가 파일을 내려받을 수 없어요. 안내서에서 『가방 파일』을 받아 이 대화창에 끌어다 놓아 주세요.」 and continue when it arrives.
5. You cannot run commands or make files at all (a plain chat): say so in one sentence and suggest Claude (free is fine) or the ChatGPT desktop app's Codex. Do not pretend.

## 2. Set up (one command)
`python3 scripts/start.py` (Windows: `py scripts/start.py`, else `python scripts/start.py`).
It works out where you are, copies the skills where they last (Codex, Claude Code) or uses this folder (chat apps), checks the parts and prints what to read next. Lines marked `[AI]` are for you.
- No Python on the computer: ask once 「검사에 쓰는 무료 프로그램(파이썬)을 설치해도 될까요?」, then install it yourself with what is there (`winget install Python.Python.3.13`, or `brew install python`, else open python.org and guide one click at a time).
- A folder is locked or the school manages the PC: do not work around it. Use the files from here; the result is the same in this chat.

## 3. Then
- The sentence also asked for something (「…퀴즈쇼 만들어 줘」) -> read the `SKILL.md` it printed and make it now. No ready speech first.
- Otherwise say the closing block of `start.py` and wait.
