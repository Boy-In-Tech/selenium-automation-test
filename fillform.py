import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By



from selenium import webdriver
browser = webdriver.Chrome()

url = "https://practice.qabrains.com/"
browser.get(url)
time.sleep(3)
browser.maximize_window()

username = "qa_testers@qabrains.com"
password = "Password123"

username_field = browser.find_element(By.ID, value="email")
password_field = browser.find_element(By.ID, value="password")

username_field.send_keys(username)
password_field.send_keys(password)
time.sleep(3)

login_btn = browser.find_element(By.XPATH, "//button[@type='submit']")
login_btn.click()
time.sleep(3)

url2 = "https://practice.qabrains.com/drag-drop"
browser.get(url2)
time.sleep(3)

source_element = browser.find_element(By.XPATH, "//div[@class='w-30 h-30 text-white flex items-center justify-center font-bold cursor-move mb-5 sm:0']")
target_element = browser.find_element(By.XPATH, "//div[@class='max-w-96 sm:w-96 h-64 flex items-center justify-center font-bold relative transition-all border-gray-300 bg-gray-100 text-black']")

actions = ActionChains(browser)
actions.drag_and_drop(source_element, target_element).perform()
time.sleep(5)


browser.get(url)
time.sleep(3)