# tests/test_insider_qa_jobs.py
from selenium.webdriver.support.ui import WebDriverWait
from pages.home_page import HomePage
from pages.qa_jobs_page import QAJobsPage

def test_insider_qa_jobs(driver):
    home = HomePage(driver)
    home.open()
    home.verify_home_loaded()

    driver.get("https://insiderone.com/careers/quality-assurance/")
    qa = QAJobsPage(driver)

    qa.open_all_qa_jobs()          # <-- will FAIL EARLY with screenshot if no jobs
    qa.click_first_view_role()

    # Lever often opens new tab/window
    WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) >= 1)
    if len(driver.window_handles) > 1:
        driver.switch_to.window(driver.window_handles[-1])

    WebDriverWait(driver, 15).until(lambda d: "lever" in d.current_url.lower())
    assert "lever" in driver.current_url.lower()
