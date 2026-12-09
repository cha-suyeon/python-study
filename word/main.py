from word_analyzer import *

def main():
    sentence = input("문장을 입력하세요: ")

    result = analyze_text(sentence)

    print("전체 단어 수: {result['total']}")
    print("고유 단어 수: {result['unique']}")
    print("==== 등장 횟수 ====")

    for word, count in result['counts'].items():
        print(f"{word}: {count}")

    print(f"가장 많이 등장한 단어: {result['most_frequent']}")

if __name__ == "__main__":
    main()


