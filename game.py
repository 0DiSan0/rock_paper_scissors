"""
Игра «Камень-Ножницы-Бумага».
Консольная версия.
"""

import random
import json
import os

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


class ScoreBoard:
    """
    Хранит счёт игры и умеет сохранять его в JSON-файл.
    """

    def __init__(self, filepath="scores.json"):
        self.filepath = filepath
        self.user_wins = 0
        self.computer_wins = 0
        self.draws = 0
        self._load()

    def update(self, result):
        """Обновляет счёт по результату раунда."""
        if result == "user":
            self.user_wins += 1
        elif result == "computer":
            self.computer_wins += 1
        elif result == "draw":
            self.draws += 1
        else:
            raise ValueError(f"Неизвестный результат раунда: {result}")

    def show(self):
        """Печатает текущий счёт в консоль."""
        print("\n Текущий счёт:")
        print(f"   Вы:        {self.user_wins}")
        print(f"   Компьютер: {self.computer_wins}")
        print(f"   Ничьи:     {self.draws}")

    def save(self):
        """Сохраняет счёт в файл в формате JSON."""
        data = {
            "user_wins": self.user_wins,
            "computer_wins": self.computer_wins,
            "draws": self.draws,
        }
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _load(self):
        """Загружает счёт из файла, если он существует."""
        if not os.path.exists(self.filepath):
            return
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.user_wins = data.get("user_wins", 0)
            self.computer_wins = data.get("computer_wins", 0)
            self.draws = data.get("draws", 0)
        except (json.JSONDecodeError, OSError):
            print("  Не удалось прочитать scores.json — начинаем с нуля.")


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

        print(" Некорректный ввод. Введите 0, 1, 2 или 3.")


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

    scoreboard = ScoreBoard()

    while True:
        user_choice = get_user_choice()

        if user_choice is None:
            scoreboard.save()
            scoreboard.show()
            print("\nСчёт сохранён. До встречи! ")
            break

        computer_choice = get_computer_choice()
        print(f"\nВы: {user_choice}")
        print(f"Компьютер: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        scoreboard.update(result)

        if result == "user":
            print(" Вы победили!")
        elif result == "computer":
            print(" Победил компьютер.")
        else:
            print(" Ничья.")

        scoreboard.show()


if __name__ == "__main__":
    main()