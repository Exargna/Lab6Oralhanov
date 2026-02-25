"""
Модуль storage.py
Отвечает за сохранение и загрузку списка задач в текстовый файл (JSON).
"""
import json
import os
from task import Task

FILE_NAME = "tasks_data.json"

def save_tasks(tasks):
    """
    Сохраняет список объектов Task в JSON-файл.
    """
    # Преобразуем объекты в словари перед сохранением
    tasks_dict_list = [task.to_dict() for task in tasks]
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks_dict_list, f, ensure_ascii=False, indent=4)

def load_tasks():
    """
    Загружает задачи из JSON-файла и возвращает список объектов Task.
    """
    if not os.path.exists(FILE_NAME):
        return [] # Если файла нет, возвращаем пустой список
    
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            # Преобразуем словари обратно в объекты Task
            return [Task.from_dict(item) for item in data]
        except json.JSONDecodeError:
            return [] # Если файл поврежден, возвращаем пустой список