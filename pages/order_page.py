# Форма заказа

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class OrderPage(BasePage):

    # Форма "Для кого самокат"

    first_name_input = [By.CSS_SELECTOR, "input[placeholder='* Имя']"] # Поле "Имя"
    last_name_input = [By.CSS_SELECTOR, "input[placeholder='* Фамилия']"] # Поле "Фамилия"
    address_input = [By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']"] # Поле "Адрес"
    metro_station_input = [By.CSS_SELECTOR, "input[placeholder='* Станция метро']"] # Поле "Станция метро"
    sokolniki_station = [By.XPATH, "//div[@class='Order_Text__2broi'][text()='Сокольники']"] # Станция Сокольники
    lubyanka_station = [By.XPATH, "//div[@class='Order_Text__2broi'][text()='Лубянка']"] # Станция Лубянка
    telephone_number_input = [By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']"] # Поле "Номер телефона"
    next_button = [By.XPATH, "//button[text()='Далее']"] # Кнопка Далее

    # Форма "Про Аренду"

    delivery_date_input = [By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']"] # Поле "Когда привезти самокат"
    rental_period_unput = [By.CSS_SELECTOR, "input[placeholder='* Срок аренды']"] # Поле "Срок Аренды"
    rental_period_dropdown = [By.CLASS_NAME, "Dropdown-arrow"] # Выпадающий список "Срок Аренды"
    rental_period_day = [By.XPATH, "//div[@class='Dropdown-option'][text()='сутки']"] # Выбор срока аренды на сутки
    rental_period_2_days = [By.XPATH, "//div[@class='Dropdown-option'][text()='двое суток']"] # Выбор срока аренды на двое суток
    black_scooter_checkbox = [By.CSS_SELECTOR, "input[id='black']"] # Выбор цвета самоката "Черный жемчуг"
    grey_scooter_checkbox = [By.CSS_SELECTOR, "input[id='grey']"] # Выбор цвета самоката "Серая безысходность"
    comment_for_courier_input = [By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']"] # Поле "Комментарий курьеру"
    order_under_form_button = [By.CSS_SELECTOR, "button.Button_Button__ra12g.Button_Middle__1CSJM:not(.Button_Inverted__3IF-i)"] # Кнопка "Заказать" под формой заказа

    # Окно подтверждения заказа

    confirm_order_window = [By.CLASS_NAME, "Order_ModalHeader__3FDaJ"] # Окно подтверждения
    confirm_order_button = [By.XPATH, "//button[text()='Да']"] # Кнопка подтверждения заказа "Да"
    cancel_order_button = [By.XPATH, "//button[text()='Нет']"] # Кнопка отмены заказа "Нет"
    check_status_button = [By.XPATH, "//button[text()='Посмотреть статус']"] # Кнопка "Посмотреть статус"

    






    def __init__(self, driver):
            super().__init__(driver)