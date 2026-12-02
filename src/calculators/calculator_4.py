from statistics import mean

from flask import Request

from src.calculators.numbers_validator import NumbersValidator
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError


class Calculator4:
    def __init__(self, validator: NumbersValidator | None = None) -> None:
        self.__validator = validator if validator is not None else NumbersValidator()

    def calculate(self, request: Request) -> dict:
        numbers = self.__validator.validate(request.get_json(silent=True))
        result = self.__calculate_mean(numbers)
        return {"data": {"Calculator": 4, "result": result}}

    def __calculate_mean(self, numbers: list[int | float]) -> int | float:
        try:
            return mean(numbers)
        except OverflowError as error:
            raise HttpUnprocessableEntityError("A média está fora do intervalo suportado.") from error

