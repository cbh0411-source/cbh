import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service

class TestLocal:
    def setup_method(self):
        service = Service(executable_path=r"D:\selenium_lab\drivers\msedgedriver.exe")
        self.driver = webdriver.Edge(service=service)
        self.driver.get("file:///E:/软件测试/test.html")
        self.driver.implicitly_wait(5)

    def teardown_method(self):
        self.driver.quit()

    def test_input(self):
        username = self.driver.find_element(By.ID, "username")
        username.send_keys("admin")
        password = self.driver.find_element(By.ID, "password")
        password.send_keys("123")
        login_btn = self.driver.find_element(By.ID, "login")
        login_btn.click()
        # 没有实际后端，只验证操作无异常
        assert True