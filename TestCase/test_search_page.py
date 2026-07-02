import pytest
import allure
from pageObjects.search_page import Search


@pytest.mark.usefixtures("setup")
@allure.epic("Agriplex Automation")
@allure.feature("Search Module")
class TestSearch:

    driver = None

    @pytest.mark.smoke
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_001 - Verify Search Box")
    def test_verify_search_box(self):
        sp = Search(self.driver)
        assert sp.verify_search_box()

    @pytest.mark.smoke
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC_002 - Search Valid Product")
    def test_search_valid_product(self):
        sp = Search(self.driver)
        assert sp.search_product("seed")
        assert sp.verify_product_list()

    @pytest.mark.regression
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_003 - Verify First Product Price")
    def test_verify_first_product_price(self):
        sp = Search(self.driver)
        assert sp.click_first_product()
        assert sp.verify_first_product_price()

    @pytest.mark.regression
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC_004 - Search Invalid Product")
    def test_search_invalid_product(self):
        sp = Search(self.driver)
        assert sp.search_product("xyz123test")
        assert sp.verify_no_product_found_message()

    @pytest.mark.sanity
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("TC_005 - Blank Search")
    def test_blank_search(self):
        sp = Search(self.driver)
        assert sp.search_product("")
        assert sp.verify_blank_search_behavior()