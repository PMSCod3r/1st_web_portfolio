from pathlib import Path
from playwright.sync_api import Page, expect

def test_whether_hidden_sidenav_links_are_focusable(page: Page):
    index_path = Path(__file__).resolve().parents[1] / "index.html"
    page.goto(index_path.as_uri())
    page.keyboard.press("Tab")

    print(page.evaluate("document.activeElement.outterHTML"))
    print(page.evaluate("document.activeElement.parentElement.id"))
    
    expect(page.locator("#navbar-about-link")).to_be_focused()