def line(dan, number): 
    """
    한 줄의 테이블을 반환한다.
    dan: 단
    number: 숫자
    returns: 한 줄의 테이블
    example:
    >>> line(2, 1)
    (2, 1, 2)
    """
    return (dan, number, dan * number)


def table(dan):
    """
    한 테이블을 반환한다.
    dan: 단
    returns: 한 테이블
    example:
    >>> table(2)
    [(2, 1, 2), (2, 2, 4), (2, 3, 6), (2, 4, 8), (2, 5, 10), (2, 6, 12), (2, 7, 14), (2, 8, 16), (2, 9, 18)]
    """
    rows = []
    for number in range(1, 10):
        rows.append(line(dan, number))
    return rows


def tables(start, end):
    """
    모든 테이블을 반환한다.
    start: 시작 단
    end: 끝 단
    returns: 모든 테이블
    example:
    >>> tables(2, 3)
    [[(2, 1, 2), (2, 2, 4)], [(3, 1, 3), (3, 2, 6)]]
    """
    if start > end:
        raise ValueError("start가 end보다 큽니다.")
    result = []
    for dan in range(start, end + 1):
        result.append(table(dan))
    return result
