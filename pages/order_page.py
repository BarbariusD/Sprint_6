# Форма заказа
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
import allure

class OrderPage(BasePage):

    @allure.step('Ожидание формы заказа')
    def wait_order_form(self):
        self.page_wait(OrderPageLocators.first_name_input, 10)

    @allure.step('Выбор станции метро между "Лубянка" и "Сокольники"')
    def select_metro_station(self, station):
        self.send_keys_element(OrderPageLocators.metro_station_input, station)
        
        if station == 'Лубянка':
            self.page_wait(OrderPageLocators.lubyanka_station, 10)
            self.click_element(OrderPageLocators.lubyanka_station)
        else:
            self.page_wait(OrderPageLocators.sokolniki_station, 10)
            self.click_element(OrderPageLocators.sokolniki_station)


    @allure.step('Выбор срока аренды')
    def select_rental_period(self, rental_period):
        self.click_element(OrderPageLocators.rental_period_dropdown)
        
        if rental_period == 'сутки':
            self.click_element(OrderPageLocators.rental_period_day)
        else:
            self.click_element(OrderPageLocators.rental_period_2_days)



    @allure.step('Выбор цвета самоката')
    def select_color_checbox(self, color):

        if color == 'серая безысходность':
            self.click_element(OrderPageLocators.grey_scooter_checkbox)
        else:
            self.click_element(OrderPageLocators.black_scooter_checkbox)


    @allure.step('Ввод персональных данных в первой части формы оформления заказа')
    def first_order_form_inputs(self, name, last_name, address, station, telephone):
        self.send_keys_element(OrderPageLocators.first_name_input, name)
        self.send_keys_element(OrderPageLocators.last_name_input, last_name)
        self.send_keys_element(OrderPageLocators.address_input, address)
        self.select_metro_station(station)
        self.send_keys_element(OrderPageLocators.telephone_number_input, telephone)


    @allure.step('Нажатие кнопки далее, после заполнения первой части формы оформления заказа')
    def click_next_button_first_form(self):
        self.click_element(OrderPageLocators.next_button)


    @allure.step('Ожидание страницы второй части формы оформления заказа')
    def wait_second_part_order_form(self):
        self.page_wait(OrderPageLocators.delivery_date_input, 10)


    @allure.step('Заполнение полей данными для аренды')
    def second_order_form_inputs(self, date, rental_period, color, comment):
        self.send_keys_element(OrderPageLocators.delivery_date_input, date)
        
        self.select_rental_period(rental_period)
        self.select_color_checbox(color)       
        
        self.send_keys_element(OrderPageLocators.comment_for_courier_input, comment)


    @allure.step('Нажатие кнопки "Заказать" под второй частью оформления заказа')
    def click_order_button_under_form(self):
        self.click_element(OrderPageLocators.order_under_form_button)


    @allure.step('Ожидание окна подтверждения заказа')
    def wait_order_confirmation_window(self):
        self.page_wait(OrderPageLocators.confirm_order_window, 10)


    @allure.step('Нажатие кнопки "Да" в окне "Хотите оформить заказ?"')
    def click_yes_button_in_confirmation_window(self):
        self.click_element(OrderPageLocators.confirm_order_button)


    @allure.step('Ожидание открытия окна "Заказ оформлен"')
    def wait_order_accepted_window(self):
        self.page_wait(OrderPageLocators.check_status_button, 10)

    
    def __init__(self, driver):
        super().__init__(driver)