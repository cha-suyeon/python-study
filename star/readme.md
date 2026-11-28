# Review

## 1. 이름 규칙

- 클래스 이름에 대문자가 오는 규칙은 PEP 8 이름 규칙의 한 부분이다.
- 종류마다 쓰는 문자가 다르며, 이름만 봐도 클래스인지, 함수인지, 변수인지 구분할 수 있도록 한다.

| 종류 | 표기 | 이 프로젝트 예 |
|---|---|---|
| 클래스 | 단어마다 첫 글자를 대문자 | `Calculator`, `StarPrinter` |
| 함수, 메서드 | 소문자, 단어는 `_`로 연결 | `add`, `right_triangle` |
| 변수 | 소문자, 단어는 `_`로 연결 | `num1`, `printer`, `lines` |
| 파일 | 소문자 | `calculator.py`, `printer.py` |

- `StarPrinter`는 클래스 이름이고, `printer = StarPrinter()`의 `printer`는 그 클래스로 만든 변수이다.

## 2. 클래스와 메서드

- 클래스 안에 들어 있는 함수를 메서드라고 부른다.
- `right_triangle`는 `StarPrinter`가 할 수 있는 동작 중 하나이다.
- `self`는 그 메서드를 호출한 객체 자신이다.
- `printer.right_triangle(4)`라고 부르면, 파이썬이 `printer`를 `self` 자리에 넣어 준다.
- `__init__`은 객체를 만들 때 한 번 실행되는 메서드이다.

## 3. 생성자

- `if __name__ == "__main__":` 생성자는 이 파일을 직접 실행할 때만 돌아간다.

## 4. ArgumentParser

- `ArgumentParser`는 클래스라서 단어마다 첫 글자가 대문자이다.
- `add_argument`와 `parse_args`는 메서드라서 소문자와 `_`로 이어져 있다.
- `argparse.ArgumentParser(...)`로 파서를 하나 만든다.

```
python3 main.py -h
```

이 명령어로 description과 각 인자의 help가 함께 출력된다.

### 4.1 add_argument

- 받을 값 하나를 등록하는 메서드이다.
- `default`를 쓰면 넣어둔 값이 들어가고 쓰지 않으면 생략됨
- 이름 앞에 `-`를 붙이면 선택 인자가 됨

| 매개변수 | 하는 일 |
|---|---|
| `default` | 값을 생략했을 때 넣을 값 |
| `choices` | 허용할 값 목록. 예를 들면 `choices=["triangle", "diamond"]` |
| `required` | 선택 인자인데도 꼭 받게 할지 |
| `nargs` | 값 개수. `"+"`면 1개 이상 |
| `dest` | `args`에 저장될 속성 이름. 생략하면 인자 이름을 그대로 씀 |

## 4.2 parse_args

- 등록만 해 두면 아직 값을 읽지 않게 된다.
- `args = parser.parse_args()`가 실제로 명령줄을 읽어서 객체 하나에 담는다.

| 정리하면 `ArgumentParser`가 파서를 만들고, `add_argument`가 이름과 변환 규칙을 등록하고, `parse_args`가 실행 입력을 읽는다. 도형을 그리는 일은 그 다음에 `args.n`을 `StarPrinter`에 넘기면서 시작된다.