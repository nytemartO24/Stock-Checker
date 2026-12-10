"""Amazon's session-level "dog page" must be recognised as such, not as a
product (2026-12-10: it cost every .se ASIN on 69 of 213 runs)."""

from pathlib import Path

from sites.amazon.browser import is_error_page

FIXTURES = Path(__file__).parent / "fixtures"


def test_dog_page_is_recognised():
    assert is_error_page((FIXTURES / "amazon_se_dog_page.html").read_text(encoding="utf-8"))


def test_real_product_page_is_not_an_error_page():
    assert not is_error_page((FIXTURES / "amazon_de_thirdparty.html").read_text(encoding="utf-8"))
