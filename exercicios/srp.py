class ApiConnection:
    def connect(self) -> None:
        print("Conexão simulada com a API de tarefas.")


class TaskRepository:
    def __init__(self) -> None:
        self.__tasks: dict[int, str] = {}
        self.__next_id = 1

    def create(self, title: str) -> int:
        task_id = self.__next_id
        self.__tasks[task_id] = title
        self.__next_id += 1
        return task_id

    def update(self, task_id: int, title: str) -> None:
        if task_id not in self.__tasks:
            raise KeyError(task_id)
        self.__tasks[task_id] = title

    def remove(self, task_id: int) -> None:
        del self.__tasks[task_id]

    def list_tasks(self) -> dict[int, str]:
        return self.__tasks.copy()


class NotificationSender:
    def send(self, message: str) -> None:
        print(f"Notificação - {message}")


class ReportGenerator:
    def generate(self, tasks: dict[int, str]) -> str:
        lines = [f"{task_id}. {title}" for task_id, title in tasks.items()]
        return "\n".join(lines) if lines else "Nenhuma tarefa cadastrada."


class ReportSender:
    def send(self, report: str) -> None:
        print(f"Relatório de tarefas\n{report}")


if __name__ == "__main__":
    ApiConnection().connect()

    tasks = TaskRepository()
    task_id = tasks.create("Estudar SOLID")
    tasks.update(task_id, "Praticar SRP e OCP")
    NotificationSender().send("Tarefa atualizada.")

    temporary_id = tasks.create("Tarefa provisória")
    tasks.remove(temporary_id)
    report = ReportGenerator().generate(tasks.list_tasks())
    ReportSender().send(report)
