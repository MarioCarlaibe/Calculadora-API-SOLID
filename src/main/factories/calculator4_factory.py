from src.calculators.calculator_4 import Calculator4
from src.calculators.numbers_validator import NumbersValidator


def calculator4_factory():
    return Calculator4(NumbersValidator())
