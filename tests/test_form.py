import pytest
import os
from selene import browser, be, have
from selene import query
import time

@pytest.fixture
def setup_browser():
    try:
        browser.config.timeout = 1
        browser.config.window_width = 1280
        browser.config.window_height = 1280
        browser.open('https://demoqa.com/automation-practice-form')
        time.sleep(2)
        
        yield
        
    finally:
        
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f'screenshot_{timestamp}.png'
            browser.driver.save_screenshot(filename)
            print(f"Скриншот сохранен: {filename}")
        except Exception as e:
            print(f"Не удалось сделать скриншот: {e}")
        
        if browser.driver:
            browser.quit()

def test_fill_first_name(setup_browser):
    print('Test start..')
    # First Name-------------------------------------------------
    browser.element('#firstName').should(be.clickable)
    browser.element('#firstName').click().type('Ivan')

    time.sleep(0.5)

    value = browser.element('#firstName').get(query.value)
    print(f'Результат: "{value}"')
    assert value == 'Ivan'
    print('Успех!')
    time.sleep(1)
    # Last Name-------------------------------------------------
    browser.element('#firstName').should(be.clickable)
    browser.element('#lastName').should(be.clickable)
    browser.element('#lastName').click().type('Ivanov')
    
    time.sleep(0.5)

    value = browser.element('#lastName').get(query.value)
    print(f'Результат: "{value}"')
    assert value == 'Ivanov'
    print('Успех!')
    time.sleep(1)

    # User email -------------------------------------------------
    browser.element('#firstName').should(be.clickable)
    browser.element('#userEmail').should(be.clickable)
    browser.element('#userEmail').click().type('ivanovivan@gmail.com')
    
    time.sleep(0.5)

    value = browser.element('#userEmail').get(query.value)
    print(f'Результат: "{value}"')
    assert value == 'ivanovivan@gmail.com'
    print('Успех!')
    time.sleep(1)

    # Gender -------------------------------------------------
    browser.element('#firstName').should(be.clickable)
    browser.element('label[for="gender-radio-1"]').click()
    
    time.sleep(0.5)
    browser.element('#gender-radio-1').should(have.attribute('checked'))
    print('Успех! Выбрана male')
    time.sleep(1)
    
    # Mobile -------------------------------------------------
    browser.element('#firstName').should(be.clickable)
    browser.element('#userNumber').should(be.clickable)
    browser.element('#userNumber').click().type('8888888888')
    
    time.sleep(0.5)

    value = browser.element('#userNumber').get(query.value)
    print(f'Результат: "{8888888888}"')
    assert value == '8888888888'
    print('Успех!')
    time.sleep(1)


    # Date of Birth -------------------------------------------------
    browser.element('#dateOfBirthInput').click()
    time.sleep(0.5)
    browser.element('.react-datepicker__month-select').click()
    browser.element('option[value="5"]').click()
    time.sleep(0.3)

    browser.element('.react-datepicker__year-select').click()
    browser.element('option[value="1991"]').click()
    time.sleep(0.3)
    
    browser.element('.react-datepicker__day--018').click()
    time.sleep(0.5)

    selected_date = browser.element('#dateOfBirthInput').get(query.value)
    assert selected_date == '18 Jun 1991', f'Дата не равна 18 Jun 1991'

    # Subjects container -------------------------------------------------
    print("Выбираем предметы...")

    browser.element('#subjectsInput').type('English')
    browser.element('#subjectsInput').press_enter()
    time.sleep(0.3)

    browser.element('#subjectsInput').type('Chemistry')
    browser.element('#subjectsInput').press_enter()
    time.sleep(0.3)

    browser.element('#subjectsInput').type('Computer Science')
    browser.element('#subjectsInput').press_enter()
    time.sleep(0.3)

    print('Предметы выбраны!')

    value = browser.element('#subjectsInput').get(query.value)
    print(f"Текст в поле: '{value}'")

    # Hobbies -------------------------------------------------
    print("Выбираем хобби...")
    browser.element('label[for="hobbies-checkbox-2"]').click()
    time.sleep(0.3)

    browser.element('label[for="hobbies-checkbox-3"]').click() 
    time.sleep(0.3)

    # Upload Picture -------------------------------------------------
    print('Загружаем картинку')
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, 'test_data', 'test_image.jpg')
    time.sleep(0.3)
    browser.element('#uploadPicture').set_value(file_path)
    print(f'Файл загружен: {os.path.basename(file_path)}')
    time.sleep(0.3)
    # Adress -------------------------------------------------
    browser.element('#currentAddress').type('Nowhere St. 17 hq 28')
    
    assert browser.element('#currentAddress').get(query.value) == 'Nowhere St. 17 hq 28', f'Адрес не введен в поле'
    time.sleep(2)
    print('Адресс введен!')

     # State and City -------------------------------------------------
    browser.element('#state').click()
    time.sleep(0.5)
    browser.element('#react-select-3-option-1').click()
    time.sleep(0.3)
    browser.element('#city').click()
    browser.element('#react-select-4-option-1').click()
    print('Город и штат выбраны')
    time.sleep(2)

    print('Все поля заполнены, отправляю данные!')
    time.sleep(2)
    browser.element('#submit').click()
    
    print('Данные отправлены!')
    time.sleep(2)