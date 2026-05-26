import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestBaidu:
    def setup_method(self):
        service = Service(executable_path=r"D:\selenium_lab\drivers\msedgedriver.exe")
        self.driver = webdriver.Edge(service=service)
        self.driver.get("https://www.baidu.com")
        # 隐式等待保留，但显式等待更可靠
        self.driver.implicitly_wait(5)

    def teardown_method(self):
        self.driver.quit()

    def test_search(self):
        # 显式等待搜索框可交互
        wait = WebDriverWait(self.driver, 10)
        search_input = wait.until(EC.element_to_be_clickable((By.ID, "kw")))
        search_input.send_keys("软件测试")

        # 等待搜索按钮可点击
        search_btn = wait.until(EC.element_to_be_clickable((By.ID, "su")))
        search_btn.click()

        # 等待标题包含关键词
        wait.until(EC.title_contains("软件测试"))
        assert "软件测试" in self.driver.title