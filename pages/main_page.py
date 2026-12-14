# Главная страница
import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
import data

class MainPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)


    @allure.step('Получаем текст ответа FAQ')
    def get_faq_answer(self, question_locator, answer_locator):
        self.page_wait(question_locator, 10)
        self.scroll_to_element(question_locator)
        self.wait_for_clickable(question_locator, 5)
        self.click_element(question_locator)

        answer = self.find_element(answer_locator)
        return answer.text

    @allure.step('Нажатие кнопки "Заказать" в шапке страницы')
    def click_order_button_header(self):
        self.page_wait(MainPageLocators.order_button_header, 10)
        self.click_element(MainPageLocators.order_button_header)


    @allure.step('Нажатие кнопки "Заказать" в футере страницы')
    def click_order_button_footer(self):
        self.page_wait(MainPageLocators.order_button_footer, 10)
        self.scroll_to_element(MainPageLocators.order_button_footer)
        self.click_element(MainPageLocators.order_button_footer)


    @allure.step('Нажатие на лого "Самокат" в шапке страницы')
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.scooter_logo)


    @allure.step('Нажатие на логотип "Яндекс"')
    def click_logo_yandex(self):
        self.click_element(MainPageLocators.yandex_logo)


    @allure.step('Ожидание загрузки главной страницы')
    def wait_for_main_page(self):
        self.wait_for_url(data.url, 10)


    @allure.step('Ожидание главной страницы "Дзен"')
    def wait_for_dzen_page(self):
        self.main_page.wait_for_url(data.url_dzen, 10)