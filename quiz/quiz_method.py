import random


def play_updown(number):
    count = 0
    
    while True:
        user_input = input("숫자를 입력하세요(종료 원하면 q): ").strip()
        
        if user_input.lower() == "q":
            print("게임 중단함.")
            return count
                  
        try:
            num = int(user_input)
        except ValueError:
            print("숫자 또는 q만 입력하세요.")
            continue

        count += 1    
        if num == number:
            print("정답!")
            break
        elif num > number:
            print("Down")
        else:
            print("Up")
    
    return count
