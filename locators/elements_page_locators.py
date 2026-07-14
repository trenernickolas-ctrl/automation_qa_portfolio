from selenium.webdriver.common.by import By


class TextBoxPageLocators:

    # form fields

    FULL_NAME = (By.CSS_SELECTOR, "input[id='userName']")
    EMAIL = (By.CSS_SELECTOR, "input[id='userEmail']")
    CURRENT_ADDRESS = (By.CSS_SELECTOR, "textarea[id='currentAddress']")
    PERMANENT_ADDRESS = (By.CSS_SELECTOR, "textarea[id='permanentAddress']")
    SUBMIT = (By.CSS_SELECTOR, "button[id='submit']")

    #created form

    CREATED_FULL_NAME = (By.CSS_SELECTOR, "p[id='name']")  # Или просто (By.ID, "name")
    CREATED_EMAIL = (By.CSS_SELECTOR, "p[id='email']")  # Или просто (By.ID, "email")
    CREATED_CURRENT_ADDRESS = (By.CSS_SELECTOR, "p[id='currentAddress']")  # Или просто (By.ID, "currentAddress")
    CREATED_PERMANENT_ADDRESS = (By.CSS_SELECTOR, "p[id='permanentAddress']")  # Или просто (By.ID, "permanentAddress")