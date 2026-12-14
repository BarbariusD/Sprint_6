import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from selenium import webdriver
import data


class TestOrderFlow:

    @allure.title('Тестирование работы кнопки "Заказать" в шапке главной страницы')
    @allure.description('На главной странице, в шапке справа, ищем кнопку "Заказать", проверяем переход на форму оформления заказа')
    def test_order_button_header(self, driver):

        self.driver = driver
        self.main_page = MainPage(self.driver)
        self.order_page = OrderPage(self.driver)
        self.main_page.go_to_site(data.url)

        self.main_page.click_order_button_header()
        self.order_page.wait_order_form()
        assert self.driver.current_url == data.url_order_page


    @allure.title('Тестирование работы кнопки "Заказать" в футере главной страницы')
    @allure.description('На главной странице, в футере справа, ищем кнопку "Заказать", проверяем переход на форму оформления заказа')
    def test_order_button_footer(self, driver):

        self.driver = driver
        self.main_page = MainPage(self.driver)
        self.order_page = OrderPage(self.driver)
        self.main_page.go_to_site(data.url)
    
        self.main_page.click_scooter_logo()
        self.main_page.click_order_button_footer()
        self.order_page.wait_order_form()
        assert self.driver.current_url == data.url_order_page


# тестирование навигации шапки 

class TestHeaderNavigation:

    @allure.title('Тестирование перехода на главную страницу "Самокат", при нажатии на логотип "Самокат"')
    @allure.description('Нажимаем на логотип "Самокат", ожидаем переход на главную страницу сервиса "Самокат"')
    def test_scooter_logo_opening_main_page(self, driver):

        self.driver = driver
        self.main_page = MainPage(self.driver)
        self.order_page = OrderPage(self.driver)
        self.main_page.go_to_site(data.url)

        self.main_page.click_order_button_header()
        self.order_page.wait_order_form()
        self.main_page.click_scooter_logo()
        self.main_page.wait_for_main_page()
        assert self.driver.current_url == data.url


    @allure.title('Тестирование перехода на сайт "Дзен", нажатием на логотип "Яндекс"')
    @allure.description('Нажимаем на логотип "Яндекс", ожидаем переход на главную страницу "Дзен"')
    def test_yandex_logo_opening_dzen(self, driver):

        self.driver = driver
        self.main_page = MainPage(self.driver)
        self.order_page = OrderPage(self.driver)
        self.main_page.go_to_site(data.url)
        
        window_handles = self.driver.window_handles

        self.main_page.click_logo_yandex()
        self.main_page.wait_number_of_windows(2, 10)
        self.main_page.switch_to_new_window(window_handles)
        self.main_page.wait_for_url(data.url_dzen, 10)

        assert data.url_dzen in self.driver.current_url




class TestFAQ:

    @allure.title('Тестирование ответов в разделе "Вопросы о важном"')
    @allure.description('Нажимаем на вопросы раздела "Вопросы о важном", сравниваем ожидаемый текст каждого ответа с фактическим')
    @pytest.mark.parametrize('question_locator, answer_locator, expected_answer', data.faq_data)
    def test_expected_texts_answers(self, driver, question_locator, answer_locator, expected_answer): 
        self.driver = driver
        self.main_page = MainPage(self.driver)
        self.order_page = OrderPage(self.driver)
        self.main_page.go_to_site(data.url)
        
        actual_answer = self.main_page.get_faq_answer(question_locator, answer_locator)
        assert actual_answer == expected_answer

    