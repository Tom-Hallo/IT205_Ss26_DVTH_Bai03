"""
1. Champion là lớp trừu tượng kế thừa ABC.
2. Warrior và Mage kế thừa Champion.
3. Polymorphism thông qua calculate_skill_damage().
4. Operator Overloading:
   - __add__
   - __radd__
   - __gt__
5. HP hoặc ATK <= 0 sẽ tự động chuyển thành 100.
6. Kiểm tra trùng mã tướng.
7. Xử lý ngoại lệ khi nhập dữ liệu.
"""

from abc import ABC, abstractmethod


class Champion(ABC):
    """
    Lớp cơ sở trừu tượng cho mọi quân cờ.
    """

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name

        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """
        Tính sát thương kỹ năng.
        """
        pass

    def get_combat_power(self):
        """
        Chiến lực = HP + Skill Damage * 1.5
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()

        return NotImplemented


class Warrior(Champion):
    """
    Hệ Warrior.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """
    Hệ Mage.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def input_positive_int(message):
    """
    Nhập số nguyên có xử lý ngoại lệ.
    """
    while True:
        try:
            value = int(input(message))
            return value
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")


def input_positive_float(message):
    """
    Nhập số thực có xử lý ngoại lệ.
    """
    while True:
        try:
            value = float(input(message))
            return value
        except ValueError:
            print("Vui lòng nhập số thực hợp lệ!")


def find_champion(pool, champion_id):
    """
    Tìm tướng theo mã.
    """
    for champion in pool:
        if champion.champion_id.upper() == champion_id.upper():
            return champion

    return None


def display_champions(pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    print(
        f"{'Mã':<8}"
        f"{'Tên tướng':<22}"
        f"{'Hệ':<12}"
        f"{'HP':<8}"
        f"{'ATK':<8}"
        f"{'Chỉ số riêng':<20}"
        f"{'Chiến lực'}"
    )

    print("-" * 95)

    for champion in pool:

        if isinstance(champion, Warrior):
            role = "Warrior"
            special = f"Armor: {champion.shield_bonus}"

        else:
            role = "Mage"
            special = f"Mana: {champion.ability_power}"

        print(
            f"{champion.champion_id:<8}"
            f"{champion.name:<22}"
            f"{role:<12}"
            f"{champion.base_hp:<8}"
            f"{champion.base_atk:<8}"
            f"{special:<20}"
            f"{champion.get_combat_power():.0f}"
        )

    print("-" * 95)


def add_champion(pool):
    print("\n1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ: ")

    champion_id = input("Nhập mã tướng: ").strip()

    if find_champion(pool, champion_id):
        print("Lỗi: Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ")

    hp = input_positive_int("Nhập HP: ")
    atk = input_positive_int("Nhập ATK: ")

    if choice == "1":

        armor = input_positive_int(
            "Nhập Armor: "
        )

        champion = Warrior(
            champion_id,
            name,
            hp,
            atk,
            armor
        )

    elif choice == "2":

        ap = input_positive_float(
            "Nhập Ability Power: "
        )

        champion = Mage(
            champion_id,
            name,
            hp,
            atk,
            ap
        )

    else:
        print("Lựa chọn không hợp lệ!")
        return

    pool.append(champion)

    print("\nThêm tướng thành công!")
    print(
        f"Mã: {champion.champion_id} | "
        f"Tên: {champion.name} | "
        f"Chiến lực: "
        f"{champion.get_combat_power():.0f}"
    )


def compare_champions(pool):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")

    champion1 = find_champion(pool, id1)
    champion2 = find_champion(pool, id2)

    if not champion1:
        print(
            f"Mã tướng {id1} không hợp lệ!"
        )
        return

    if not champion2:
        print(
            f"Mã tướng {id2} không hợp lệ!"
        )
        return

    print(
        f"{champion1.champion_id} - "
        f"{champion1.name} | "
        f"Chiến lực: "
        f"{champion1.get_combat_power():.0f}"
    )

    print(
        f"{champion2.champion_id} - "
        f"{champion2.name} | "
        f"Chiến lực: "
        f"{champion2.get_combat_power():.0f}"
    )

    if champion1 > champion2:
        print(
            f"\nKết quả: "
            f"{champion1.name} mạnh hơn "
            f"{champion2.name}"
        )

    elif champion2 > champion1:
        print(
            f"\nKết quả: "
            f"{champion2.name} mạnh hơn "
            f"{champion1.name}"
        )

    else:
        print("\nHai tướng ngang sức.")


def calculate_team_power(pool):
    print(
        "\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---"
    )

    ids = input(
        "Nhập danh sách mã tướng: "
    ).split(",")

    total_power = 0
    count = 1

    print("\nDanh sách đội hình:")

    for champion_id in ids:

        champion_id = champion_id.strip()

        champion = find_champion(
            pool,
            champion_id
        )

        if not champion:
            print(
                f"Mã tướng "
                f"{champion_id} "
                f"không hợp lệ, bỏ qua!"
            )
            continue

        print(
            f"{count}. "
            f"{champion.champion_id} - "
            f"{champion.name} | "
            f"Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

        total_power += champion
        count += 1

    print(
        f"\nTổng chiến lực đội hình: "
        f"{total_power:.0f}"
    )


def main():

    champion_pool = [
        Warrior(
            "WAR01",
            "Rikkei Knight",
            1200,
            300,
            150
        ),
        Warrior(
            "WAR02",
            "Steel Guardian",
            1500,
            250,
            200
        ),
        Mage(
            "MAG01",
            "Rikkei Wizard",
            800,
            500,
            2.0
        )
    ]

    while True:

        print("\n===== RIKKEI AUTO-BATTLER =====")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ")
        print("3. So sánh quân cờ")
        print("4. Tính chiến lực đội hình")
        print("5. Thoát")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            display_champions(
                champion_pool
            )

        elif choice == "2":
            add_champion(
                champion_pool
            )

        elif choice == "3":
            compare_champions(
                champion_pool
            )

        elif choice == "4":
            calculate_team_power(
                champion_pool
            )

        elif choice == "5":
            print(
                "\nCảm ơn bạn đã sử dụng "
                "Rikkei RPG - Auto-Battler Manager!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )


if __name__ == "__main__":
    main()