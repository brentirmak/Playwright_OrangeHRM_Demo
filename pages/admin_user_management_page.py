from playwright.sync_api import Page, expect
import re
class AdminUserManagementPage:

    def __init__(self, page):
        self.page = page

        #####################################################################################################################
        # Admin section identifiers
        #####################################################################################################################
        self.admin_menu = page.get_by_role("link", name="Admin")

        #####################################################################################################################
        # User Management section identifiers
        #####################################################################################################################
        #self.admin_user_management_system_users_label = page.locator("//h5[contains(.,'System Users')]")
        self.admin_default_user_management_system_users_label = page.locator("//h5[contains(.,'System Users')]")

        # Search user
        self.search_button = page.get_by_role("button", name="Search")
        self.user_management_users_search_button = page.locator("xpath=//button[contains(.,'Search')]")
        self.username_field = page.get_by_role("textbox").nth(1)
        self.reset_button = page.locator("xpath=//button[@type='button'][contains(.,'Reset')]")
        self.user_role_dropdown = page.get_by_text("-- Select --").first
        self.admin_option = page.get_by_role("option", name="Admin")
        self.employee_name_field = page.get_by_role("textbox", name="Type for hints...")
        self.status_dropdown = page.get_by_text("Status-- Select --")
        self.enabled_option = page.get_by_role("option", name="Enabled")
        self.search_user_result_found = page.locator("xpath=//span[contains(., 'Record Found') or contains(., 'Records Found')]")
        self.steve_smith_user_found = page.get_by_role("table").get_by_text("Steve Smith")
        # Add User
        self.add_button = page.locator("//button[contains(.,'Add')]")
        self.admin_user_management_add_user_header = page.locator("//h6[contains(.,'Add User')]")
        self.user_role_dropdown = page.locator("(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[1]")
        self.employee_name_field_suggestion = page.get_by_text("FName Mname LName")
        self.create_username_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[4]/div/div[2]/input")
        self.create_password_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[1]/div/div[2]/input")
        self.confirm_create_password_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[2]/div/div[2]/input")
        self.save_button = page.get_by_role("button", name="Save")
        self.admin_new_user_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        # Delete User
        self.admin_user_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        self.admin_user_delete_prompt = page.get_by_text("Are you Sure?")
        self.delete_button = page.get_by_role("button", name=" Yes, Delete")
        self.user_records = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[2]/div[2]/div/span")
        # Bulk Delete
        self.admin_user_management_system_users_all_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[2]/div[3]/div/div[1]/div/div[1]/div/label/span/i")
        self.admin_user_management_system_users_delete_selected_button = page.locator("xpath=//button[@type='button'][contains(.,'Delete Selected')]")
        self.admin_user_management_system_users_delete_confirmation_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_user_management_system_users_delete_successful_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        self.admin_user_management_system_users_one_record_found_header = page.locator("xpath=//span[contains(.,'(1) Record Found')]")

    #####################################################################################################################
    # Admin page/section methods
    #####################################################################################################################
    def click_admin_menu(self):
        self.admin_menu.click()
        self.page.wait_for_load_state("networkidle")
    ################################################

    #####################################################################################################################
    # User Management section methods
    #####################################################################################################################
    def go_to_admin_user_management_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers", timeout=35000)
    
    def enter_username(self, username):
        self.username_field.fill(username)
        self.page.wait_for_load_state("networkidle")

    def click_search_button(self):
        self.search_button.click()
        self.page.wait_for_load_state("networkidle")

    def click_user_search_button(self):
        self.user_management_users_search_button.click()

    def click_reset_button(self):
        self.reset_button.click()
        self.page.wait_for_load_state("networkidle")
    
    def click_user_role_dropdown(self):
        self.user_role_dropdown.click()
        self.page.wait_for_load_state("networkidle")
    
    def click_admin_option(self):
        self.admin_option.click()
        self.page.wait_for_load_state("networkidle")

    def click_employee_name_field(self):
        self.employee_name_field.click()
        self.page.wait_for_load_state("networkidle")

    def enter_employee_name(self, employee_name=""):
        if employee_name == "Steve Smith":
            self.employee_name_field.fill(employee_name)
            self.page.wait_for_load_state("networkidle")
            self.page.get_by_text(employee_name).click()
            self.page.wait_for_load_state("networkidle")

    def click_status_dropdown(self):
        self.status_dropdown.click()
        self.page.wait_for_load_state("networkidle")

    def click_enabled_option(self):
        self.enabled_option.click()
        self.page.wait_for_load_state("networkidle")

    def click_add_button(self):
        self.add_button.click()
        self.page.wait_for_load_state("networkidle")

    def click_user_role_dropdown(self):
        self.user_role_dropdown.click()
        self.page.wait_for_load_state("networkidle")

    def click_create_username_field(self):
        self.create_username_field.click()
        self.page.wait_for_load_state("networkidle")

    def enter_create_username(self, username):
        self.create_username_field.fill(username)
        self.page.wait_for_load_state("networkidle")

    def click_create_password_field(self):
        self.create_password_field.click()
        self.page.wait_for_load_state("networkidle")

    def enter_create_password(self, password):
        self.create_password_field.fill(password)
        self.page.wait_for_load_state("networkidle")

    def click_confirm_create_password_field(self):
        self.confirm_create_password_field.click()
        self.page.wait_for_load_state("networkidle")

    def enter_confirm_create_password(self,password):
        self.confirm_create_password_field.fill(password)
        self.page.wait_for_load_state("networkidle")

    def click_save_button(self):
        self.save_button.click()
        self.page.wait_for_load_state("networkidle")

    def click_trashbin_of_tobedeleted_item(self, employee_name):
        row = self.page.locator("div.oxd-table-card").filter(has_text=employee_name)
        row.get_by_role("button").filter(has=self.page.locator("i.bi-trash")).click()
        self.page.wait_for_load_state("networkidle")

    def click_delete_button(self):
        self.delete_button.click()
        self.page.wait_for_load_state("networkidle")

    # Bulk Delete
    def click_admin_user_management_system_users_all_checkbox(self):
        self.admin_user_management_system_users_all_checkbox.click()

    def click_admin_user_management_system_users_delete_selected_button(self):
        self.admin_user_management_system_users_delete_selected_button.click()

    def click_admin_user_management_system_users_delete_confirmation_button(self):
        self.admin_user_management_system_users_delete_confirmation_button.click()
