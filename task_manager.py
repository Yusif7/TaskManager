import json
from datetime import datetime
import tasks


class TaskManager:
    def __init__(self):
        self.tasks = []

    def create_task(self, task_type, title, description, priority, created_by, assigned_to, deadline=None, subtask = None):
        # ВАЖНО: created_by и assigned_to – это объекты, а не строки!

        if task_type == "simple":
            task = tasks.SimpleTask(title, description, priority, created_by, assigned_to, deadline)

        elif task_type == "urgent":
            task = tasks.UrgentTask(title, description, priority, created_by, assigned_to, deadline)

        elif task_type == "project":
            task = tasks.ProjectTask(title, description, priority, created_by, assigned_to, deadline, subtask)

        else:
            print("❌ Неизвестный тип задачи!")
            return None

        self.tasks.append(task)
        print(f"✅ Задача '{task.title}' успешно создана!")
        return task

    def add_task(self, task):
        # Добавить новую задачу
        self.tasks.append(task)
        print(f"✅ Задача '{task.title}' добавлена!")

    def remove_task(self, task_id):
        # Удалить задачу по ID
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                print(f"🗑 Задача '{task.title}' удалена!")
                return
        print("❌ Задача не найдена.")

    def find_by_id(self, task_id):
        # Найти задачу по ID
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def filter_tasks(self):
        print("\n=== ФИЛЬТР ЗАДАЧ ===")
        print("1. По статусу")
        print("2. По типу")
        choice = input("Выберите фильтр: ")

        if choice == "1":
            # Фильтр по статусу
            status = input("Введите статус (new/in_progress/done): ")
            filtered = [task for task in self.tasks if task.status == status]

        elif choice == "2":
            # Фильтр по типу
            task_type = input("Введите тип (simple/urgent/project): ")
            filtered = [task for task in self.tasks if task.get_task_type() == task_type]

        else:
            print("❌ Неверный выбор!")
            return

        # Вывод результатов
        if filtered:
            for task in filtered:
                task.display_info()
        else:
            print("⚠️ Нет задач по данному фильтру")

    def filter_by_status(self, status):
        return [task for task in self.tasks if task.status == status]

    def filter_by_user(self, user):
        return [task for task in self.tasks if task.assigned_to == user]

    def filter_by_priority(self, priority):
        return [task for task in self.tasks if task.priority == priority]

    def show_all_tasks(self):
        if not self.tasks:
            print("📭 Список задач пуст.")
            return
        for task in self.tasks:
            task.display_info()

    def save_to_file(self, filename="tasks.json"):
        data = []
        for t in self.tasks:
            data.append({
                "id": t.id,
                "type": t.get_task_type(),
                "title": t.title,
                "description": t.description,
                "priority": t.priority,
                "status": t.status,
                "created_by": t.created_by.name,
                "assigned_to": t.assigned_to.name if t.assigned_to else None,
                "deadline": t.deadline
            })

        with open(filename, "w", encoding="utf-8") as file:
            json.dump({"tasks": data}, file, ensure_ascii=False, indent=4)
        print(f"💾 Задачи сохранены в {filename}")

    def load_from_file(self, filename="tasks.json"):
        """(Позже добавим восстановление объектов из JSON)"""
        pass  # добавим позже
