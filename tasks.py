from abc import ABC, abstractmethod
import uuid
from datetime import datetime

class Task(ABC):

    def __init__(self, title, description, priority, created_by, assigned_to, deadline):
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description
        self.priority = priority
        self.status = "new"
        self.created_by = created_by
        self.assigned_to = assigned_to
        self.deadline = deadline
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.completed = False

    @abstractmethod
    def get_task_type(self): # Тип задачи
        pass

    def mark_completed(self):
        self.completed = True

    def update_status(self, new_status):
        valid_statuses = ["new", "in_progress", "done"]
        if new_status in valid_statuses:
            self.status = new_status
        else:
            print(f"❌ Недопустимый статус: {new_status}")

    def display_info(self):
        print(f"[{self.get_task_type().upper()}] {self.title}")
        print(f"Описание: {self.description}")
        print(f"Приоритет: {self.priority}")
        print(f"Статус: {self.status}")
        print(f"Автор: {self.created_by.name}") # Ссылка на объект, у которого есть атрибут name, то есть на класс User
        if self.assigned_to:
            print(f"Назначено: {self.assigned_to.name}") # Ссылка на объект, у которого есть атрибут name, то есть на класс User

        status = "✅ Завершено" if self.completed else "🕒 В процессе"

        print(f"{self.title} | {status} | Дедлайн: {self.deadline}")
        print(f"Создано: {self.created_at}")
        print("-" * 50)


# SimpleTask не имеет __init__, но при создании экземпляра вызывается __init__ родительского класса Task.
class SimpleTask(Task):
    def get_task_type(self):
        return "simple"

class UrgentTask(Task):
    def __init__(self, title, description, priority, created_by, assigned_to=None, deadline=None):
        super().__init__(title, description, priority, created_by, assigned_to, deadline)
        self.alert = True  # сигнал тревоги для срочных задач

    def get_task_type(self):
        return "urgent"

    def display_info(self):
        if self.alert:
            print("🚨 СРОЧНАЯ ЗАДАЧА! 🚨")
        super().display_info()

class ProjectTask(Task):
    def __init__(self, title, description, priority, created_by, assigned_to=None, deadline=None, subtasks=None):
        super().__init__(title, description, priority, created_by, assigned_to, deadline)
        self.subtasks = subtasks or []

    def get_task_type(self):
        return "project"

    def add_subtask(self, subtask_title):
        self.subtasks.append(subtask_title)

    def display_info(self):
        super().display_info()
        if self.subtasks:
            print("Подзадачи:")
            for st in self.subtasks:
                print(f"  - {st}")
            print("-" * 50)
