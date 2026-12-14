# Главная страница

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MainPage(BasePage):

    order_button_header = [By.CSS_SELECTOR, ".Header_Nav__AGCXC .Button_Button__ra12g"] # шапка кнопка 'Заказать' 
    order_button_footer = [By.CSS_SELECTOR, ".Button_Middle__1CSJM"] # футер кнопка 'Заказать'
    status_page_button = [By.XPATH, "//button[text()='Статус заказа']"] # кнопка 'Статус заказа' 
    yandex_logo = [By.CSS_SELECTOR, "img[alt='Yandex']"] # шапка лого Яндекс
    scooter_logo = [By.CSS_SELECTOR, "img[alt='Scooter']"] # шапка лого Самокат
    about_important_text = [By.XPATH, "//class[text()='Вопросы о важном']"] # Заголовок "Вопросы о важном"

    # FAQ (Вопросы)

    first_question = [By.ID, 'accordion__heading-0'] # первый вопрос
    second_question = [By.ID, 'accordion__heading-1'] # второй вопрос
    third_question = [By.ID, 'accordion__heading-2'] # третий вопрос
    fourth_question = [By.ID, 'accordion__heading-3'] # четвертый вопрос
    fifth_question = [By.ID, 'accordion__heading-4'] # пятый вопрос
    sixth_question = [By.ID, 'accordion__heading-5'] # шестой вопрос
    seventh_question = [By.ID, 'accordion__heading-6'] # седьмой вопрос
    eighth_question = [By.ID, 'accordion__heading-7'] # восьмой вопрос

    # FAQ (Ответы)

    first_answer = [By.ID, 'accordion__panel-0'] # Сутки — 400 рублей. Оплата курьеру — наличными или картой.
    second_answer = [By.ID, 'accordion__panel-1'] # Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.
    third_answer = [By.ID, 'accordion__panel-2'] # Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.
    fourth_answer = [By.ID, 'accordion__panel-3'] # Только начиная с завтрашнего дня. Но скоро станем расторопнее.
    fifth_answer = [By.ID, 'accordion__panel-4'] # Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.
    sixth_answer = [By.ID, 'accordion__panel-5'] # Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.
    seventh_answer = [By.ID, 'accordion__panel-6'] # Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.
    eighth_answer = [By.ID, 'accordion__panel-7'] # Да, обязательно. Всем самокатов! И Москве, и Московской области.
    

    def __init__(self, driver):
        super().__init__(driver)