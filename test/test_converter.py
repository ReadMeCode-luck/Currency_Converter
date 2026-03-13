import pytest
from currency_converter import CurrencyConverter


class TestCreation:
    def test_create_valid_converter(self):
        converter = CurrencyConverter(rate=75.5, commission_precent=1.0, min_amount=10, max_amount=1000)
        assert converter.rate == 75.5
        assert converter.commission_precent == 1.0
        assert converter.min_amount == 10
        assert converter.max_amount == 1000


    def test_rate_must_be_positive(self):
        with pytest.raises(ValueError, match='Курс должен быть положительным'):
            CurrencyConverter(rate=0)
        with pytest.raises(ValueError, match='Курс должен быть положительным'):
            CurrencyConverter(rate=-5)


    def test_commission_cannot_be_negative(self):
        with pytest.raises(ValueError, match='Комиссия не может быть отрицательной'):
            CurrencyConverter(rate=1.0, commission_precent=-1)


    def test_min_amount_be_negative(self):
        with pytest.raises(ValueError, match='Минимальная сумма не может быть отрицательной'):
            CurrencyConverter(rate=1.0, commission_precent=0.0, min_amount=-100)


    def test_max_amount_greater_than_mim(self):
        with pytest.raises(ValueError, match='Максимальная сумма не может быть меньше минимальной'):
            CurrencyConverter(rate=1.0, commission_precent=0.0, min_amount=100, max_amount=50)


class TestAmountValidation:
    @pytest.fixture
    def converter(self):
        return CurrencyConverter(rate=1.0, min_amount=100, max_amount=1000)

    def test_valid_amounts(self, converter):
        assert converter.is_amount_valid(500) is True
        assert converter.is_amount_valid(100) is True
        assert converter.is_amount_valid(1000) is True

    def test_invalid_amounts(self, converter):
        assert converter.is_amount_valid(99) is False
        assert converter.is_amount_valid(1001) is False
        assert converter.is_amount_valid(-50) is False


class TestConversion:
    @pytest.fixture

    def converter(self):
        return CurrencyConverter(rate=75.5, commission_precent=1.0,
                                 min_amount=10, max_amount=1000)

    def test_conversion_without_commission(self):
        converter = CurrencyConverter(rate=75.5, commission_precent=0)
        result = converter.convert(100)
        assert result == 7550.0

    def test_conversion_with_commission(self, converter):
        result = converter.convert(100)
        assert result == 7474.5

    def test_conversion_with_min_max_limits(self):
        converter = CurrencyConverter(rate=1.0, commission_precent=0.0, min_amount=50, max_amount=500)

        result = converter.convert(100)
        assert result == 100.0

        with pytest.raises(ValueError, match='сумма недопустима'):
            converter.convert(30)

        with pytest.raises(ValueError, match='сумма недопустима'):
            converter.convert(600)

    def test_high_commission(self):
        converter = CurrencyConverter(rate=1.0, commission_precent=150)
        result = converter.convert(100)
        assert result == -50.0

    def test_edge_cases(self):
        c1 = CurrencyConverter(rate=2.5, commission_precent=0)
        assert c1.convert(10) == 25.0

        c2 = CurrencyConverter(rate=1e6)
        assert c2.convert(0.001) == 1000.0

        c3 = CurrencyConverter(rate=1.0, commission_precent=0.0, min_amount=0)
        assert c3.convert(0) == 0.0

    def test_precision(self):
        converter = CurrencyConverter(rate=1.0 / 3.0)
        result = converter.convert(1)
        assert abs(result - 0.3333333333333333) < 1e-10