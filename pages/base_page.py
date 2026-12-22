# общие методы работы со страницами
import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем сайт {url}')
    def go_to_site(self, url):
        self.driver.get(url)

    @allure.step('Ожидаем загрузки страницы по появлению элемента {locator}')
    def page_wait(self, locator, time):
        WebDriverWait(self.driver, time).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step('Ожидание, когда элемент {locator} станет кликабельным')
    def wait_for_clickable(self, locator, time):
        WebDriverWait(self.driver, time).until(expected_conditions.element_to_be_clickable(locator))

    @allure.step('Ожидаем открытия {number} окон вкладок')
    def wait_number_of_windows(self, number, time):
        WebDriverWait(self.driver, time).until(expected_conditions.number_of_windows_to_be(number))

    @allure.step('Переключение на другую вкладку')
    def switch_to_new_window(self, old_windows):
        new_window = [handle for handle in self.driver.window_handles
                  if handle not in old_windows][0]
        self.driver.switch_to.window(new_window)

    @allure.step('Ожидаем переход на страницу с адресом {url}')
    def wait_for_url(self, url, time):
        WebDriverWait(self.driver, time).until(expected_conditions.url_contains(url))

    @allure.step('Ищем элемент {locator} на странице')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Нажимаем на элемент {locator}')
    def click_element(self, locator):
        return self.driver.find_element(*locator).click()

    @allure.step('Вводим в элемент {locator} {text}')
    def send_keys_element(self, locator, text):
        return self.driver.find_element(*locator).send_keys(text)

    @allure.step('Скроллим до элемента {locator}')
    def scroll_to_element(self,locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    
