from math import isfinite

from src.errors.http_bad_request import HttpBadRequestError
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError


class NumbersValidator:
    def validate(self, body: object) -> list[int | float]:
        if not isinstance(body, dict) or "numbers" not in body:
            raise HttpBadRequestError('Envie um objeto JSON com o campo "numbers".')

        numbers = body["numbers"]
        if not isinstance(numbers, list) or not numbers:
            raise HttpUnprocessableEntityError('"numbers" deve ser uma lista não vazia.')

        for number in numbers:
            if type(number) not in (int, float):
                raise HttpUnprocessableEntityError('"numbers" deve conter apenas números finitos.')
            if isinstance(number, float) and not isfinite(number):
                raise HttpUnprocessableEntityError('"numbers" deve conter apenas números finitos.')

        return numbers
