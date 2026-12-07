import random
from quiz_method import play_updown


def main():
    print("게임 시작!")
    answer = random.randint(1, 100)
    counts = play_updown(answer)
    print(f"시도 횟수: {counts}")
    

if __name__ == "__main__":
    main()
