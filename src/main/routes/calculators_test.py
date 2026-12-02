from flask import Flask
from pytest import mark

from src.main.routes.calculator_view import calculator_view
from src.main.server.server import app


@mark.parametrize("path", ["/calculator/4", "/calculator_4"])
def test_calculator_4_post(path):
    response = app.test_client().post(path, json={"numbers": [2, 3]})

    assert response.status_code == 200
    assert response.json == {"data": {"Calculator": 4, "result": 2.5}}


def test_calculator_4_malformed_json():
    response = app.test_client().post(
        "/calculator/4", data='{"numbers":', content_type="application/json"
    )

    assert response.status_code == 400
    assert response.json["error"]["name"] == "BadRequest"


def test_calculator_4_empty_list():
    response = app.test_client().post("/calculator/4", json={"numbers": []})

    assert response.status_code == 422
    assert response.json["error"]["name"] == "UnprocessableEntity"


def test_calculator_4_disallows_get():
    assert app.test_client().get("/calculator/4").status_code == 405


def test_view_supports_an_extra_calculator():
    class Calculator5:
        def calculate(self, request):
            return {"data": {"Calculator": 5, "result": sum(request.json["numbers"])}}

    test_app = Flask(__name__)
    test_app.add_url_rule("/calculator/5", view_func=calculator_view(Calculator5), methods=["POST"])

    response = test_app.test_client().post("/calculator/5", json={"numbers": [2, 3]})
    assert response.status_code == 200
    assert response.json == {"data": {"Calculator": 5, "result": 5}}
