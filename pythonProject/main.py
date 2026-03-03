class Hero:

    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength

    def greet(self):
        print(f"Привет, я {self.name}, мой уровень {self.level}")

    def attack(self):
        print(f"{self.name} наносит удар!")
        self.strength -= 1

    def rest(self):
        print(f"{self.name} отдыхает…")
        self.health += 1

    def info(self):
        print(f"Имя: {self.name} | Уровень: {self.level} | Здоровье: {self.health} | Сила: {self.strength}")


hero1 = Hero("Kirito", 5, 100, 10)
hero2 = Hero("Asuna", 4, 90, 8)

hero1.greet()
hero1.info()

hero1.attack()
hero1.rest()

hero1.info()

print("-----------")

hero2.greet()
hero2.info()

hero2.attack()
hero2.rest()

hero2.info()