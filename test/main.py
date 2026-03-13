from currency_converter import CurrencyConverter

def main():
    """Пример использования конвертера."""

    # Создаем конвертер для доллара в евро
    # Курс: 1 USD = 0.92 EUR, комиссия 1%, минимум 10 USD
    converter = CurrencyConverter(rate=0.92, commission_percent=1.0,
                                  min_amount=10, max_amount=1000)

    try:
        # Конвертируем 100 USD
        result = converter.convert(100)
        print(f"100 USD -> {result:.2f} EUR (с учетом комиссии 1%)")

        # Пробуем с маленькой суммой
        result = converter.convert(5)
        print(f"5 USD -> {result:.2f} EUR")
    except ValueError as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()