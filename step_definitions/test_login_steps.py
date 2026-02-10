import pytest
from pytest_bdd import scenario, given, when, then
from playwright.sync_api import Page, expect
import os

FEATURE_FILE = os.path.join(os.path.dirname(__file__), "../features/login_purchase.feature")

@scenario(FEATURE_FILE, 'User can login and add a product to the cart')
def test_purchase():
    pass

@given('the user navigates to "https://www.saucedemo.com/"')
def open_url(page: Page):
    page.goto("https://www.saucedemo.com/")

@when('the user logs in with "standard_user" and "secret_sauce"')
def login(page: Page):
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

@when('adds the "Sauce Labs Backpack" to the cart')
def add_to_cart(page: Page):
    page.click("button[data-test='add-to-cart-sauce-labs-backpack']")

@then('the cart badge should show "1"')
def verify_cart(page: Page):
    badge = page.locator(".shopping_cart_badge")
    expect(badge).to_have_text("1")