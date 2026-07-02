import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pageObjects.base_page import BasePage


class Search(BasePage):

    SEARCH_INPUT = (By.ID, "searchInput")

    PRODUCT_LIST = (
        By.XPATH,
        "//h3[contains(@class,'product-card__title')]"
    )

    FIRST_PRODUCT = (
        By.XPATH,
        "(//h3[contains(@class,'product-card__title')]/parent::a)[1]"
    )

    PRICE = (By.ID, "variant-price")

    @allure.step("VERIFYING SEARCH BOX")
    def verify_search_box(self):
        assert self.is_visible(self.SEARCH_INPUT)
        self.logger.info("SEARCH BOX IS DISPLAYED")
        return True

    @allure.step("SEARCHING PRODUCT: {product_name}")
    def search_product(self, product_name):
        self.send_keys(self.SEARCH_INPUT, product_name)
        self.send_keys(self.SEARCH_INPUT, Keys.ENTER, clear_first=False)
        self.logger.info(f"PRODUCT SEARCHED: {product_name}")
        return True

    @allure.step("CLEARING SEARCH BOX")
    def clear_search_box(self):
        self.clear(self.SEARCH_INPUT)
        self.logger.info("SEARCH BOX CLEARED")
        return True

    @allure.step("VERIFYING PRODUCT LIST")
    def verify_product_list(self):
        products = self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCT_LIST)
        )
        assert len(products) > 0
        self.logger.info(f"PRODUCT LIST DISPLAYED. TOTAL PRODUCTS: {len(products)}")
        return True

    @allure.step("CLICKING FIRST PRODUCT")
    def click_first_product(self):
        self.click(self.FIRST_PRODUCT)
        self.wait.until(
            EC.visibility_of_element_located(self.PRICE)
        )
        self.logger.info("FIRST PRODUCT OPENED")
        return True

    @allure.step("VERIFYING FIRST PRODUCT PRICE")
    def verify_first_product_price(self):
        assert self.is_visible(self.PRICE)
        price_text = self.get_text(self.PRICE)
        assert price_text != ""
        self.logger.info(f"PRODUCT PRICE DISPLAYED: {price_text}")
        return True

    @allure.step("VERIFYING NO PRODUCT FOUND MESSAGE")
    def verify_no_product_found_message(self):
        products = self.driver.find_elements(*self.PRODUCT_LIST)

        if len(products) == 0:
            self.logger.info("NO PRODUCT FOUND - PRODUCT LIST EMPTY")
            return True

        page_text = self.driver.page_source.lower()

        assert (
            "no product" in page_text
            or "no results" in page_text
            or "not found" in page_text
        )

        self.logger.info("NO PRODUCT FOUND MESSAGE VERIFIED")
        return True

    @allure.step("VERIFYING BLANK SEARCH BEHAVIOR")
    def verify_blank_search_behavior(self):
        assert self.is_visible(self.SEARCH_INPUT)
        self.logger.info("APPLICATION STABLE AFTER BLANK SEARCH")
        return True