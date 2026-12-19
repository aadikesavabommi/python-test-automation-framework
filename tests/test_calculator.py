import pytest

from utils.data_loader import load_test_data


test_data = load_test_data("calculator_data.json")


@pytest.mark.regression
class TestCalculator:

    @pytest.mark.smoke
    @pytest.mark.parametrize("a,b,expected", test_data["add"])
    def test_add(self, calculator, a, b, expected):
        assert calculator.add(a, b) == pytest.approx(expected)

    @pytest.mark.parametrize("a,b,expected", test_data["subtract"])
    def test_subtract(self, calculator, a, b, expected):
        assert calculator.subtract(a, b) == pytest.approx(expected)

    @pytest.mark.smoke
    @pytest.mark.parametrize("a,b,expected", test_data["multiply"])
    def test_multiply(self, calculator, a, b, expected):
        assert calculator.multiply(a, b) == pytest.approx(expected)

    @pytest.mark.smoke
    @pytest.mark.parametrize("a,b,expected", test_data["divide"])
    def test_divide(self, calculator, a, b, expected):
        assert calculator.divide(a, b) == pytest.approx(expected)

    @pytest.mark.parametrize("a,b,expected", test_data["power"])
    def test_power(self, calculator, a, b, expected):
        assert calculator.power(a, b) == pytest.approx(expected)

    @pytest.mark.parametrize("a,b,expected", test_data["modulo"])
    def test_modulo(self, calculator, a, b, expected):
        assert calculator.modulo(a, b) == pytest.approx(expected)

    @pytest.mark.parametrize("a", test_data["divide_by_zero"])
    def test_divide_by_zero(self, calculator, a):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calculator.divide(a, 0)

    @pytest.mark.parametrize("a", test_data["modulo_by_zero"])
    def test_modulo_by_zero(self, calculator, a):
        with pytest.raises(ValueError, match="Cannot perform modulo by zero"):
            calculator.modulo(a, 0)