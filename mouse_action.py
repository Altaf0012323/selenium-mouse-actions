from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/buttons")
driver.maximize_window()

actions = ActionChains(driver)

# Double click button
double_click_btn = driver.find_element(By.ID, "doubleClickBtn")
actions.double_click(double_click_btn).perform()

time.sleep(2)

# Right click button
right_click_btn = driver.find_element(By.ID, "rightClickBtn")
actions.context_click(right_click_btn).perform()

time.sleep(3)
driver.quit()
