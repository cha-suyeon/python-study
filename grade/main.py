from math_funcs import sum_func, max_func, min_func


def main():
    scores = []
    with open("grade.txt", "r", encoding="utf-8") as f:
        for num in f:
            number = num.strip()
            scores.append(int(number))

    print("==== 성적 분석 결과====")
    print(f"학생 점수표: {scores}")
    print(f"학생 수: {len(scores)}")
    print(f"총점: {sum_func(scores)}")
    print(f"최고 점수: {max_func(scores)}")
    print(f"최저 점수: {min_func(scores)}")
    print(f"오름차순: {sorted(scores)}")
    print(f"내림차순: {sorted(scores, reverse=True)}")
          

if __name__ == "__main__":
      main()
