from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, base_hp):
        self.__base_hp = int(base_hp)

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return int(self.__base_hp + other.__base_hp)
        raise TypeError("Phép cộng chỉ áp dụng cho hai nhân vật hợp lệ.")


class Warrior(BaseCharacter):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = float(strength)

    def attack_enemy(self):
        return self.strength * 2.5


class MagicalStance:
    def attack_enemy(self):
        return 150.0


class Spellblade(Warrior, MagicalStance):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        return Warrior.attack_enemy(self) + MagicalStance.attack_enemy(self)


def apply_battleground_effect(environment, character):
    environment.activate_buff(character)


class VolcanoZone:
    def activate_buff(self, character):
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")


def main():
    current_hero = None
    while True:
        print("\nRPG GAME CORE MENU")
        print("1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
        print("2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)")
        choice = input("Chọn chức năng (1-3): ")

        if choice == "1":
            hp = input("Nhập lượng máu cơ bản (HP): ")
            strength = input("Nhập chỉ số sức mạnh (Strength): ")
            current_hero = Spellblade(hp, strength)
            print("\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")
            print("[MRO Architecture]: Spellblade ➜ Warrior ➜ BaseCharacter ➜ MagicalStance ➜ object")
            total_hp = current_hero + current_hero
            print(f"[Overloading __add__]: Tổng HP tích lũy khi góp đội hình: {total_hp}")

        elif choice == "2":
            if current_hero is None:
                print("Chưa khởi tạo nhân vật!")
            else:
                dmg = current_hero.attack_enemy()
                print(f"[Đa hình] Spellblade vung kiếm ma thuật gây tổng sát thương: {dmg:.1f} DMG")
                zone = VolcanoZone()
                apply_battleground_effect(zone, current_hero)
                print("[Duck Typing]: Xác thực môi trường trận đấu thành công!")
        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
