import pytest
from selenium import webdriver
from Configuration.environment import Environment


@pytest.fixture(scope="class")
def base_url():
    return Environment.get_base_url()


@pytest.fixture(scope="class", params=["chrome"])
def setup(request, base_url):

    browser = request.param

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "edge":
        driver = webdriver.Edge()

    elif browser == "firefox":
        driver = webdriver.Firefox()

    else:
        driver = webdriver.Chrome()

    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(base_url)

    request.cls.driver = driver

    yield driver

    driver.quit()