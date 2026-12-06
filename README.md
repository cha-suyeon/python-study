# python-study

파이썬 연습 저장소다. 예제마다 폴더가 나뉘어 있고, 화면 출력은 각 폴더의 `main.py`에서만 한다.

| 폴더 | 내용 |
|---|---|
| `calculator` | 사칙연산 클래스 |
| `star` | 별 찍기 도형 클래스 |
| `times_table` | 구구단 계산과 문자열 배치 |

## 파이썬 버전

**Python 3.11** 을 쓴다. 버전은 `environment.yml`의 `python=3.11`에 고정되어 있다.

실행 코드는 표준 라이브러리만 사용한다. 테스트에는 `pytest`가 필요하며, 목록은 `requirements.txt`에 있다.

## conda로 환경 만들기

[Miniforge](https://github.com/conda-forge/miniforge) 또는 Miniconda가 설치되어 있어야 한다. 이 저장소의 채널은 `conda-forge`다.

저장소 루트에서:

```bash
conda env create -f environment.yml
conda activate python-study
```

이미 환경이 있을 때 의존성만 다시 맞추려면:

```bash
conda env update -f environment.yml --prune
conda activate python-study
```

환경을 지울 때:

```bash
conda env remove -n python-study
```

`conda activate`가 명령으로 인식되지 않으면, 셸 초기화를 한 번 실행한 뒤 터미널을 다시 연다.

```bash
conda init zsh
```

## pip만 쓸 때

conda를 쓰지 않는 경우에도 같은 의존성을 설치할 수 있다. Python 3.11이 `python3.11`로 잡혀 있어야 한다.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 실행

환경이 활성화된 상태에서, 저장소 루트에서 실행한다.

```bash
python calculator/main.py 20 50
python star/main.py 4
python times_table/main.py --start 2 --end 3 --layout vertical
```

각 프로그램의 인자는 `python <폴더>/main.py -h`로 본다. 별 찍기와 구구단 설명은 `star/readme.md`, `times_table/README.md`에 있다.

## 테스트

```bash
python -m pytest
```

## Git

`.gitignore`는 GitHub의 Python용 템플릿이다. 바이트코드, 가상환경, 테스트 캐시를 커밋에서 뺀다.

커밋 메시지 형식은 `.gitmessage`에 있다. 이 저장소에서 그 템플릿을 쓰려면 한 번만 설정한다.

```bash
git config commit.template .gitmessage
```

이 설정은 이 저장소의 `.git/config`에만 기록된다. 이후 `git commit`을 메시지 없이 실행하면 템플릿이 편집기에 열린다. 기존 커밋과 같이 `feat: 구구단을 계산과 배치 모듈로 나눈다` 형식을 쓴다.
