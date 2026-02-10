Feature: SauceDemo Purchase Flow

    Scenario: User can login and add a product to the cart
        Given the user navigates to "https://www.saucedemo.com/"
        When the user logs in with "standard_user" and "secret_sauce"
        And adds the "Sauce Labs Backpack" to the cart
        Then the cart badge should show "1"