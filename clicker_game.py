import json
import os

# Конфігурація збереження
SAVE_FILE = 'game_progress.json'
SAVE_KEY = 'score'

def load_progress():
    """Завантажує прогрес гри з файлу (аналог localStorage.getItem)."""
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, 'r') as f:
                data = json.load(f)
                # Повертаємо збережений рахунок, або 0, якщо ключ відсутній
                return data.get(SAVE_KEY, 0)
        except (json.JSONDecodeError, FileNotFoundError):
            # Обробка помилок читання/декодування файлу
            return 0
    return 0

def save_progress(current_score):
    """Зберігає прогрес гри у файл (аналог localStorage.setItem)."""
    data = {SAVE_KEY: current_score}
    try:
        with open(SAVE_FILE, 'w') as f:
            json.dump(data, f)
        print(f"✅ Прогрес збережено у файлі: {current_score}")
    except IOError:
        print("❌ Помилка збереження файлу.")

def run_game():
    """Основний цикл консольної гри."""
    score = load_progress()
    print("--- Clicker Game (Python Console) ---")
    print(f"Завантажений прогрес: {score} балів.")
    
    while True:
        # Імітація кліку - натискання Enter
        action = input(f"\nВаш рахунок: {score}. Натисніть [Enter], щоб клікнути (+1), або 'q' для виходу: ").strip().lower()
        
        if action == 'q':
            save_progress(score)
            print("\nДякуємо за гру! Прогрес збережено.")
            break
        elif action == '':
            score += 1
            print(f"Клік! Новий рахунок: {score}")
        else:
            print("Невідома команда.")

# Запуск гри
if __name__ == "__main__":
    run_game()