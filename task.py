"""
Модуль task.py
Содержит класс Task, который представляет отдельную задачу.
"""
class Task:
    def __init__(self, title, description, status=False):
        self.title = title
        self.description = description
        self.status = status

    def to_dict(self):
        """Преобразует объект задачи в словарь"""
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        """Создает объект Task на основе словаря"""
        return cls(data["title"], data["description"], data["status"])