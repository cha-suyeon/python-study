from times_table import line, table, tables


def test_line():
    assert line(2, 3) == (2, 3, 6)


def test_table():
    result = table(2)
    assert len(result) == 9
    assert result[0] == (2, 1, 2)
    assert result[-1] == (2, 9, 18)


def test_tables():
    result = tables(2, 3)
    assert len(result) == 2
    assert result[0][0] == (2, 1, 2)
    assert result[1][0] == (3, 1, 3)


def test_tables_start_greater_than_end():
    raised = False
    try:
        tables(5, 2)
    except ValueError:
        raised = True
    assert raised
