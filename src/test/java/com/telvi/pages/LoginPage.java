package com.telvi.pages;

import io.appium.java_client.MobileBy;
import io.appium.java_client.MobileElement;
import io.appium.java_client.android.AndroidDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

public class LoginPage {
    private final AndroidDriver<MobileElement> driver;
    private final WebDriverWait wait;

    public LoginPage(AndroidDriver<MobileElement> driver, WebDriverWait wait) {
        this.driver = driver;
        this.wait = wait;
    }

    public void openLoginScreen() {
        wait.until(ExpectedConditions.elementToBeClickable(MobileBy.AccessibilityId("My Account"))).click();
        wait.until(ExpectedConditions.elementToBeClickable(MobileBy.id("com.telvi.tv2z:id/rl_sign_in"))).click();
    }

    public void enterCredentials(String subscriber, String activation) {
        MobileElement subscriberInput = (MobileElement) wait.until(
                ExpectedConditions.visibilityOfElementLocated(MobileBy.id("com.telvi.tv2z:id/et_s_number")));
        subscriberInput.clear();
        subscriberInput.sendKeys(subscriber);

        MobileElement activationInput = (MobileElement) wait.until(
                ExpectedConditions.visibilityOfElementLocated(MobileBy.id("com.telvi.tv2z:id/et_a_code")));
        activationInput.clear();
        activationInput.sendKeys(activation);
    }

    public void acceptTermsIfRequired() {
        MobileElement termsCheckbox = (MobileElement) wait.until(
                ExpectedConditions.elementToBeClickable(MobileBy.id("com.telvi.tv2z:id/cb_terms")));
        if (!Boolean.parseBoolean(termsCheckbox.getAttribute("checked"))) {
            termsCheckbox.click();
        }
    }

    public void submitLogin() {
        wait.until(ExpectedConditions.elementToBeClickable(MobileBy.id("com.telvi.tv2z:id/btn_sign_in"))).click();
    }

    public void login(String subscriber, String activation) {
        openLoginScreen();
        enterCredentials(subscriber, activation);
        acceptTermsIfRequired();
        submitLogin();
    }

    public boolean isLoginSuccessful() {
        wait.until(ExpectedConditions.elementToBeClickable(MobileBy.AccessibilityId("My Account"))).click();
        return !driver.findElements(MobileBy.xpath("//android.widget.TextView[@text='Sign out']")).isEmpty();
    }
}
