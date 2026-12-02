from .ocp import AprovaExame, Exame, ExameRaioX, ExameSangue
from .srp import NotificationSender, ReportGenerator, ReportSender, TaskRepository


def test_task_repository_and_report():
    tasks = TaskRepository()
    task_id = tasks.create("Estudar SOLID")
    removed_id = tasks.create("Tarefa provisória")
    tasks.update(task_id, "Praticar SRP")
    tasks.remove(removed_id)

    assert tasks.list_tasks() == {task_id: "Praticar SRP"}
    assert ReportGenerator().generate(tasks.list_tasks()) == f"{task_id}. Praticar SRP"


def test_notification_and_report_are_sent_separately(capsys):
    NotificationSender().send("Tarefa criada.")
    assert capsys.readouterr().out == "Notificação - Tarefa criada.\n"

    ReportSender().send("1. Estudar SOLID")
    assert capsys.readouterr().out == "Relatório de tarefas\n1. Estudar SOLID\n"


def test_exam_approver_accepts_an_extension():
    class ExameUltrassom(Exame):
        def verificar_condicoes(self) -> bool:
            return True

    aprovador = AprovaExame()
    assert aprovador.aprovar_solicitacao_exame(ExameSangue(True)) is True
    assert aprovador.aprovar_solicitacao_exame(ExameRaioX(False)) is False
    assert aprovador.aprovar_solicitacao_exame(ExameUltrassom()) is True
