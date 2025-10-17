from abc import ABC, abstractmethod
import uuid

# User — абстрактный, нельзя создать напрямую
# содержит методы без реализации, которые обязаны реализовать дочерние классы.
class User(ABC):

    def __init__(self, name):
        self.id = str(uuid.uuid4()) # создаёт уникальный id для каждого пользователя
        self.name = name
        self.role = "user"  # базовая роль

    # это декоратор, который обозначает, что метод должен быть реализован в дочернем классе
    @abstractmethod
    def get_permissions(self):
        pass

    def can(self, permission):
        return permission in self.get_permissions()


    #__str__() — для стандартного строкового представления объекта (используется print() или str()).
    # display_info() — если нужно оформить вывод красиво, структурировано, с логикой.
    def display_info(self):
        print(f"[{self.role.upper()}] {self.name} (ID: {self.id})")


class Admin(User):
    def __init__(self, name):
        super().__init__(name)
        self.role = "admin"

    def get_permissions(self):
        return ["1. Создать задачу",
                "2. Показать все задачи",
                "3. Фильтр задач",
                "4. Сохранить задачи",
                "5. Обновить задачу",
                "6. Удалить задачу",
                "0. Выйти"]


class Manager(User):
    def __init__(self, name):
        super().__init__(name)
        self.role = "manager"

    def get_permissions(self):
        return ["1. Создать задачу",
                "2. Показать все задачи",
                "3. Фильтр задач",
                "4. Сохранить задачи",
                "5. Обновить задачу",
                "0. Выйти"]


class Worker(User):
    def __init__(self, name):
        super().__init__(name)
        self.role = "worker"

    def get_permissions(self):
        return ["2. Показать все задачи",
                "3. Фильтр задач",
                "4. Сохранить задачи",
                "5. Обновить задачу",
                "0. Выйти"]

