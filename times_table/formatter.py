def vertical(tables):
    """
    vertical 방식으로 테이블을 출력한다.
    tables: 테이블 목록
    returns: 출력 문자열
    """
    blocks = [] # 모든 테이블을 순회하며 각 테이블의 모든 줄을 추가
    for table in tables:
        lines = [] # 각 테이블의 모든 줄을 추가
        for dan, number, product in table: # 각 테이블의 모든 줄을 추가
            lines.append(f"{dan} x {number} = {product:2}")
        blocks.append("\n".join(lines)) # 각 테이블의 모든 줄을 추가
    return "\n\n".join(blocks) # 모든 테이블의 모든 줄을 추가


def horizontal(tables):
    """
    horizontal 방식으로 테이블을 출력한다.
    tables: 테이블 목록
    returns: 출력 문자열
    """
    lines = []
    row_count = len(tables[0]) # 첫 번째 테이블의 행 수
    for index in range(row_count): # 모든 행을 순회하며 각 행의 모든 셀을 추가
        cells = []
        for table in tables: # 모든 테이블을 순회하며 각 테이블의 모든 셀을 추가
            dan, number, product = table[index] # 각 테이블의 모든 셀을 추가
            cells.append(f"{dan} x {number} = {product:2}") # 각 테이블의 모든 셀을 추가
        lines.append("   ".join(cells)) # 각 테이블의 모든 셀을 추가
    return "\n".join(lines) # 모든 테이블의 모든 셀을 추가
