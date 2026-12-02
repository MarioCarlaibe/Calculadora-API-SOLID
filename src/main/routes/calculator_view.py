from flask import jsonify, request


def calculator_view(factory):
    def view():
        calculator = factory()
        result = calculator.calculate(request)
        return jsonify(result), 200

    return view
