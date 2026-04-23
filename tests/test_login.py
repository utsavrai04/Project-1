from playwright.sync_api import expect


def test_login(page):
    page.goto("/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("You logged into a secure area!")).to_be_visible()


def test_username(page):
    page.goto("/login")
    page.fill("#username", "wronguser")
    page.fill("#password", "SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Your username is invalid!")).to_be_visible()


def test_password(page):
    page.goto("/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "wrongpassword")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Your password is invalid!")).to_be_visible()


def test_logout(page):
    page.goto("/login")
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("link", name="Logout").click()
    expect(page.get_by_role("button", name="Login")).to_be_visible()



def test_failure_screenshot(page):
    page.goto("/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Wrong Text")).to_be_visible()