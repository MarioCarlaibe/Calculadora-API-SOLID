from abc import ABC, abstractmethod


class Exame(ABC):
    @abstractmethod
    def verificar_condicoes(self) -> bool:
        pass


class ExameSangue(Exame):
    def __init__(self, amostra_apta: bool) -> None:
        self.__amostra_apta = amostra_apta

    def verificar_condicoes(self) -> bool:
        return self.__amostra_apta


class ExameRaioX(Exame):
    def __init__(self, imagem_legivel: bool) -> None:
        self.__imagem_legivel = imagem_legivel

    def verificar_condicoes(self) -> bool:
        return self.__imagem_legivel


class AprovaExame:
    def aprovar_solicitacao_exame(self, exame: Exame) -> bool:
        return exame.verificar_condicoes()


if __name__ == "__main__":
    aprovador = AprovaExame()
    for nome, exame in [("Exame sanguíneo", ExameSangue(True)), ("Raio-X", ExameRaioX(False))]:
        aprovado = aprovador.aprovar_solicitacao_exame(exame)
        situacao = "aprovado" if aprovado else "reprovado"
        print(f"{nome} {situacao}!")
