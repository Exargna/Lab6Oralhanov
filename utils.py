"""
Модуль utils.py
Содержит вспомогательные функции для вывода и обработки ввода.
"""

def format_task_output(index, task):
    """
    Возвращает отформатированную строку для вывода задачи.
    """
    # Галочка для выполненной задачи, крестик для невыполненной
    status_icon = "✓" if task.status else "✗"
    return f"[{index}] {status_icon} {task.title} | {task.description}"

def get_valid_input(prompt):
    """
    Запрашивает у пользователя ввод и гарантирует, что он не будет пустым.
    """
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("Ошибка: Ввод не может быть пустым. Попробуйте снова.")

def get_valid_index(prompt, max_index):
    """
    Запрашивает числовой индекс и проверяет его на корректность.
    """
    while True:
        try:
            index = int(input(prompt))
            if 0 <= index < max_index:
                return index
            print(f"Ошибка: Введите номер от 0 до {max_index - 1}.")
        except ValueError:
            print("Ошибка: Необходимо ввести целое число.")