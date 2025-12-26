from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException
import time


def test_assignment3():
    # ---------- SETUP ----------
    options = webdriver.ChromeOptions()
    options.binary_location = "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"

    service = Service("/usr/local/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(10)
    wait = WebDriverWait(driver, 10)

    try:
        # ---------- SELECT CLASS ----------
        driver.get("https://demoqa.com/select-menu")
        select_menu = Select(driver.find_element(By.ID, "oldSelectMenu"))

        # Выбираем по видимому тексту
        select_menu.select_by_visible_text("Blue")
        time.sleep(1)

        # Выбираем по value="3" (на странице сейчас это "Yellow")
        select_menu.select_by_value("3")
        time.sleep(1)

        selected_option = select_menu.first_selected_option.text
        print(f"Selected option: {selected_option}")
        assert selected_option == "Yellow", f"Expected 'Yellow', got '{selected_option}'"

        # ---------- ACTIONS CLASS ----------
        driver.get("https://demoqa.com/buttons")
        actions = ActionChains(driver)
        double_click_btn = wait.until(
            EC.element_to_be_clickable((By.ID, "doubleClickBtn"))
        )
        actions.double_click(double_click_btn).perform()
        time.sleep(1)

        # ---------- DRAG AND DROP ----------
        driver.get("https://demoqa.com/droppable")
        source = wait.until(EC.visibility_of_element_located((By.ID, "draggable")))
        target = wait.until(EC.visibility_of_element_located((By.ID, "droppable")))
        actions.drag_and_drop(source, target).perform()
        time.sleep(1)

        assert "Dropped!" in target.text

        # ---------- FLUENT WAIT ----------
        fluent_wait = WebDriverWait(
            driver,
            timeout=15,
            poll_frequency=2,
            ignored_exceptions=[NoSuchElementException]
        )
        fluent_wait.until(
            EC.visibility_of_element_located((By.ID, "droppable"))
        )

    finally:
        driver.quit()
