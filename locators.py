from selenium.webdriver.common.by import By


class Locators:
    
    # ===== ГЛАВНАЯ СТРАНИЦА =====
    # Основная кнопка входа
    MAIN_LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")
    
    # Шапка - личный кабинет
    HEADER_PROFILE_LINK = (By.XPATH, "//p[text()='Личный Кабинет']")
    
    # Навигация в шапке
    HEADER_CONSTRUCTOR = (By.LINK_TEXT, "Конструктор")  # По тексту ссылки
    HEADER_LOGO = (By.CSS_SELECTOR, "[class*='header__logo']")
    
    # Индикатор авторизации
    ORDER_BUTTON = (By.XPATH, "//button[contains(., 'Оформить заказ')]")
    
    
    # ===== ФОРМА АВТОРИЗАЦИИ =====
    # Заголовок формы
    LOGIN_TITLE = (By.XPATH, "//h2[contains(., 'Вход')]")
    
    # Поля ввода
    LOGIN_EMAIL_FIELD = (By.CSS_SELECTOR, "input[name='name']")
    LOGIN_PASSWORD_FIELD = (By.CSS_SELECTOR, "input[name='Пароль']")
    
    # Кнопка отправки
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//form//button[contains(., 'Войти')]")
    
    # Дополнительные ссылки
    REGISTER_LINK = (By.LINK_TEXT, "Зарегистрироваться")
    RECOVER_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")
    
    
    # ===== ФОРМА РЕГИСТРАЦИИ =====
    # Поля регистрации
    REG_NAME_FIELD = (By.XPATH, "//label[contains(., 'Имя')]/following-sibling::input")
    REG_EMAIL_FIELD = (By.XPATH, "//label[contains(., 'Email')]/following-sibling::input")
    REG_PASSWORD_FIELD = (By.CSS_SELECTOR, "input[type='password']")
    
    # Кнопка регистрации
    REG_SUBMIT_BUTTON = (By.XPATH, "//button[contains(., 'Зарегистрироваться')]")
    
    # Сообщения об ошибках
    PASSWORD_ERROR_MESSAGE = (By.CSS_SELECTOR, ".input__error")
    
    # Ссылка на вход
    REG_LOGIN_LINK = (By.LINK_TEXT, "Войти")
    
    
    # ===== ЛИЧНЫЙ КАБИНЕТ =====
    # Выход из системы
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(., 'Выход')]")
    
    # Профиль пользователя
    PROFILE_NAME_FIELD = (By.CSS_SELECTOR, "input[value]")
    PROFILE_EMAIL_FIELD = (By.CSS_SELECTOR, "input[name='name']")
    
    
    # ===== КОНСТРУКТОР БУРГЕРОВ =====
    # Категории ингредиентов
    BUNS_CATEGORY = (By.XPATH, "//span[contains(text(),'Булки')]")
    SAUCES_CATEGORY = (By.XPATH, "//span[contains(@class,'text_type_main-default') and (text())='Соусы']")
    TOPPINGS_CATEGORY = (By.XPATH, "//span[contains(text(),'Начинки')]")
    # Активная категория
    ACTIVE_CATEGORY = (By.CSS_SELECTOR, ".tab_tab_type_current__2BEPc")
    
    
    # ===== ВОССТАНОВЛЕНИЕ ДОСТУПА =====
    # Ссылка для возврата к авторизации
    RECOVERY_LOGIN_LINK = (By.LINK_TEXT, "Войти")