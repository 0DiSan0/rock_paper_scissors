"""
Игра «Камень-Ножницы-Бумага».
Консольная версия.
"""

import random

# Допустимые ходы игрока: цифра -> название
CHOICES = {
    "1": "камень",
    "2": "ножницы",
    "3": "бумага",
}

# Правила: ключ побеждает значение
WIN_RULES = {
    "камень": "ножницы",
    "ножницы": "бумага",
    "бумага": "камень",
}


def get_computer_choice():
    """Возвращает случайный ход компьютера."""
    return random.choice(list(WIN_RULES.keys()))


def get_user_choice():
    """
    Запрашивает ход у пользователя.
    Возвращает название хода или None для выхода.
    """
    while True:
        print("\nВыберите ход:")
        print("  1 — камень")
        print("  2 — ножницы")
        print("  3 — бумага")
        print("  0 — выход из игры")

        raw = input("Ваш выбор: ").strip()

        if raw == "0":
            return None
        if raw in CHOICES:
            return CHOICES[raw]

        print("❌ Некорректный ввод. Введите 0, 1, 2 или 3.")


def determine_winner(user_choice, computer_choice):
    """
    Определяет победителя раунда.
    Возвращает 'user', 'computer' или 'draw'.
    """
    if user_choice == computer_choice:
        return "draw"
    if WIN_RULES[user_choice] == computer_choice:
        return "user"
    return "computer"


def main():
    """Основной игровой цикл."""
    print("=" * 40)
    print("  Игра «Камень-Ножницы-Бумага»")
    print("=" * 40)

    while True:
        user_choice = get_user_choice()

        if user_choice is None:
            print("\nДо встречи! 👋")
            break

        computer_choice = get_computer_choice()
        print(f"\nВы: {user_choice}")
        print(f"Компьютер: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        if result == "user":
            print("🎉 Вы победили!")
        elif result == "computer":
            print("🤖 Победил компьютер.")
        else:
            print("🤝 Ничья.")


if __name__ == "__main__":
    main()