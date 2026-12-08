"""Worker-visible mobile behaviour through a real browser and HTTP server."""

import re

import pytest
from playwright.sync_api import expect


def test_worker_finds_and_updates_case(page, sign_in, capture):
    sign_in()
    page.get_by_role("textbox", name="Search cases").fill("Browser Alex")
    page.get_by_role("textbox", name="Search cases").press("Enter")
    page.get_by_role("link", name=re.compile("Browser Alex Example")).click()
    expect(page.get_by_role("heading", name="Browser Alex Example", exact=True)).to_be_visible()
    capture(
        "case-before-edit", page.get_by_role("button", name="Save personal details", exact=True)
    )
    page.get_by_label("Phone", exact=True).fill("07700 900123")
    with page.expect_navigation(wait_until="domcontentloaded"):
        page.get_by_role("button", name="Save personal details", exact=True).click()
    expect(page.get_by_label("Phone", exact=True)).to_have_value("07700 900123")
    page.reload()
    expect(page.get_by_label("Phone", exact=True)).to_have_value("07700 900123")
    capture("case-after-edit")


@pytest.mark.parametrize(
    ("path", "heading"),
    [("/", "Outreach Case Management"), ("/login", "Login"), ("/sign-up", "Sign Up")],
    ids=["landing", "login", "signup"],
)
def test_public_screen_fits_phone(page, capture, path, heading):
    page.goto(path)
    expect(page.get_by_role("heading", name=heading, exact=True)).to_be_visible()
    capture(heading.lower().replace(" ", "-"))


@pytest.mark.parametrize(
    ("path", "heading"),
    [
        ("/dashboard", "Home"),
        ("/cases", "Active cases"),
        ("/cases/review", "Cases to review"),
        ("/cases/new", "Create New Case"),
        ("/reports", "Reports"),
    ],
    ids=["home", "active-cases", "review-cases", "create-case", "reports"],
)
def test_worker_screen_fits_phone(page, sign_in, capture, path, heading):
    sign_in()
    page.goto(path)
    expect(page.get_by_role("heading", name=heading, exact=True)).to_be_visible()
    if path == "/cases":
        expect(page.get_by_role("link", name=re.compile("Browser Alex Example"))).to_be_visible()
    if path == "/cases/review":
        expect(page.get_by_role("link", name=re.compile("Browser Taylor Review"))).to_be_visible()
    capture(heading.lower().replace(" ", "-"), page.get_by_role("button", name="Open menu"))


def test_worker_creates_case_and_uses_mobile_navigation(page, sign_in, capture):
    sign_in()
    page.get_by_role("link", name="New Case", exact=True).click()
    page.get_by_label("Full name or known name", exact=True).fill("Browser Robin Example")
    capture("new-case-ready", page.get_by_role("button", name="Create Case", exact=True))
    page.get_by_role("button", name="Create Case", exact=True).click()
    expect(page.get_by_role("heading", name="Browser Robin Example", exact=True)).to_be_visible()
    capture("created-case")
    page.get_by_role("button", name="Open menu").click()
    page.get_by_role("link", name="Reports", exact=True).click()
    expect(page.get_by_role("heading", name="Reports", exact=True)).to_be_visible()
    with page.expect_download() as download:
        page.get_by_role("link", name="Export CSV", exact=True).click()
    assert download.value.suggested_filename.endswith(".csv")
    capture("reports-export", page.get_by_role("link", name="Export CSV", exact=True))
