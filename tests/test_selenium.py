import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


def test_example_domain_loads_in_headless_browser():
    cache_dir = Path("tmp") / "selenium-cache"
    profile_dir = Path("tmp") / "chrome-profile"
    cache_dir.mkdir(parents=True, exist_ok=True)
    profile_dir.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("SE_CACHE_PATH", str(cache_dir.resolve()))

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")
    options.add_argument("--remote-debugging-pipe")
    options.add_argument(f"--user-data-dir={profile_dir.resolve()}")
    options.add_argument("--window-size=1280,720")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://example.com")

        assert "Example Domain" in driver.title
        assert driver.find_element(By.TAG_NAME, "h1").text == "Example Domain"
    finally:
        driver.quit()
