from locators.main_page_locators import MainPageLocators

url = 'https://qa-scooter.praktikum-services.ru/'
url_order_page = 'https://qa-scooter.praktikum-services.ru/order'
url_dzen = 'dzen.ru'

faq_data = [[MainPageLocators.first_question, MainPageLocators.first_answer, 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'],
           [MainPageLocators.second_question, MainPageLocators.second_answer, 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'],
           [MainPageLocators.third_question, MainPageLocators.third_answer, 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'],
           [MainPageLocators.fourth_question, MainPageLocators.fourth_answer, 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'],
           [MainPageLocators.fifth_question, MainPageLocators.fifth_answer, 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'],
           [MainPageLocators.sixth_question, MainPageLocators.sixth_answer, 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'],
           [MainPageLocators.seventh_question, MainPageLocators.seventh_answer, 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'],
           [MainPageLocators.eighth_question, MainPageLocators.eighth_answer, 'Да, обязательно. Всем самокатов! И Москве, и Московской области.']
           ]

order_data = [["Анна", "Иванова", "Москва, ул. Ленина, 10", "Сокольники", "+79191234567", "20.12.2027", "сутки", "чёрный жемчуг", "Позвонить перед доставкой"], 
              ["Дмитрий", "Смирнов", "Москва, ул. Кузнеций мост, 15", "Лубянка", "+79991237654","22.10.2027", "двое суток", "серая безысходность", "домофон не работает"]
              ]