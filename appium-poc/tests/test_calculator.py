# tests/test_calculator.py
# -------------------------------------------------------
# Appium POC – Android Calculator smoke tests
# Run: pytest tests/ -v --html=reports/report.html
# -------------------------------------------------------

import pytest
from pages.calculator_page import CalculatorPage


@pytest.fixture(autouse=True)
def reset_calculator(driver):
    """
    Before each test: bring the app to foreground and clear any
    previous calculation so tests don't bleed into each other.
    """
    driver.activate_app("com.google.android.calculator")
    page = CalculatorPage(driver)
    page.clear()
    yield
    # (teardown handled by session-scoped driver fixture in conftest)


# ── Basic arithmetic ──────────────────────────────────────────────────────

class TestAddition:
    @pytest.mark.parametrize("a, b, expected", [
        ("2",  "3",  "5"),
        ("10", "20", "30"),
        ("0",  "0",  "0"),
        ("99", "1",  "100"),
    ])
    def test_addition(self, driver, a, b, expected):
        page = CalculatorPage(driver)
        page.enter_number(a).add().enter_number(b).equals()
        assert page.get_result() == expected, (
            f"Expected {a}+{b}={expected}, got {page.get_result()}"
        )


class TestSubtraction:
    @pytest.mark.parametrize("a, b, expected", [
        ("9",  "4",  "5"),
        ("50", "30", "20"),
        ("10", "10", "0"),
    ])
    def test_subtraction(self, driver, a, b, expected):
        page = CalculatorPage(driver)
        page.enter_number(a).subtract().enter_number(b).equals()
        assert page.get_result() == expected


class TestMultiplication:
    @pytest.mark.parametrize("a, b, expected", [
        ("3",  "4",  "12"),
        ("7",  "8",  "56"),
        ("10", "0",  "0"),
    ])
    def test_multiplication(self, driver, a, b, expected):
        page = CalculatorPage(driver)
        page.enter_number(a).multiply().enter_number(b).equals()
        assert page.get_result() == expected


class TestDivision:
    @pytest.mark.parametrize("a, b, expected", [
        ("10", "2", "5"),
        ("81", "9", "9"),
        ("6",  "4", "1.5"),
    ])
    def test_division(self, driver, a, b, expected):
        page = CalculatorPage(driver)
        page.enter_number(a).divide().enter_number(b).equals()
        assert page.get_result() == expected


# ── Edge-case tests ───────────────────────────────────────────────────────

class TestEdgeCases:
    def test_clear_resets_display(self, driver):
        """After clearing, the result / formula area should be empty."""
        page = CalculatorPage(driver)
        page.enter_number("5").add().enter_number("5").clear()
        # After clear the formula field should be empty
        assert page.get_formula() == ""

    def test_chained_operations(self, driver):
        """2 + 3 + 5 = 10  (tests that intermediate results are accumulated)"""
        page = CalculatorPage(driver)
        page.enter_number("2").add().enter_number("3").add().enter_number("5").equals()
        assert page.get_result() == "10"
