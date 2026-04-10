# pages/calculator_page.py
# -------------------------------------------------------
# Page-Object Model for the Android Calculator app.
# All element locators and interactions live here so
# tests stay clean and locator changes need one edit.
# -------------------------------------------------------

from appium.webdriver.common.appiumby import AppiumBy


class CalculatorPage:
    """
    Encapsulates interactions with the AOSP / Google Calculator app.

    Element IDs were captured from the stock AOSP Calculator (API 30 – 34).
    If your emulator uses a different Calculator build the IDs may differ –
    use `adb shell uiautomator dump` or Appium Inspector to re-capture them.
    """

    # ── Locators ──────────────────────────────────────────────────────────
    _DIGIT = "com.google.android.calculator:id/digit_{n}"   # 0-9
    _BTN_ADD = (AppiumBy.ACCESSIBILITY_ID, "plus")
    _BTN_SUB = (AppiumBy.ACCESSIBILITY_ID, "minus")
    _BTN_MUL = (AppiumBy.ACCESSIBILITY_ID, "times")
    _BTN_DIV = (AppiumBy.ACCESSIBILITY_ID, "divide")
    _BTN_EQ  = (AppiumBy.ACCESSIBILITY_ID, "equals")
    _BTN_CLR = (AppiumBy.ACCESSIBILITY_ID, "clear")
    _BTN_DEL = (AppiumBy.ACCESSIBILITY_ID, "delete")
    _RESULT  = (AppiumBy.ID, "com.google.android.calculator:id/result_final")
    _FORMULA = (AppiumBy.ID, "com.google.android.calculator:id/formula")

    def __init__(self, driver):
        self._driver = driver

    # ── Helpers ───────────────────────────────────────────────────────────
    def _digit_locator(self, n: int):
        return (AppiumBy.ID, self._DIGIT.format(n=n))

    def _tap(self, locator):
        self._driver.find_element(*locator).click()

    def enter_number(self, number: str):
        """Tap each digit character in the supplied string."""
        for ch in str(number):
            if ch.isdigit():
                self._tap(self._digit_locator(int(ch)))
            elif ch == ".":
                self._tap((AppiumBy.ACCESSIBILITY_ID, "point"))
            else:
                raise ValueError(f"Unsupported character in number: '{ch}'")
        return self

    # ── Actions ───────────────────────────────────────────────────────────
    def clear(self):
        self._tap(self._BTN_CLR)
        return self

    def add(self):
        self._tap(self._BTN_ADD)
        return self

    def subtract(self):
        self._tap(self._BTN_SUB)
        return self

    def multiply(self):
        self._tap(self._BTN_MUL)
        return self

    def divide(self):
        self._tap(self._BTN_DIV)
        return self

    def equals(self):
        self._tap(self._BTN_EQ)
        return self

    # ── Assertions / Getters ──────────────────────────────────────────────
    def get_result(self) -> str:
        """Return the displayed result text (stripped)."""
        return self._driver.find_element(*self._RESULT).text.strip()

    def get_formula(self) -> str:
        """Return the running formula / expression text."""
        return self._driver.find_element(*self._FORMULA).text.strip()
