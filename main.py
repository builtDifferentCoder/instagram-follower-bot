from dotenv import load_dotenv
import os
import time

from selenium import webdriver
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

load_dotenv()

CHROME_DRIVER_PATH = "C:/chromedriver-win64/chromedriver.exe"
SIMILAR_ACCOUNT = "marlon3lg"
username = os.getenv("user")
password = os.getenv("password")

service = Service(CHROME_DRIVER_PATH)


class InstagramFollowerBot:
    def __init__(self):
        self.driver = webdriver.Chrome(service=service)

    def login(self):
        self.driver.get("https://www.instagram.com/accounts/login/")
        time.sleep(3)
        email = self.driver.find_element(By.NAME, "username")
        passwrd = self.driver.find_element(By.NAME, "password")
        email.send_keys(username)
        passwrd.send_keys(password)
        login_button = self.driver.find_element(By.XPATH,
                                                '//*[@id="loginForm"]/div[1]/div[3]/button')
        login_button.click()
        # time.sleep(5)

    def find_followers(self):
        self.driver.get("https://www.instagram.com/marlon3lg/")
        time.sleep(3)
        followers = self.driver.find_element(By.XPATH,
                                             '//*[@id="mount_0_0_SE"]/div/div/div[2]/div/div/div[1]/div[2]/div[1]/section/main/div/div/header/div/section[2]/div/div[3]/div[2]')
        followers.click()
        time.sleep(3)
        for _ in range(10):
            scroll_bar = self.driver.find_element(By.XPATH,
                                                  '/html/body/div[5]/div[2]/div/div/div[1]/div/div[2]/div/div/div/div/div[2]/div/div/div[2]')
            scroll_bar.send_keys(Keys.END)
            time.sleep(2)

    def follow(self):
        all_buttons = self.driver.find_elements(By.CSS_SELECTOR, 'li button')
        for button in all_buttons:
            try:
                button.click()
                time.sleep(1)
            except ElementClickInterceptedException as e:
                cancel_button = self.driver.find_element(By.XPATH,
                                                         '/html/body/div[5]/div/div/div/div[3]/button[2]')
                cancel_button.click()


inst = InstagramFollowerBot()
inst.login()
inst.find_followers()
inst.follow()
