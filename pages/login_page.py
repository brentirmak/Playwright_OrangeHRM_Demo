class LoginPage:

    def __init__(self, page):
        self.page = page
        self.dashboard_page_header = page.locator("xpath=//h6[contains(.,'Dashboard')]")
        self.my_actions_header = page.locator("xpath=//p[contains(.,'My Actions')]")
        
        self.login_username_field = page.locator("xpath=//input[@name='username']")
        self.login_password_field = page.locator("xpath=//input[@name='password']")
        self.login_submit_button = page.locator("xpath=//button[@type='submit']")

    def login(self, username, password):
        self.click_login_username_field()
        self.enter_login_username_value(username)
        self.click_login_password_field()
        self.enter_login_password_value(password)
        self.click_login_submit_button()

    def click_login_username_field(self):
        self.login_username_field.click()
        self.login_username_field.clear()

    def enter_login_username_value(self, username):
        self.login_username_field.fill(username)

    def click_login_password_field(self):
        self.login_password_field.click()
        self.login_password_field.clear()

    def enter_login_password_value(self, password):
        self.login_password_field.fill(password)

    def click_login_submit_button(self):
        self.login_submit_button.click()

    def wait_for_login_success(self):
        self.page.wait_for_url("**/dashboard/index",timeout=30000)