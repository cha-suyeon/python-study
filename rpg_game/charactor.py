class Charactor:
    def __init__(self, name: str, health_point: int, attack_power: int):
        self.name = name
        self.health_point = health_point
        self.attack_power = attack_power

    def attack(self, target: Charactor):
        """
        내가 상대방을 공격하는 메서드

        target: 공격 받는 캐릭터 객체
        self.attack_power: 자신의 공격력
        """
        
        print(f"\n{self.name}이(가) {target.name}을 공격한다!!!")
        target.take_damage(self.attack_power)

        if target.health_point < self.attack_power:
            print(f"===={target.name}의죽음 위기...====")

    def take_damage(self, damage: int):
        """
        내가 공격 받아서 내 체력이 감소하는 메서드
        
        self: 공격 받는 캐릭터 객체
        damage: 전달 받은 공격력
        """
        self.health_point = max(0, self.health_point - damage)
        print(f"\n{self.name}이(가) {damage}의 피해를 받았다!!!")
        print(f"{self.name}의 남은 체력: {self.health_point}...")

        if self.health_point < damage:
            print(f"===={self.name}의 죽음 위기...====") 

    def is_alive(self) -> bool:
        """
        캐릭터가 살아 있는지 확인하는 메서드
        """
        if self.health_point > 0:
            return True

    def show_status(self):
        print(f"\n{self.name} | HP: {self.health_point}")
