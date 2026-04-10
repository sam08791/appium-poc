# conftest.py
# -------------------------------------------------------
# Shared Pytest fixtures: spins up / tears down the
# Appium driver for every test session.
# -------------------------------------------------------

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from config.capabilities import APPIUM_SERVER_URL, ANDROID_CAPABILITIES


def pytest_addoption(parser):
    parser.addoption(
        "--platform-version",
        action="store",
        default=None,
        help="Override Android platform version (e.g. '11.0', '13.0')",
    )
    parser.addoption(
        "--device-name",
        action="store",
        default=None,
        help="Override AVD / device name (e.g. 'Pixel_6_API_33')",
    )


@pytest.fixture(scope="session")
def driver(request):
    """
    Session-scoped Appium WebDriver fixture.
    One driver is created for the full test run and quit at the end.
    """
    caps = dict(ANDROID_CAPABILITIES)

    # Allow CLI overrides so you can target different emulators without
    # editing the config file.
    platform_version = request.config.getoption("--platform-version")
    device_name = request.config.getoption("--device-name")
    if platform_version:
        caps["appium:platformVersion"] = platform_version
    if device_name:
        caps["appium:deviceName"] = device_name

    options = UiAutomator2Options()
    options.load_capabilities(caps)

    print(f"\n[conftest] Connecting to Appium at {APPIUM_SERVER_URL} …")
    _driver = webdriver.Remote(APPIUM_SERVER_URL, options=options)
    _driver.implicitly_wait(10)
    print("[conftest] Driver ready ✓")

    yield _driver

    print("\n[conftest] Quitting driver …")
    _driver.quit()
