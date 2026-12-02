from flask import Blueprint, jsonify
from src.errors.http_bad_request import HttpBadRequestError
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError
from src.main.factories.calculator4_factory import calculator4_factory
from src.main.factories.calculator3_factory import calculator3_factory
from src.main.factories.calculator2_factory import calculator2_factory
from src.main.factories.calculator1_factory import calculator1_factory
from src.main.routes.calculator_view import calculator_view


calc_route_bp = Blueprint("calc_routes", __name__)


calculator_4 = calculator_view(calculator4_factory)
calc_route_bp.add_url_rule("/calculator/1", "calculator_1", calculator_view(calculator1_factory), methods=["POST"])
calc_route_bp.add_url_rule("/calculator/2", "calculator_2", calculator_view(calculator2_factory), methods=["POST"])
calc_route_bp.add_url_rule("/calculator/3", "calculator_3", calculator_view(calculator3_factory), methods=["POST"])
calc_route_bp.add_url_rule("/calculator_4", "calculator_4", calculator_4, methods=["POST"])
calc_route_bp.add_url_rule("/calculator/4", "calculator_4", calculator_4, methods=["POST"])


@calc_route_bp.errorhandler(HttpBadRequestError)
@calc_route_bp.errorhandler(HttpUnprocessableEntityError)
def handle_calculator_error(error):
    return jsonify({"error": {"name": error.name, "message": error.message}}), error.status_code
