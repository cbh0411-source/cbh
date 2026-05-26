import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from pages.login_page import LoginPage

class TestLoginPO:
    def setup_method(self):
        service = Service(executable_path=r"D:\selenium_lab\drivers\msedgedriver.exe")
        self.driver = webdriver.Edge(service=service)
        self.login_page = LoginPage(self.driver)
        self.login_page.open()
        self.driver.implicitly_wait(5)

    def teardown_method(self):
        self.driver.quit()

    @pytest.mark.parametrize("username,password,expected_msg", [
        ("admin", "123", "登录成功"),
        ("admin", "wrong", "用户名或密码错误"),
        ("user", "123", "用户名或密码错误"),
        ("", "", "用户名或密码错误"),
        ("admin", "", "用户名或密码错误"),
        ("", "123", "用户名或密码错误"),
    ])
    def test_login(self, username, password, expected_msg):
        self.login_page.login(username, password)
        assert self.login_page.get_message() == expected_msg