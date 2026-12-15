# 1. 학생 관리 시스템

학생의 이름, 나이, 점수를 관리하고 점수에 따라 등급을 출력하는 `Student` 클래스

## 파일 구조

```
student_management/
├── student.py   # Student 클래스 정의
└── main.py      # 객체 생성 및 실행
```

## 실행

```bash
python main.py
```

```txt
이름: Kim, 나이: 20, 점수: 90, 등급: A
이름: Lee, 나이: 22, 점수: 75, 등급: C
이름: Park, 나이: 21, 점수: 60, 등급: D
```

## 등급 기준

| 점수 | 등급 |
|---|---|
| 90 이상 | A |
| 80 이상 90 미만 | B |
| 70 이상 80 미만 | C |
| 60 이상 70 미만 | D |
| 60 미만 | F |

---

## 배운 개념

### 클래스와 객체

- **클래스**는 설계도, **객체**는 설계도로 만든 실제 물건
- `Student`는 클래스, `Student("Kim", 20, 90)`으로 만든 `student1`은 객체
- 객체마다 값이 따로 저장된다

### `__init__`과 `self`

```python
class Student:
    def __init__(self, name, age, score):
        self.name = name
        self.age = age
        self.score = score
```

- `__init__`: 객체를 만들 때 자동으로 실행되는 함수. 처음 가질 값(속성)을 설정한다
- `self`: 지금 이 객체 자신
- `self.name = name`에서 왼쪽은 객체에 저장되는 속성, 오른쪽은 매개변수
- 메서드의 첫 번째 매개변수는 항상 `self`

### 속성과 메서드

| 구분 | 의미 | 쓰는 법 |
|---|---|---|
| 속성 | 객체가 가진 값 | `self.name` (괄호 없음) |
| 메서드 | 객체가 하는 동작 | `self.get_grade()` (괄호 있음) |

### return

- `return 값`: 함수를 끝내고 값을 돌려준다
- `return`을 만나면 그 아래 코드는 실행되지 않는다
- `get_grade()`는 등급 문자열을 **돌려주고**, 출력은 `show_info()`가 맡는다

### 타입 힌트

```python
def __init__(self, name: str, age: int, score: int) -> None:
def get_grade(self) -> str:
```

- `이름: 타입` → 매개변수 타입
- `-> 타입` → 반환값 타입. 돌려주는 값이 없으면 `-> None`
- 기본값과 함께 쓸 때는 타입 먼저: `score: int = 0`
- **강제가 아니라 표시**. 틀린 타입을 넣어도 에러가 나지 않는다

| 타입 | 예시 |
|---|---|
| `str` | `"Kim"` |
| `int` | `20` |
| `float` | `85.5` |
| `bool` | `True` |
| `list[int]` | `[90, 80]` |
| `dict[str, int]` | `{"Kim": 90}` |

### @property와 setter

값을 넣을 때 검사하고 싶지만, `s.score = 값`이라는 사용 방식은 그대로 두고 싶을 때 쓴다.

```python
@property
def score(self) -> int:              # 읽을 때: s.score
    return self._score

@score.setter
def score(self, value: int) -> None: # 넣을 때: s.score = 80
    if not 0 <= value <= 100:
        raise ValueError("점수는 0부터 100 사이여야 합니다.")
    self._score = value
```

- `@property` = **getter**, 값을 읽을 때 실행
- `@score.setter` = **setter**, 값을 넣을 때 실행
- 두 함수의 이름은 반드시 같아야 한다 (`score`)
- `@property`가 먼저 있어야 `@score.setter`를 쓸 수 있다
- setter는 **검사하고 저장만** 한다. 등급 계산은 `get_grade()`로 분리
- setter의 `return` 값은 받을 곳이 없어서 버려진다

**`_score`의 밑줄**

- 비유: `_score`는 금고, `score`는 창구 직원. 바깥에서는 창구로만 주고받는다
- 이름을 `score`로 똑같이 하면 setter가 자기 자신을 계속 불러 무한 반복된다
- 밑줄 `_`은 "내부용이니 건드리지 마세요"라는 **약속**. 잠금장치는 아니다

### 모듈화

- `student.py`에는 클래스만, `main.py`에는 실행 코드만
- `from student import Student`로 다른 파일의 클래스를 가져온다
- `if __name__ == "__main__":` → 이 파일을 직접 실행할 때만 아래 코드가 실행된다

---

## 겪은 오류

### `<bound method Student.get_grade of <student.Student object at 0x...>>`

- 원인: `self.get_grade`처럼 **괄호를 빠뜨림**
- 해결: `self.get_grade()`
- 괄호가 없으면 메서드를 실행하지 않고 메서드 자체를 가리킨다

### setter와 get_grade를 섞은 경우

- `@score.setter` 아래 함수 이름을 `get_grade`로 쓰면 안 된다
- setter 안에서 `return "A"`를 하면 저장 코드까지 가지 못한다

---

## Git 메모

- 폴더 안 파일이 전부 새 파일이면 `git status`가 폴더 하나로 묶어 보여 준다
  - `git status -u`로 파일까지 펼쳐 볼 수 있다
  - 그래도 `git add student.py`처럼 파일 하나씩 올릴 수 있다
- `__pycache__`는 자동 생성되는 캐시 → 저장소 맨 위 `.gitignore`에 `__pycache__/` 추가
- `git commit -m "제목" -m "본문"` → `-m` 두 번이면 제목과 본문으로 나뉜다

| 접두어 | 뜻 |
|---|---|
| `feat` | 새 기능 |
| `fix` | 버그 수정 |
| `refactor` | 동작은 같고 구조만 개선 |
| `docs` | 문서 |
| `chore` | 설정 등 잡일 |
