# times_table

구구단은 계산과 배치를 파일로 나눈다. 계산 파일은 숫자 묶음만 돌려주고, 배치 파일은 그 묶음을 문자열로 바꾼다. 화면 출력은 `main.py`에서만 한다.

| 파일 | 역할 |
|---|---|
| `times_table.py` | `line`, `table`, `tables`. `(단, 수, 곱)` 목록을 만든다. `start`가 `end`보다 크면 `ValueError`를 낸다. |
| `formatter.py` | `vertical`, `horizontal`. 받은 목록을 세로 또는 가로 문자열로 바꾼다. |
| `main.py` | `--start`, `--end`, `--layout`을 읽고 두 모듈을 이은 뒤 `print`한다. |
| `test_times_table.py` | 곱셈 결과가 `(2, 3, 6)` 같은 숫자인지 확인한다. |
| `test_formatter.py` | 그 숫자가 기대한 문자열이 되는지 확인한다. |

`--start`와 `--end`를 생략하면 2단부터 9단까지다. `--layout`의 기본값은 `horizontal`이다.

```bash
python3 main.py --start 2 --end 3 --layout vertical
python3 main.py --start 2 --end 3
```
