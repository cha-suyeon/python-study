"""텍스트의 단어를 분석하는 함수들을 담은 모듈입니다."""
def get_words(sentence):
    """문장을 입력 받아서 소문자 변환 뒤 공백 기준으로 분리"""

    return sentence.lower().split()

def counts_words(words):
    """단어 리스트를 받아서 등장 횟수를 딕셔너리로 반환"""
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    return word_counts


def get_most_frequent_word(word_counts):
    """단어 빈도 딕셔너리에서 가장 많이 등장한 단어를 반환함"""
    most_frequent_word = ""
    max_count = 0
    for word, count in word_counts.items():
        if count > max_count:
            max_count = count
            most_frequent_word = word

    return most_frequent_word

def analyze_text(sentence):
    """전체 분석 과정을 실행 후 결과 데이터를 딕셔너리로 반환"""
    words = get_words(sentence)
    total_words = len(words)        # 전체 단어수
    unique_words = len(set(words))  # 고유 단어수
    word_counts = counts_words(words)
    most_frequent = get_most_frequent_word(word_counts)

    return {
            "total": total_words,
            "unique": unique_words,
            "counts": word_counts,
            "most_frequent": most_frequent
    }
