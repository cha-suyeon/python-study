# WIP

작성 날짜: 2026-12-06

## 오늘 한 일

- 구구단을 계산과 화면 배치로 나눠 `times_table`에 만들었음
- Python 3.11 환경과 커밋 메시지 템플릿을 저장소에 남김
- Vim으로 파일을 열고 저장하는 흐름을 익히고, `git commit` 편집기를 Vim으로 변경함

## 구구단

계산은 숫자만 만들고, 문자열로 바꾸는 일은 배치가 맡음. 화면 출력은 `main.py`에서만 함.

| 파일 | 하는 일 |
|---|---|
| `times_table.py` | `line`, `table`, `tables`. `(단, 수, 곱)` 목록을 만든다. `start`가 `end`보다 크면 `ValueError`. |
| `formatter.py` | `vertical`, `horizontal`. 목록을 세로 또는 가로 문자열로 바꾼다. |
| `main.py` | `--start`, `--end`, `--layout`을 읽고 두 모듈을 이은 뒤 `print`한다. |

`--start`와 `--end`를 생략하면 2단부터 9단까지로 구성됨. `--layout` 기본값은 `horizontal`임.

```bash
python times_table/main.py --start 2 --end 3 --layout vertical
python times_table/main.py --start 2 --end 3
```

테스트는 곱셈 결과가 `(2, 3, 6)` 같은 숫자인지는 `test_times_table.py`, 그 숫자가 기대한 문자열인지는 `test_formatter.py`가 본다.

```bash
python -m pytest
```

## 파이썬 환경

- 실행 코드는 표준 라이브러리만 씀.
- 테스트에만 `pytest`가 필요하고, 목록은 `requirements.txt`에 있음
- 버전은 `environment.yml`의 `python=3.11`로 고정함.
- 채널은 `conda-forge`임.

```bash
conda env create -f environment.yml
conda activate python-study
```

`conda activate`가 명령으로 안 잡히면 `conda init zsh`를 한 번 실행하고 터미널을 다시 연다.

커밋 메시지는 `.gitmessage` 형식을 따른다.

- 제목은 `타입: 설명`이고, 타입은 `feat`, `fix`, `docs`, `test`, `refactor`, `chore` 중에서 고른다.
- 이 저장소에서 템플릿을 쓰려면 한 번만 설정한다.

```
# <타입>: <제목>
#
# 제목은 50자 안팎으로, 무엇을 했는지 명령형으로 쓴다.
# 예: feat: 구구단 가로 배치를 추가한다
#
# 타입
#   feat      새 기능
#   fix       버그 수정
#   docs      문서만 변경
#   test      테스트 추가 또는 수정
#   refactor  동작은 유지하고 구조만 변경
#   chore     환경, 설정, 기타 정리
#
# 본문이 필요하면 제목 아래 한 줄을 비우고 적는다.
# - 왜 바꿨는지
# - 같이 확인할 점
```

```bash
git config commit.template .gitmessage
```

오늘 커밋은 `chore: 개발 환경 설정과 커밋 템플릿을 추가함`이다. README, `environment.yml`, `requirements.txt`, `.gitmessage`, `.gitignore`가 들어갔다.

## Vim에서 익힌 것
Homebrew Vim 9.2가 `/opt/homebrew/bin/vim`에 있다. 연습은 `vimtutor`로 한다.

글자는 `i`를 누른 뒤에 들어간다. 이동과 저장은 `Esc`로 명령 상태에 나온 다음 한다.

| 할 일 | 키 |
|---|---|
| 입력 시작 | `i` |
| 명령 상태로 돌아가기 | `Esc` |
| 커서 이동 | `h` `j` `k` `l` |
| 파일 맨 앞 / 맨 끝 | `gg` / `G` |
| 한 줄 지우기 | `dd` |
| 실행 취소 | `u` |
| 저장 | `:w` |
| 저장하고 종료 | `:wq` |
| 저장하지 않고 종료 | `:q!` |

`git commit`이 Emacs를 열어 메시지 없이 끝난 뒤에는 편집기를 Vim으로 바꿨다.

```bash
export GIT_EDITOR=vim
```

이후 `git commit`은 Vim에서 `.gitmessage`를 연다. 제목을 적고 `:wq`로 저장하면 커밋된다. 빈 메시지 그대로 닫으면 커밋은 취소된다.

이 파일을 다시 열 때:
```bash
vim WIP.md
```

## 다음에 볼 것
- `vimtutor`를 끝까지 하고, 새로 쓴 키를 위 표에 추가한다.
- `GIT_EDITOR=vim`을 `~/.zshrc`에 넣어 터미널을 다시 열어도 유지되게 한다.
- `conda activate python-study` 후 `python -m pytest`로 구구단 테스트를 다시 실행한다.

