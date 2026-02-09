import sys
import os
import pytest
from utils.driver_factory import get_driver

# --- make project root importable ---
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

# --- selenium driver fixture ---
@pytest.fixture
def driver():
    driver = get_driver("chrome")   # or "firefox"
    driver.maximize_window()
    yield driver
    driver.quit()
