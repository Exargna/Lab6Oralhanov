"""
Модуль manager.py
Содержит функции для управления списком задач (CRUD операции).
"""
from task import Task
import storage
from utils import format_task_output

# Загружаем задачи при импорте модуля
tasks = storage.load_tasks()

def add_task(title, description):
    """Добавляет новую задачу в список и сохраняет изменения."""
    new_task = Task(title, description)
    tasks.append(new_task)
    storage.save_tasks(tasks)
    print(f"Задача '{title}' успешно добавлена!")

def remove_task(index):
    """Удаляет задачу по индексу."""
    removed_task = tasks.pop(index)
    storage.save_tasks(tasks)
    print(f"Задача '{removed_task.title}' успешно удалена!")

def display_tasks():
    """Выводит список всех задач в консоль."""
    if not tasks:
        print("Список задач пуст.")
        return False # Возвращаем False, если задач нет
    
    for i, task in enumerate(tasks):
        print(format_task_output(i, task))
    return True # Возвращаем True, если задачи есть

def toggle_task_status(index):
    """Меняет статус задачи (с 'не выполнено' на 'выполнено' и обратно)."""
    tasks[index].status = not tasks[index].status
    storage.save_tasks(tasks)
    new_status = "выполнена" if tasks[index].status else "не выполнена"
    print(f"Статус задачи '{tasks[index].title}' изменен на: {new_status}")