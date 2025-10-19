from user import *
from task_manager import *


class TaskApp:

    def __init__(self):
        self.task_manager = TaskManager()
        self.current_user = None
        self.current_worker = None

        # Предустановленные пользователи
        self.users = [
            Admin("Yusif"),
            Manager("Sevil"),
            Manager("Fidan"),
            Worker("Mika"),
            Worker("Murad"),
            Worker("Leyla")
        ]

    def run(self):
        self.login_menu()

    def login_menu(self):
        # Выбор пользователя
        print("\n=== ВХОД В СИСТЕМУ ===")
        for i, user in enumerate(self.users, start=1):
            print(f"{i}. {user.role.capitalize()} - {user.name}")

        choice = int(input("Выберите пользователя: "))
        self.current_user = self.users[choice - 1]
        print(f"\n✅ Вы вошли как: {self.current_user.role.upper()} ({self.current_user.name})\n")

        if choice == 1 or choice == 2:
            for i, user in enumerate(self.users[2:], start=1):
                print(f"{i}. {user.role.capitalize()} - {user.name}")

            choice_w = int(input("Выберите сотрудника: "))
            self.current_worker = self.users[2:][choice_w - 1]
            print(f"\n✅ Вы назначили: {self.current_worker.role.upper()} ({self.current_worker.name})\n")
            self.main_menu()
        else:
            self.main_menu()

        return choice

    def main_menu(self):
        VALID_OPERATIONS = ("1. Создать задачу",
                            "2. Показать все задачи",
                            "3. Фильтр задач",
                            "4. Сохранить задачи",
                            "5. Обновить задачу",
                            "6. Удалить задачу",
                            "0. Выйти")
        while True:
            for operation in VALID_OPERATIONS:
                for permission in self.current_user.get_permissions():
                    if operation == permission:
                        print(operation)
            choice = input("Ваш выбор: ")

            if choice == "1":
                print("\n=== СОЗДАНИЕ НОВОЙ ЗАДАЧИ ===")
                title = input("Введите заголовок: ")
                description = input("Введите описание: ")

                print("\nВыберите тип задачи:")
                print("1 - Простая")
                print("2 - Срочная")
                print("3 - Проектная")
                type_choice = input("Ваш выбор: ")

                if type_choice == "1":
                    priority = "low"
                elif type_choice == "2":
                    priority = "high"
                else:
                    priority = "medium"

                subtask = []

                if type_choice == "3":
                    while True:
                        sub = input("Введите подзадачу :")
                        if sub == "":  # Проверяем, пустая ли строка
                            break
                        subtask.append(sub)


                deadline = input("Введите дату ДД.ММ.ГГГГ: ")

                if deadline:
                    deadline = deadline
                else:
                    deadline = None

                if type_choice == "1":
                    task_type = "simple"
                elif type_choice == "2":
                    task_type = "urgent"
                elif type_choice == "3":
                    task_type = "project"
                else:
                    print("❌ Неверный выбор!")
                    continue

                # Создание задачи (передаем ОБЪЕКТЫ, не строки)
                self.task_manager.create_task(
                    task_type,
                    title,
                    description,
                    priority,
                    self.current_user,  # <- объект, кто создал
                    self.current_worker,  # <- объект, кому назначено
                    deadline,
                    subtask
                )
            elif choice == "2":
                self.task_manager.show_all_tasks()
            elif choice == "3":
                self.task_manager.filter_tasks()
            elif choice == "4":
                self.task_manager.save_to_file()
            elif choice == "5":
                self.task_manager.update_task_interactive()
            elif choice == "6":
                print(self.task_manager.delete_task_interactive())
            elif choice == "0":
                print("👋 Выход из системы...")
                break
            else:
                print("❌ Неверный выбор!")


