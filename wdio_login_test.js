const { remote } = require('webdriverio');

(async () => {
    const driver = await remote({
        path: '/wd/hub',
        port: 4723,
        capabilities: {
            platformName: 'Android',
            automationName: 'UiAutomator2',
            deviceName: 'R9PT2034QTP',
            appPackage: 'com.telvi.tv2z',
            appActivity: 'com.studio.android.presentation.activities.SplashActivity',
            noReset: true,
            newCommandTimeout: 300,
        },
    });

    try {
        // Wait for app and My Account tab to appear
        const accountTab = await driver.$('~My Account');
        await accountTab.waitForExist({ timeout: 15000 });
        await accountTab.click();
        console.log('Clicked My Account');

        // Wait for the login button to appear and click it
        const loginButton = await driver.$('android=new UiSelector().resourceId("com.telvi.tv2z:id/rl_sign_in")');
        await loginButton.waitForExist({ timeout: 10000 });
        await loginButton.click();
        console.log('Clicked Login');

        // Fill in credentials
        const subscriberInput = await driver.$('android=new UiSelector().resourceId("com.telvi.tv2z:id/et_s_number")');
        await subscriberInput.waitForExist({ timeout: 10000 });
        await subscriberInput.setValue('8866');
        console.log('Entered subscriber name');

        const activationInput = await driver.$('android=new UiSelector().resourceId("com.telvi.tv2z:id/et_a_code")');
        await activationInput.waitForExist({ timeout: 10000 });
        await activationInput.setValue('8866');
        console.log('Entered activation code');

        const termsCheckbox = await driver.$('android=new UiSelector().resourceId("com.telvi.tv2z:id/cb_terms")');
        await termsCheckbox.waitForExist({ timeout: 10000 });
        if (!(await termsCheckbox.getAttribute('checked') === 'true')) {
            await termsCheckbox.click();
            console.log('Checked Terms and Conditions');
        }

        const signInButton = await driver.$('android=new UiSelector().resourceId("com.telvi.tv2z:id/btn_sign_in")');
        await signInButton.waitForExist({ timeout: 10000 });
        await signInButton.click();
        console.log('Clicked Sign In');

        // Optional: wait for a post-login element to confirm success
        await driver.pause(5000);
        console.log('Login flow completed');
    } catch (error) {
        console.error('Test failed:', error);
    } finally {
        await driver.deleteSession();
    }
})();
