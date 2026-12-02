from pytest import approx, mark, raises

from src.errors.http_bad_request import HttpBadRequestError
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError

from .calculator_4 import Calculator4


class MockRequest:
    def __init__(self, body):
        self.body = body

    def get_json(self, silent=False):
        return self.body


@mark.parametrize(("numbers", "expected"), [
    ([10, 20, 30], 20),
    ([-3, 2.5, 4], 7 / 6),
    ([5], 5),
    ([1e308, 1e308], 1e308),
])
def test_calculate_mean(numbers, expected):
    response = Calculator4().calculate(MockRequest({"numbers": numbers}))

    assert response == {"data": {"Calculator": 4, "result": approx(expected)}}


@mark.parametrize("body", [None, [], {}, {"number": 5}])
def test_invalid_body(body):
    with raises(HttpBadRequestError):
        Calculator4().calculate(MockRequest(body))


@mark.parametrize("numbers", [None, 12, [], ["2"], [True], [float("inf")], [float("nan")]])
def test_invalid_numbers(numbers):
    with raises(HttpUnprocessableEntityError):
        Calculator4().calculate(MockRequest({"numbers": numbers}))
