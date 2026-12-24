# When the user names a programming language (C++, Python, C#, Arduino, Scratch ...)

Our finished parts and checkers make **web pages (HTML, JavaScript)**, because a page opens on any board, tablet or phone with nothing to install. Another language is the user's choice, not a mistake: make it, and be honest about what changes.

## Choose with them (one line, with the reason)
| Wants | Language | Needs on the computer | Say |
|---|---|---|---|
| to show or hand out in class | HTML · JavaScript | nothing | 「어디서나 바로 열려요.」 |
| to teach coding, handle tables | Python 3 (`tkinter` for windows: no extra install) | Python | 「글이 짧아서 읽기 쉬워요.」 |
| a fast game, 정보 올림피아드, a robot board | C++17 | a compiler: Windows MSYS2 or Visual Studio Build Tools, macOS `xcode-select --install`, Linux `g++` | 「빠르지만 실행 파일로 바꾸는 단계가 하나 더 있어요.」 |
| C++ that opens in a browser | C++ -> WebAssembly (`clang --target=wasm32` or Emscripten) | clang + lld | 「C++로 짜고 크롬에서 열어요.」 |
| a 3D game world | C# · Unity | Unity Hub (several GB) | 「설치가 크고 오래 걸려요.」 |
| lights, sensors | Arduino C++ | Arduino IDE and the board | 「전선 연결은 그림을 보고 사람이 해요.」 |
| blocks for young pupils | Scratch · Entry | a browser | give the block order as a numbered list; do not claim a project file you did not make |
Not said -> HTML. 「C++로」 for something to hand out to a class -> offer the web version too, in one line.

## Make it (every language)
1. Smallest version that runs first, then one feature at a time. One file while it fits (about 300 lines).
2. Put what a teacher changes at the top with a Korean comment: speed, count, words, colours.
3. **Run it before you hand it over**: compile with warnings on (`g++ -std=c++17 -Wall -Wextra -O2`), run it, feed it an input. No compiler here -> say 「실행해 보지는 못했어요」.
4. Give: the file, one line on how to run it on THEIR computer, which line changes what, 2 tweaks.
5. School PC cannot install -> say so and give the web version. Never suggest switching off protection for an unsigned program.
Privacy, sources and the closing menu are the same as for every result. Model: Python, small JS -> medium; C++, Unity, several files -> start medium, move up after two failed fixes (`coach.py --failed 2`).
