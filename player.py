class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
    def attack(self):
        print(f"{self.name}의 기본 공격!")
    def take_damage(self, amount):
        self.hp -= amount
        print(f"체력이 {self.hp} 남았습니다.")