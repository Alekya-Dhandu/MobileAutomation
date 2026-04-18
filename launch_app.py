from appium import webdriver
from appium.webdriver.common.mobileby import MobileBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Desired capabilities for the Android device and app
desired_caps = {
    'platformName': 'Android',
    'platformVersion': '11.0',  # Replace with your device's Android version
    'deviceName': 'R9PT2034QTP',  # Your device ID
    'automationName': 'UiAutomator2',
    'appPackage': 'com.telvi.tv2z',
    'appActivity': 'com.studio.android.presentation.activities.SplashActivity',
    'noReset': True,  # Don't reset app state between sessions
    'newCommandTimeout': 300,
}

# Appium server URL (assuming it's running on localhost:4723)
appium_server_url = 'http://localhost:4723/wd/hub'

def automate_login():
    """
    Launches the Android app and performs login automation.
    """
    try:
        # Initialize the Appium driver
        driver = webdriver.Remote(appium_server_url, desired_caps)

        # Wait for the app to load
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("My Account")'))  # Wait for My Account button
        )

        print("App launched successfully!")

        # Find and click the "My Account" button
        my_account_button = driver.find_element(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("My Account")')
        my_account_button.click()
        print("Clicked My Account")

        # Wait for login option and click "Login"
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((MobileBy.ID, 'com.telvi.tv2z:id/rl_sign_in'))
        )
        login_button = driver.find_element(MobileBy.ID, 'com.telvi.tv2z:id/rl_sign_in')
        login_button.click()
        print("Clicked Login")

        # Wait for login form to appear
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((MobileBy.ID, 'com.telvi.tv2z:id/et_s_number'))  # Wait for subscriber name input
        )

        # Find input fields
        subscriber_input = driver.find_element(MobileBy.ID, 'com.telvi.tv2z:id/et_s_number')
        activation_input = driver.find_element(MobileBy.ID, 'com.telvi.tv2z:id/et_a_code')

        # Enter subscriber name
        subscriber_input.clear()
        subscriber_input.send_keys("8866")
        print("Entered subscriber name: 8866")

        # Enter activation code
        activation_input.clear()
        activation_input.send_keys("8866")
        print("Entered activation code: 8866")

        # Find and check the terms and conditions checkbox
        terms_checkbox = driver.find_element(MobileBy.ID, 'com.telvi.tv2z:id/cb_terms')
        if not terms_checkbox.is_selected():
            terms_checkbox.click()
            print("Checked Terms and Conditions")

        # Find and click the "Sign In" button
        sign_in_button = driver.find_element(MobileBy.ID, 'com.telvi.tv2z:id/btn_sign_in')
        sign_in_button.click()
        print("Clicked Sign In")

        # Wait a bit to see the result
        time.sleep(5)

        # Close the driver
        driver.quit()
        print("Automation completed")

    except Exception as e:
        print(f"Error during automation: {e}")

if __name__ == "__main__":
    automate_login()