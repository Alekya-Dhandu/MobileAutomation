# Mobile Automation Project

This project contains Appium automation scripts for Android app testing.

## Prerequisites

- Python 3.x installed
- Android device connected with USB debugging enabled
- Appium server installed and running
- Android SDK with adb configured

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Start the Appium server:
   ```
   appium
   ```
   Or if using npx:
   ```
   npx appium
   ```

3. Ensure your Android device is connected and authorized:
   ```
   adb devices
   ```

## Running the Automation

### Python Appium script
To launch the app and perform login automation:
```
python launch_app.py
```

### Java + TestNG Appium test
Run the Java TestNG script with Maven:
```
mvn test
```

This will execute the `AppiumLoginTest` in `src/test/java/AppiumLoginTest.java`.

This script will:
- Launch the app
- Click "My Account"
- Click "Login"
- Enter subscriber name: 8866
- Enter activation code: 8866
- Check the terms and conditions checkbox
- Click "Sign In"

## Notes

- Update the locators in `launch_app.py` if the actual app UI elements differ (e.g., text, IDs, classes).
- The script assumes specific text labels and element order; inspect the app with Appium Inspector if needed to adjust selectors.
- Add more automation steps in the `automate_login()` function as required.