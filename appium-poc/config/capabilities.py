# config/capabilities.py
# -------------------------------------------------------
# Appium desired capabilities for Android Emulator POC
# Target: Android Calculator app (pre-installed on AOSP)
# -------------------------------------------------------

APPIUM_SERVER_URL = "http://127.0.0.1:4723"

ANDROID_CAPABILITIES = {
    "platformName": "Android",
    "appium:automationName": "UiAutomator2",
    "appium:deviceName": "Android Emulator",     # matches your AVD name
    "appium:platformVersion": "13.0",            # change to match your emulator API level
    "appium:appPackage": "com.google.android.calculator",
    "appium:appActivity": "com.android.calculator2.Calculator",
    "appium:noReset": True,
    "appium:newCommandTimeout": 120,
    "appium:autoGrantPermissions": True,
}
