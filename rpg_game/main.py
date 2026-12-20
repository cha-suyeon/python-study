from charactor import Charactor


def create_charactor() -> Charactor:
    name = input("이름: ").strip()
    health_point = int(input("체력: "))
    attack_power = int(input("공격력: "))

    return Charactor(name, health_point, attack_power)

print("\n====플레이어 생성====")
player = create_charactor()

print("\n====몬스터 생성====")
monster = create_charactor()


if __name__ == "__main__":
    while player.is_alive() and monster.is_alive():
        print("\n====공격 시작!====")

        player.attack(monster)

        if not monster.is_alive():
            monster.show_status()
            break

        monster.attack(player)

        player.show_status()
        monster.show_status()
        
    print("\n====게임 종료====")
