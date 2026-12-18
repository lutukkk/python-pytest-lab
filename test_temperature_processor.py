"""
Лабораторна робота № 9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматизоване тестування ПЗ з використанням Pytest
Варіант: 1
Виконав:Литовченко Д.О.
Група:СУ-52
Форма навчання:<денна
"""

import pytest

from temperature_processor import TemperatureProcessor


# =====================================================================
# Завдання 2.1. Базові тести


def test_basic_functionality():
    processor = TemperatureProcessor(10, 30)
    result = processor.process_sensor_data(25)
    assert result == 25.0
    assert isinstance(result, float)


# =====================================================================
# Завдання 2.2. Перевірка винятків


def test_invalid_type_raises_error():
    processor = TemperatureProcessor(10, 30)
    with pytest.raises(TypeError):
        processor.process_sensor_data("двадцять")


def test_invalid_value_raises_error():
    processor = TemperatureProcessor(10, 30)
    with pytest.raises(ValueError):
        processor.process_sensor_data(-300)


# =====================================================================
# Завдання 2.3. Параметризація


@pytest.mark.parametrize(
    "input_value, expected_result",
    [
        (0, 32),
        (100, 212),
        (-40, -40),
        (37, 98.6),
    ],
)
def test_with_parametrize(input_value, expected_result):
    processor = TemperatureProcessor(10, 30)
    assert processor.celsius_to_fahrenheit(input_value) == pytest.approx(
        expected_result
    )


# =====================================================================
# Завдання 2.4. Використання фікстур


@pytest.fixture
def climate_processor():
    """Фікстура: готовий об'єкт TemperatureProcessor з діапазоном 15–25 °C"""
    return TemperatureProcessor(min_temp=15, max_temp=25)


def test_scenario_1_with_fixture(climate_processor):
    """Перевірка обігріву: температура нижча за мінімум"""
    assert climate_processor.get_relay_status(10) == "HEATER_ON"


def test_scenario_2_with_fixture(climate_processor):
    """Перевірка охолодження: температура вища за максимум"""
    assert climate_processor.get_relay_status(30) == "COOLER_ON"


def test_scenario_3_with_fixture(climate_processor):
    """Перевірка стану спокою: температура в нормі"""
    assert climate_processor.get_relay_status(20) == "OFF"
