import json
import tasks



class TaskManager:
      # <- прямо под class TaskManager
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

    """
    Funktional way
    def update_task(self):
        id_list = []
        for i in range(len(self.tasks)):
            print(i+1, "-", self.tasks[i].title)
            id_str = i+1, "-", self.tasks[i].id
            id_list.append(id_str)
            id_str = ""
        choice = input("Выбери номер задачи, которую нужно изменить : ")
        choice = choice.split('-')
        for id in id_list:
            if str(choice[0]) == str(id[0]):
                self.get_task_by_id(id[2])
                update_item = input("Выберите номер пункта, который хотите изменить: 1 - Статус, 2 - Описание, 3 - Дедлайн : ")
                for task in self.tasks:
                    if str(task.id) == str(id[2]):
                        if update_item == "1":
                            new_status = input("Введите новый статус: ")
                            task.status = new_status
                            print(f"Статус изменен на {task.status}")
                            self.get_task_by_id(id[2])
                        elif update_item == "2":
                            new_description = input("Введите новый статус: ")
                            task.description = new_description
                            print(f"Описание изменено на {task.description}")
                            self.get_task_by_id(id[2])
                        elif update_item == "3":
                            new_deadline = input("Введите новый статус: ")
                            task.deadline = new_deadline
                            print(f"Дедлайн изменен на {task.deadline}")
                            self.get_task_by_id(id[2])
                        else:
                            print("❌ Неизвестный тип задачи!")
                            return None

    def get_task_by_id(self, id):
        for task in self.tasks:
            if id == task.id:
                task.display_info()
        

    def remove_task(self, task_id):
        # Удалить задачу по ID
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                print(f"🗑 Задача '{task.title}' удалена!")
                return
        print("❌ Задача не найдена.")"""



    @property
    def list_tasks(self):
        # Показать список задач с индексами.
        # Возвращает список id в том же порядке.
        if not self.tasks:
            print("Список задач пуст.")
            return []

        id_list = []
        for i, task in enumerate(self.tasks, start=1):
            # hasattr(object, name) => object - объект, в котором нужно проверить существование атрибута name, name - имя проверяемого атрибута.
            dl = task.deadline if hasattr(task, "deadline") else "—"
            # getattr(object, name, default) => object - объект, значение атрибута которого требуется получить, name - имя атрибута объект, должно быть строкой
            # default - значение по умолчанию, которое будет возвращено, если имя атрибута name отсутствует.
            assigned = task.assigned_to.name if getattr(task, "assigned_to", None) else "Unassigned"
            print(
                f"{i}. {task.title} | {task.get_task_type()} | {task.priority} | {task.status} | {assigned} | Дедлайн: {dl}")
            id_list.append(task.id)
        return id_list

    def get_task_by_id(self, id_value, show=True):
        # Если show=True — печатает подробную информацию через display_info().
        for task in self.tasks:
            if str(task.id) == str(id_value):
                if show:
                    task.display_info()
                return task
        return None


    def update_task_interactive(self):
        """
        Интерактивное обновление задачи:
        1) Показываем список задач с номерами
        2) Пользователь вводит номер (1..n)
        3) Выбирает, что менять: статус/описание/дедлайн
        4) Выполняем обновление с валидацией
        """
        id_list = self.list_tasks
        if not id_list:
            return "Нет задач для редактирования."

        # Ввод номера задачи
        choice = input("Выбери номер задачи, которую нужно изменить: ").strip()
        if not choice.isdigit():
            return "Ошибка: введён неверный номер."
        idx = int(choice) - 1
        if idx < 0 or idx >= len(id_list):
            return "Ошибка: номер вне диапазона."

        task_id = id_list[idx]
        task = self.get_task_by_id(task_id, show=False)
        if not task:
            return "Ошибка: задача не найдена."

        # Покажем выбранную задачу
        print("\nВыбранная задача:")
        task.display_info()

        # Что меняем
        update_item = input("Выберите что изменить: 1 - Статус, 2 - Описание, 3 - Дедлайн : ").strip()
        VALID_STATUSES = ["new", "in_progress", "done"]
        if update_item == "1":
            new_status = input(f"Введите новый статус ({'/'.join(VALID_STATUSES)}): ").strip()
            if new_status not in VALID_STATUSES:
                return f"Ошибка: недопустимый статус. Разрешённые: {', '.join(VALID_STATUSES)}"
            task.status = new_status
            return f"Статус задачи '{task.title}' изменён на '{task.status}'."

        elif update_item == "2":
            new_description = input("Введите новое описание: ").strip()
            if not new_description:
                return "Описание не изменено: введена пустая строка."
            task.description = new_description
            return f"Описание задачи '{task.title}' обновлено."

        elif update_item == "3":
            new_deadline = input("Введите новый дедлайн (любой текст): ").strip()
            if not new_deadline:
                return "Дедлайн не изменён: введена пустая строка."
            # Мы храним дедлайн как текст (по договорённости)
            task.deadline = new_deadline
            return f"Дедлайн задачи '{task.title}' изменён на '{task.deadline}'."

        else:
            return "Ошибка: неверный выбор поля для изменения."

    def delete_task_interactive(self):
        """
        Интерактивное удаление задачи по номеру в списке.
        Возвращает строку результата.
        """
        id_list = self.list_tasks
        if not id_list:
            return "Нет задач для удаления."

        choice = input("Выбери номер задачи, которую нужно удалить: ").strip()
        if not choice.isdigit():
            return "Ошибка: введён неверный номер."
        idx = int(choice) - 1
        if idx < 0 or idx >= len(id_list):
            return "Ошибка: номер вне диапазона."

        task_id = id_list[idx]
        task = self.get_task_by_id(task_id, show=False)
        if not task:
            return "Ошибка: задача не найдена."

        # Подтверждение удаления
        confirm = input(f"Подтвердите удаление задачи '{task.title}' (y/n): ").strip().lower()
        if confirm not in ("y", "yes"):
            return "Удаление отменено пользователем."

        # Удаляем
        self.tasks.remove(task)
        return f"Задача '{task.title}' удалена."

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
