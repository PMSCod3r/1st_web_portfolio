from playwright.sync_api import Page, expect

def test_whether_hidden_sidenav_links_are_focusable(page: Page):
    page.goto("http://127.0.0.1:5500/GitHub/1st_web_portfolio/index.html")
    page.keyboard.press("Tab")
    expect(page.locator("#navbar-about-link")).to_be_focused()
