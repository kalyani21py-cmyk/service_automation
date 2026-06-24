from pathlib import Path
import sys
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from testbed.nda_elements import *
from testbed.nda_variables import *

IMAGE_PATH = PROJECT_ROOT / image_folder / image_file_name

driver = None


def _initialize_driver():
    global driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    return driver


def _wait(driver):
    return WebDriverWait(driver, WAIT_TIMEOUT_15)


def _click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    driver.execute_script("arguments[0].click();", element)


def login_nda():
    """
    Login to the NDA application and open Software Update.
    """
    global driver
    if driver is None:
        driver = _initialize_driver()
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    time.sleep(WAIT_TIMEOUT_2)
    driver.maximize_window()
    driver.get(nda_url)
    time.sleep(WAIT_TIMEOUT_2)
    driver.find_element(By.XPATH, username_xpath).send_keys(username)
    time.sleep(WAIT_TIMEOUT_2)
    driver.find_element(By.XPATH, password_xpath).send_keys(password)
    time.sleep(WAIT_TIMEOUT_2)
    driver.find_element(By.XPATH, login_button_xpath).click()
    time.sleep(WAIT_TIMEOUT_2)


def install_software_on_iosxr():
    """
    Install software on IOSXR devices.
    """
    global driver
    if driver is None:
        driver = _initialize_driver()
    time.sleep(WAIT_TIMEOUT_2)
    driver.find_element(By.LINK_TEXT, software_update_link_text).click()
    time.sleep(WAIT_TIMEOUT_2)
    driver.find_element(By.XPATH, next_button_xpath).click()
    time.sleep(WAIT_TIMEOUT_2)

    _wait(driver).until(
        EC.presence_of_element_located((By.ID, image_file_id))
    ).send_keys(str(IMAGE_PATH))
    time.sleep(WAIT_TIMEOUT_2)

    _wait(driver).until(
        EC.element_to_be_clickable((By.ID, next_step1_id))
    ).click()
    time.sleep(WAIT_TIMEOUT_2)

    _wait(driver).until(
        EC.visibility_of_element_located((By.ID, device_select_panel_id))
    )
    select_all = _wait(driver).until(
        EC.element_to_be_clickable((By.ID, select_all_devices_id))
    )
    if not select_all.is_selected():
        select_all.click()

    _wait(driver).until(
        EC.element_to_be_clickable((By.ID, next_step2_id))
    ).click()
    time.sleep(WAIT_TIMEOUT_5)

    _wait(driver).until(
        EC.visibility_of_element_located((By.ID, scheduler_panel_id))
    )
    job_name_input = _wait(driver).until(
        EC.presence_of_element_located((By.ID, job_name_id))
    )
    job_name_input.clear()
    job_name_input.send_keys(job_name)
    time.sleep(WAIT_TIMEOUT_5)

    run_now = _wait(driver).until(
        EC.presence_of_element_located((By.ID, run_now_id))
    )
    _click(driver, run_now)
    time.sleep(WAIT_TIMEOUT_2)

    start_job = driver.find_element(By.ID, start_job_id)
    _click(driver, start_job)
    time.sleep(WAIT_TIMEOUT_2)


def close_browser():
    """
    Close the browser if it is open
    """
    time.sleep(WAIT_TIMEOUT_15)
    global driver
    if driver is not None:
        driver.close()
        driver = None
