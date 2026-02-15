class Hero:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.__hp = hp
        self.attack_power = attack_power

    def get_hp(self):
        return self.__hp

    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def info(self):
        print(f"Hero {self.name} | HP: {self.get_hp()} | Power: {self.attack_power}")

    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.name} menerima {damage} damage! Sisa HP: {self.get_hp()}")


class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
        super().__init__(name, hp, attack_power)
        self.mana = mana

    # Polymorphism (Override method serang)
    def serang(self, lawan):
        print(f"{self.name} (Mage) menembakkan magic ke {lawan.name}!")
        lawan.diserang(self.attack_power + 10)

    def info(self):
        print(f"{self.name} [Mage] | HP: {self.get_hp()} | Mana: {self.mana}")

    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")


# -------------------------
# POLYMORPHISM DI SINI
# -------------------------

hero1 = Hero("Layla", 500, 15)
hero2 = Mage("Eudora", 300, 20, 100)
hero3 = Hero("Zilong", 450, 25)

pasukan = [hero1, hero2, hero3]

print("\n--- POLYMORPHISM DIMULAI ---")

for pahlawan in pasukan:
    pahlawan.info()

print("\n--- SEMUA MENYERANG BALMOND ---")

balmond = Hero("Balmond", 600, 30)

for pahlawan in pasukan:
    pahlawan.serang(balmond)
