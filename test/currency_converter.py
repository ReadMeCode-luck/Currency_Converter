from dataclasses import dataclass

@dataclass

class CurrencyConverter:

    rate: float
    commission_precent: float = 0.0
    min_amount: float = 0.0
    max_amount: float = float('inf')

    def __post_init__(self):

        if self.rate <= 0:
            raise ValueError(f'Курс должен быть положительным, получено: {self.rate}')

        if self.commission_precent < 0:
            raise ValueError(f'Комиссия не может быть отрицательной, получено: {self.commission_precent}')

        if self.min_amount < 0:
            raise ValueError(f'Минимальная сумма не может быть отрицательной, получено: {self.min_amount}')

        if self.max_amount < 0:
            raise ValueError(f'Максимум({self.max_amount}) меньше минимума ({self.min_amount})')

        if self.max_amount < self.min_amount:
            raise ValueError('Максимальная сумма не может быть меньше минимальной')

    def is_amount_valid(self, amount):
            return self.min_amount <= amount <= self.max_amount

    def convert(self, amount):
            if not self.is_amount_valid(amount):
                raise ValueError(
                    f'Сумма {amount} недопустима'
                    f'Разрешенный диапазон [{self.min_amount}, {self.max_amount}]'
                )

            commission = amount * (self.commission_precent / 100)
            amount_after_commission = amount - commission
            result = amount_after_commission * self.rate
            return result