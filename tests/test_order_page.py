import pytest
import allure
import data
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from pages.main_page import MainPage
from pages.order_page import OrderPage
from selenium import webdriver


class TestOrderForm:

    @allure.title('Тестирование позитивного сценария заказа самоката')
    @allure.description('Проверка полного цикла оформления заказа: заполнение данных пользователя, выбор параметров аренды и подтверждение заказа. Ожидаемый результат — появление сообщения «Заказ оформлен».')
    @pytest.mark.parametrize('name, last_name, address, station, telephone, date, rental_period, color, comment', data.order_data)
    def test_order_scooter_successful(self, driver, name, last_name, address, station, telephone, date, rental_period, color, comment):

        self.driver = driver
        self.main_page = MainPage(self.driver)
        self.order_page = OrderPage(self.driver)
        self.main_page.go_to_site(data.url)

        self.main_page.wait_for_main_page()
        self.main_page.click_order_button_header()
        self.order_page.wait_order_form()
        self.order_page.first_order_form_inputs(name, last_name, address, station, telephone)
        self.order_page.click_next_button_first_form()
        self.order_page.wait_second_part_order_form()
        self.order_page.second_order_form_inputs(date, rental_period, color, comment)
        self.order_page.click_order_button_under_form()
        self.order_page.wait_order_confirmation_window()
        self.order_page.click_yes_button_in_confirmation_window()
        self.order_page.wait_order_accepted_window()
        confirm_text = self.order_page.find_element(OrderPageLocators.confirm_order_window)
        assert 'Заказ оформлен' in confirm_text.text