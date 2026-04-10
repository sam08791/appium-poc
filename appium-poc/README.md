# Appium POC — Android Calculator (Pytest + UiAutomator2)

A minimal but production-structured Appium proof-of-concept targeting the
Android Calculator app on a local emulator.

---

## Project Structure

```
appium-poc/
├── config/
│   └── capabilities.py      # Appium caps (edit platformVersion / deviceName here)
├── pages/
│   └── calculator_page.py   # Page-Object Model for Calculator
├── tests/
│   └── test_calculator.py   # Parameterised test cases (add/sub/mul/div + edge cases)
├── reports/                 # Auto-generated HTML report lands here
├── conftest.py              # Session-scoped driver fixture
├── pytest.ini               # Pytest config
└── requirements.txt
```

---

## Prerequisites

| Tool | Version tested | Install |
|------|---------------|---------|
| Python | 3.9 – 3.12 | https://python.org |
| Node.js | 18 + | https://nodejs.org |
| Appium | 2.x | `npm install -g appium` |
| UiAutomator2 driver | latest | `appium driver install uiautomator2` |
| Android Studio + SDK | latest | https://developer.android.com/studio |
| Java (JDK) | 11 or 17 | Required by UiAutomator2 |

### Android SDK environment variables (add to `~/.bashrc` or `~/.zshrc`)

```bash
export ANDROID_HOME=$HOME/Android/Sdk        # macOS/Linux
# Windows: set ANDROID_HOME=%LOCALAPPDATA%\Android\Sdk

export PATH=$PATH:$ANDROID_HOME/platform-tools
export PATH=$PATH:$ANDROID_HOME/emulator
```

---

## One-time Setup

```bash
# 1. Clone / unzip this folder, then:
cd appium-poc

# 2. Create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install Python dependencies
pip install -r requirements.txt

# 4. Install Appium UiAutomator2 driver (if not already done)
appium driver install uiautomator2
```

---

## Create an Android Virtual Device (AVD)

1. Open **Android Studio → Device Manager → Create Device**
2. Choose a phone profile (e.g., Pixel 6)
3. Select a system image — **API 33 (Android 13)** recommended
4. Name it something memorable (e.g., `Pixel_6_API_33`)
5. Click **Finish**

> **Note:** The Calculator app package is `com.google.android.calculator`
> on Google-Play-enabled images. On pure AOSP images it may be
> `com.android.calculator2`. Adjust `appium:appPackage` / `appium:appActivity`
> in `config/capabilities.py` accordingly.

---

## Running the Tests

### Step 1 — Boot your emulator

```bash
emulator -avd Pixel_6_API_33          # or start from Android Studio
```

Wait until it is fully booted (home screen visible).

### Step 2 — Start Appium server (separate terminal)

```bash
appium --relaxed-security
```

You should see: `Appium REST http interface listener started on 0.0.0.0:4723`

### Step 3 — Run tests

```bash
# Activate venv first if not already active
source .venv/bin/activate

# Default run (uses caps from config/capabilities.py)
pytest

# Override device / platform version via CLI
pytest --device-name="Pixel_6_API_33" --platform-version="13.0"

# Run a specific test class
pytest tests/test_calculator.py::TestAddition -v

# Run a single test
pytest tests/test_calculator.py::TestDivision::test_division[6-4-1.5] -v
```

HTML report is written to `reports/report.html` automatically.

---

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `Connection refused` on Appium | Make sure `appium` server is running on port 4723 |
| `No device found` | Check `adb devices` — emulator should be listed |
| `App not found` | Verify `appium:appPackage` in `capabilities.py` with `adb shell pm list packages \| grep calc` |
| `Element not found` | Run **Appium Inspector** to re-capture locators for your specific emulator image |
| `ANDROID_HOME not set` | Export env var (see Prerequisites section above) |

---

## Extending the POC

- Add a new test class in `tests/test_calculator.py` following the existing pattern.
- Add new page interactions in `pages/calculator_page.py`.
- For a different app, duplicate `capabilities.py` and create a new Page Object.
- Plug in **Allure** (`pip install allure-pytest`) and replace `--html` with `--alluredir=reports/allure` for richer reports.
