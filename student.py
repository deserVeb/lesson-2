class Student:
    def __init__(self, name):
        self.name = name
        self.money = 100
        self.knowledge = 50
        self.energy = 100
        self.day = 1

    def study(self):
        if self.energy >= 20:
            self.knowledge += 10
            self.energy -= 20
            print(f"{self.name} навчається 📚 (+10 знань)")
        else:
            print(f"{self.name} занадто втомлений для навчання 😴")

    def work(self):
        self.money += 50
        self.energy -= 30
        print(f"{self.name} працює 💼 (+50 грошей)")

    def rest(self):
        self.energy += 40
        self.money -= 10
        print(f"{self.name} відпочиває 🛌 (-10 грошей)")

    def status(self):
        print(
            f"День {self.day} | "
            f"Гроші: {self.money} | "
            f"Знання: {self.knowledge} | "
            f"Енергія: {self.energy}"
        )

    def live_day(self):
        print("\n----------------------")
        self.status()

        if self.money < 20:
            self.work()
        elif self.knowledge < 100:
            self.study()
        else:
            self.rest()

        self.day += 1


student = Student("Олексій")

for _ in range(365):
    student.live_day()

print("\n🎓 Рік навчання завершено!")
student.status()
