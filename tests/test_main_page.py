import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from selenium import webdriver
import data

url = 'https://qa-scooter.praktikum-services.ru/'



class TestOrderFlow:


    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.main_page = MainPage(cls.driver)
        cls.order_page = OrderPage(cls.driver)

        cls.main_page.go_to_site(url)


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()


    @allure.title('Тестирование работы кнопки "Заказать" в шапке главной страницы')
    @allure.description('На главной странице, в шапке справа, ищем кнопку "Заказать", проверяем переход на форму оформления заказа')
    def test_order_button_header(self):
        self.main_page.page_wait(self.main_page.order_button_header, 10)
        self.main_page.click_element(self.main_page.order_button_header)
        self.order_page.page_wait(self.order_page.first_name_input, 10)


    @allure.title('Тестирование работы кнопки "Заказать" в футере главной страницы')
    @allure.description('На главной странице, в футере справа, ищем кнопку "Заказать", проверяем переход на форму оформления заказа')
    def test_order_button_footer(self):
        self.order_page.click_element(self.main_page.scooter_logo)
        self.main_page.page_wait(self.main_page.order_button_header, 10)
        self.main_page.scroll_to_element(self.main_page.order_button_footer)
        self.main_page.click_element(self.main_page.order_button_footer)
        self.order_page.page_wait(self.order_page.first_name_input, 10)




# тестирование навигации шапки 

class TestHeaderNavigation:

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.main_page = MainPage(cls.driver)
        cls.order_page = OrderPage(cls.driver)
    
        cls.main_page.go_to_site(url)
    
    
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

    @allure.title('Тестирование перехода на главную страницу "Самокат", при нажатии на логотип "Самокат"')
    @allure.description('Нажимаем на логотип "Самокат", ожидаем переход на главную страницу сервиса "Самокат"')
    def test_scooter_logo_opening_main_page(self):
        self.main_page.page_wait(self.main_page.order_button_header, 10)
        self.main_page.click_element(self.main_page.order_button_header)
        self.order_page.page_wait(self.order_page.first_name_input, 10)
        self.main_page.click_element(self.main_page.scooter_logo)
        self.main_page.wait_for_url('https://qa-scooter.praktikum-services.ru/', 10)
        assert self.driver.current_url == 'https://qa-scooter.praktikum-services.ru/'


    @allure.title('Тестирование перехода на сайт "Дзен", нажатием на логотип "Яндекс"')
    @allure.description('Нажимаем на логотип "Яндекс", ожидаем переход на главную страницу "Дзен"')
    def test_yandex_logo_opening_dzen(self):
        self.main_page.page_wait(self.main_page.order_button_header, 10)
        self.main_page.click_element(self.main_page.order_button_header)
        self.order_page.page_wait(self.order_page.first_name_input, 10)

        window_handles = self.driver.window_handles
        self.main_page.click_element(self.main_page.yandex_logo)
        self.main_page.wait_number_of_windows(2, 10)
        new_window = [handle
                      for handle in self.driver.window_handles
                      if handle not in window_handles][0]
        self.driver.switch_to.window(new_window)
        self.main_page.wait_for_url('dzen.ru', 10)

        assert 'dzen.ru' in self.driver.current_url




class TestFAQ:

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.main_page = MainPage(cls.driver)
        cls.order_page = OrderPage(cls.driver)
        
        cls.main_page.go_to_site(url)
        
        
    @classmethod
    def teardown_class(cls):
        cls.driver.quit()



    @allure.title('Тестирование ответов в разделе "Вопросы о важном"')
    @allure.description('Нажимаем на вопросы раздела "Вопросы о важном", сравниваем ожидаемый текст каждого ответа с фактическим')
    @pytest.mark.parametrize('question_locator, answer_locator, expected_answer', data.faq_data)
    def test_expected_texts_answers(self, question_locator, answer_locator, expected_answer): 
        self.main_page.page_wait(question_locator, 10)
        self.main_page.scroll_to_element(question_locator)
        self.main_page.wait_for_clickable(question_locator, 5)
        self.main_page.click_element(question_locator)
        answer = self.main_page.find_element(answer_locator)
        assert answer.text == expected_answer

    