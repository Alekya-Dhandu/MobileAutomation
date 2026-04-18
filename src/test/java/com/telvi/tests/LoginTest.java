package com.telvi.tests;

import com.telvi.base.BaseTest;
import com.telvi.pages.LoginPage;
import org.testng.Assert;
import org.testng.annotations.Test;

public class LoginTest extends BaseTest {

    @Test
    public void loginWithSubscriberCredentials() {
        LoginPage loginPage = new LoginPage(driver, wait);
        loginPage.login("8866", "8866");
        Assert.assertTrue(loginPage.isLoginSuccessful(), "Login failed: Sign out button not found on My Account screen");
    }
}
