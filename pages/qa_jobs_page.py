# pages/qa_jobs_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class QAJobsPage(BasePage):
    SEE_ALL_QA_JOBS = (By.XPATH, "//*[normalize-space()='See all QA jobs']")

    # When jobs exist (common patterns)
    JOB_LINKS = (By.CSS_SELECTOR, "a.posting-title, a[href*='lever'], a[href*='jobs.lever.co']")
    VIEW_ROLE = (By.XPATH, "//a[contains(.,'View Role') or contains(.,'Apply')]")

    # When jobs do NOT exist (this is what you are hitting now)
    NO_POSITIONS = (By.XPATH, "//*[contains(.,'No positions available')]")

    def open_all_qa_jobs(self):
        self.accept_cookies_if_present()
        try:
            self.click(self.SEE_ALL_QA_JOBS)
        except Exception:
            # sometimes already on open positions page
            pass

        # Now wait until either jobs appear OR the "no positions" message appears
        self.wait.until(lambda d:
            len(d.find_elements(*self.JOB_LINKS)) > 0
            or len(d.find_elements(*self.VIEW_ROLE)) > 0
            or len(d.find_elements(*self.NO_POSITIONS)) > 0
        )

        # If "No positions available" is present, fail clearly (with screenshot)
        if self.driver.find_elements(*self.NO_POSITIONS):
            img = self.screenshot("no_positions")
            raise AssertionError(
                f"No jobs are available on the page right now (or content is blocked). Screenshot: {img}"
            )

    def click_first_view_role(self):
        # after open_all_qa_jobs(), jobs must exist
        if self.driver.find_elements(*self.VIEW_ROLE):
            self.driver.find_elements(*self.VIEW_ROLE)[0].click()
            return

        # fallback: click first job title/link
        links = self.driver.find_elements(*self.JOB_LINKS)
        if not links:
            img = self.screenshot("no_job_links")
            raise AssertionError(f"Jobs expected but none found. Screenshot: {img}")
        links[0].click()
