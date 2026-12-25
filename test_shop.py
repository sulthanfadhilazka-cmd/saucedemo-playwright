from playwright.sync_api import Page, expect

def test_checkout(page: Page):
    # 1. Login
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    # 2. Add product to cart
    product = page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack")
    product.get_by_role("button", name="Add to cart").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    # 3. Open shopping cart
    page.locator(".shopping_cart_link").click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    # 4. Verify cart details
    item = page.locator(".cart_item")
    expect(item.locator(".inventory_item_name")).to_have_text("Sauce Labs Backpack")
    expect(item.locator(".cart_quantity")).to_have_text("1")
    expect(item.locator(".inventory_item_price")).to_have_text("$29.99")
    # 5. Proceed to checkout
    page.get_by_role("button", name="Checkout").click()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")