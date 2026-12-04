import json
class Tasks:
    def __init__(self, id, name, status):
        self.id = id
        self.name = name
        self.status = status
class TaskManager:
    def __init__(self):
        self.tasks = []
        self.next_id = 1
        self.load_tasks()
    def save_tasks(self):
        data = {
            "next_id": self.next_id,
            "tasks": []
        }
        for task in self.tasks:
            data["tasks"].append({
                "id": task.id,
                "name": task.name,
                "status": task.status
            })
        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def load_tasks(self):
        try:
            with open("tasks.json", "r", encoding="utf-8") as file:
                data = json.load(file)

            self.next_id = data["next_id"]

            for task_data in data["tasks"]:
                task = Tasks(
                    task_data["id"],
                    task_data["name"],
                    task_data["status"]
                )
                self.tasks.append(task)

        except FileNotFoundError:
            pass
        except json.JSONDecodeError:
            print("Ошибка чтения файла JSON!")

    def counter_tasks(self):
        counter_done = 0
        counter_not_done = 0

        for task in self.tasks:
            if task.status == "Выполнено":
                counter_done += 1
            if task.status == "Не выполнено":
                counter_not_done += 1

        print("Выполненных задач:", counter_done)
        print("Невыполненных задач:", counter_not_done)

    def add_task(self, name, status):
        task = Tasks(self.next_id, name, status)
        self.tasks.append(task)
        self.next_id += 1
        self.save_tasks()

    def show_tasks(self):
        if not self.tasks:
            print("Задач нет!")
        else:
            print("---Все задачи---")
            for task in self.tasks:
                print("Задача №", task.id, ":", task.name)
                print("Статус:", task.status)
                print("-" * 20)

    def task_completed(self):
        if not self.tasks:
            print("Задач в списке нет!")
        else:
            self.show_tasks()
            task_id = int(input("Введите номер задачи: "))
            comp_status = 0

            for task in self.tasks:
                if task.id == task_id:
                    task.status = "Выполнено"
                    comp_status += 1
                    self.save_tasks()
                    break

            if comp_status == 1:
                print("Задача отмечена как выполненная!")
            else:
                print("Такой задачи нет в списке.")

    def rename_task(self):
        if not self.tasks:
            print("Задач в списке нет!")
        else:
            self.show_tasks()
            task_id = int(input("Введите номер задачи: "))
            rename_status = 0

            for task in self.tasks:
                if task.id == task_id:
                    new_name = input("Новое название задачи: ")
                    task.name = new_name
                    rename_status += 1
                    self.save_tasks()
                    break

            if rename_status == 1:
                print("Задача переименована!")
            else:
                print("Такой задачи нет в списке.")

    def del_task(self):
        if not self.tasks:
            print("Задач в списке нет!")
        else:
            self.show_tasks()
            task_id = int(input("Введите номер задачи: "))
            deleted_task = None

            for task in self.tasks:
                if task.id == task_id:
                    deleted_task = task
                    break

            if deleted_task is not None:
                self.tasks.remove(deleted_task)
                self.save_tasks()
                print("Задача удалена!")
            else:
                print("Такой задачи нет в списке.")


manager = TaskManager()

while True:
    print("===== МЕНЕДЖЕР ЗАДАЧ =====")
    print("1. Показать все задачи")
    print("2. Показать счёт выполненных/невыполненных задач")
    print("3. Добавить задачу")
    print("4. Выполнить задачу")
    print("5. Переименовать задачу")
    print("6. Удалить задачу")
    print("7. Выход")

    choice = input("Ваш выбор: ")

    if choice == "1":
        manager.show_tasks()
    elif choice == "2":
        manager.counter_tasks()
    elif choice == "3":
        name = input("Введите задачу: ")
        status = "Не выполнено"
        manager.add_task(name, status)
    elif choice == "4":
        manager.task_completed()
    elif choice == "5":
        manager.rename_task()
    elif choice == "6":
        manager.del_task()
    elif choice == "7":
        break
    else:
        print("Неверная команда!")