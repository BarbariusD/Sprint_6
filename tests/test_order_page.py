import pytest
import allure
import data
from pages.main_page import MainPage
from pages.order_page import OrderPage
from selenium import webdriver

url = 'https://qa-scooter.praktikum-services.ru/'



class TestOrderForm:

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.main_page = MainPage(cls.driver)
        cls.order_page = OrderPage(cls.driver)
            
        cls.main_page.go_to_site(url)
            
            
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()


    @allure.title('Тестирование позитивного сценария заказа самоката')
    @allure.description('Проверка полного цикла оформления заказа: заполнение данных пользователя, выбор параметров аренды и подтверждение заказа. Ожидаемый результат — появление сообщения «Заказ оформлен».')
    @pytest.mark.parametrize('name, last_name, address, station, telephone, date, rental_period, color, comment', data.order_data)
    def test_order_scooter_successful(self, name, last_name, address, station, telephone, date, rental_period, color, comment):

        self.main_page.go_to_site(url)
        self.main_page.page_wait(self.main_page.order_button_header, 10)
        self.main_page.click_element(self.main_page.order_button_header)
        self.order_page.page_wait(self.order_page.first_name_input, 10)

        self.order_page.send_keys_element(self.order_page.first_name_input, name)
        self.order_page.send_keys_element(self.order_page.last_name_input, last_name)
        self.order_page.send_keys_element(self.order_page.address_input, address)
        self.order_page.send_keys_element(self.order_page.metro_station_input, station)

        if station == 'Лубянка':
            self.order_page.page_wait(self.order_page.lubyanka_station, 10)
            self.order_page.click_element(self.order_page.lubyanka_station)
        else:
            self.order_page.page_wait(self.order_page.sokolniki_station, 10)
            self.order_page.click_element(self.order_page.sokolniki_station)

        self.order_page.send_keys_element(self.order_page.telephone_number_input, telephone)

        self.order_page.click_element(self.order_page.next_button)

        self.order_page.page_wait(self.order_page.delivery_date_input, 10)

        self.order_page.send_keys_element(self.order_page.delivery_date_input, date)
        self.order_page.click_element(self.order_page.rental_period_dropdown)

        if rental_period == 'сутки':
            self.order_page.click_element(self.order_page.rental_period_day)
        else:
            self.order_page.click_element(self.order_page.rental_period_2_days)

        if color == 'серая безысходность':
            self.order_page.click_element(self.order_page.grey_scooter_checkbox)
        else:
            self.order_page.click_element(self.order_page.black_scooter_checkbox)

        self.order_page.send_keys_element(self.order_page.comment_for_courier_input, comment)

        self.order_page.click_element(self.order_page.order_under_form_button)

        self.order_page.page_wait(self.order_page.confirm_order_window, 10)

        self.order_page.click_element(self.order_page.confirm_order_button)

        self.order_page.page_wait(self.order_page.check_status_button, 10)
        confirm_text = self.order_page.find_element(self.order_page.confirm_order_window)
        assert 'Заказ оформлен' in confirm_text.text