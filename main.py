"""
Модуль main.py
Точка входа в программу. Реализует пользовательский интерфейс (меню).
"""
import manager
import utils

def main():
    while True:
        print("\n=== Менеджер задач ===")
        print("1. Добавить задачу")
        print("2. Просмотреть список задач")
        print("3. Удалить задачу")
        print("4. Изменить статус задачи (выполнено/не выполнено)")
        print("5. Выход")
        
        choice = input("\nВыберите действие (1-5): ").strip()

        if choice == '1':
            print("\n-- Добавление задачи --")
            title = utils.get_valid_input("Введите название задачи: ")
            desc = utils.get_valid_input("Введите описание задачи: ")
            manager.add_task(title, desc)
            
        elif choice == '2':
            print("\n-- Список задач --")
            manager.display_tasks()
            
        elif choice == '3':
            print("\n-- Удаление задачи --")
            if manager.display_tasks(): # Если задачи есть, запрашиваем индекс
                index = utils.get_valid_index("Введите номер задачи для удаления: ", len(manager.tasks))
                manager.remove_task(index)
                
        elif choice == '4':
            print("\n-- Изменение статуса --")
            if manager.display_tasks():
                index = utils.get_valid_index("Введите номер задачи: ", len(manager.tasks))
                manager.toggle_task_status(index)
                
        elif choice == '5':
            print("Выход из программы. До свидания!")
            break
            
        else:
            print("Ошибка: Неверный ввод. Пожалуйста, введите число от 1 до 5.")

if __name__ == "__main__":
    main()