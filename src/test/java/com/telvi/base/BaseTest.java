package com.telvi.base;

import io.appium.java_client.MobileElement;
import io.appium.java_client.android.AndroidDriver;
import io.appium.java_client.service.local.AppiumDriverLocalService;
import io.appium.java_client.service.local.AppiumServiceBuilder;
import io.appium.java_client.service.local.flags.GeneralServerFlag;
import org.openqa.selenium.remote.DesiredCapabilities;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.annotations.AfterSuite;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.BeforeSuite;

import java.io.File;
import java.util.HashMap;
import java.util.Map;

public abstract class BaseTest {
    protected AndroidDriver<MobileElement> driver;
    protected WebDriverWait wait;
    private static AppiumDriverLocalService appiumService;

    @BeforeSuite
    public void startAppiumServer() {
        String appiumJs = System.getenv("APPDATA")
                + "/npm/node_modules/appium/build/lib/main.js";
        Map<String, String> env = new HashMap<>(System.getenv());
        env.putIfAbsent("ANDROID_HOME", System.getProperty("user.home") + "/AppData/Local/Android/Sdk");
        env.putIfAbsent("ANDROID_SDK_ROOT", env.get("ANDROID_HOME"));

        appiumService = new AppiumServiceBuilder()
                .withAppiumJS(new File(appiumJs))
                .withIPAddress("127.0.0.1")
                .usingPort(4723)
                .withArgument(GeneralServerFlag.BASEPATH, "/wd/hub")
                .withEnvironment(env)
                .build();
        appiumService.start();
    }

    @BeforeMethod
    public void setUp() {
        DesiredCapabilities caps = new DesiredCapabilities();
        caps.setCapability("platformName", "Android");
        caps.setCapability("automationName", "UiAutomator2");
        caps.setCapability("deviceName", "R9PT2034QTP");
        caps.setCapability("appPackage", "com.telvi.tv2z");
        caps.setCapability("appActivity", "com.studio.android.presentation.activities.SplashActivity");
        caps.setCapability("appWaitActivity", "com.studio.android.presentation.activities.HomeActivity");
        caps.setCapability("appWaitDuration", 60000);
        caps.setCapability("noReset", true);
        caps.setCapability("newCommandTimeout", 300);

        driver = new AndroidDriver<>(appiumService.getUrl(), caps);
        wait = new WebDriverWait(driver, 60);
    }

    @AfterMethod
    public void tearDown() {
        if (driver != null) {
            driver.quit();
        }
    }

    @AfterSuite
    public void stopAppiumServer() {
        if (appiumService != null && appiumService.isRunning()) {
            appiumService.stop();
        }
    }
}
