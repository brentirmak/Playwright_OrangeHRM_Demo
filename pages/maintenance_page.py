class MaintenancePage:

    def __init__(self, page):
        self.page = page
        self.maintenance_menu = page.get_by_role("link", name="Maintenance")
        self.cancel_button = page.get_by_role("button", name="Cancel")
        
        # Purge Records
        self.maintenance_administrator_access_header = page.locator("xpath=//h6[contains(.,'Administrator Access')]")
        self.maintenance_password_field = page.locator("xpath=/html/body/div[1]/div[1]/div[1]/form/div[3]/div/div[2]/input")
        self.maintenance_login_button = page.locator("xpath=//button[@type='submit']")
        self.maintenance_purge_records_header = page.locator("xpath=//h6[contains(.,'Purge Records')]")
        self.maintenance_purge_records_submenu = page.locator("xpath=//span[@class='oxd-topbar-body-nav-tab-item'][contains(.,'Purge Records')]")
        self.maintenance_purge_records_candidate_records_menu_item = page.locator("xpath=//a[contains(.,'Candidate Records')]")
        self.maintenance_purge_candidate_records_header = page.locator("xpath=//h6[contains(.,'Purge Candidate Records')]")
        self.maintenance_purge_candidate_vacancy_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[1]/form/div[1]/div/div/div/div[2]/div/div/input")
        self.maintenance_purge_candidate_software_engineer_records_option = page.locator("xpath=//div[@role='option'][contains(.,'Software Engineer')]")
        self.maintenance_purge_candidate_senior_qa_lead_records_option = page.locator("xpath=//div[@role='option'][contains(.,'Senior QA Lead')]")
        self.maintenance_purge_candidate_search_button = page.locator("xpath=//button[@type='submit']")
        self.maintenance_purge_candidate_records_found_message = page.locator("xpath=//span[(contains(.,'Record Found') or contains(.,'Records Found')) and not(contains(.,'No Records Found'))]")
        self.maintenance_purge_candidate_records_purge_all_button = page.locator("xpath=//button[contains(.,'Purge All')]")
        self.maintenance_purge_candidate_confirm_purge_header = page.locator("xpath=//p[contains(.,'Purge Candidates')]")
        self.maintenance_purge_candidate_confirm_purge_button = page.locator("xpath=//button[contains(.,'Yes, Purge')]")
        self.maintenance_purge_candidate_no_records_found_message = page.locator("xpath=//p[contains(.,'No Records Found')]")
        self.maintenance_purge_candidate_successfully_purged_message = page.locator("xpath=//p[contains(.,'Successfully Purged')]")
        
        # Access Records
        self.maintenance_access_records_tab = page.locator("xpath=//a[contains(.,'Access Records')]")
        self.maintenance_access_records_download_personal_data_header = page.locator("xpath=//h6[contains(.,'Download Personal Data')]")
        self.maintenance_access_records_employee_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div[1]/form/div[1]/div/div/div/div[2]/div/div/input")
        self.maintenance_access_records_peter_mac_anderson_option = page.locator("xpath=//span[contains(.,'Peter Mac Anderson')]")
        self.maintenance_access_records_search_button = page.locator("xpath=//button[@type='submit'][contains(.,'Search')]")
        self.maintenance_access_records_selected_employee_header = page.locator("xpath=//h6[contains(.,'Selected Employee')]")
        self.maintenance_access_records_download_button = page.locator("xpath=//button[contains(.,'Download')]")

    def click_maintenance_menu(self):
        self.maintenance_menu.click()

    def click_cancel_button(self):
        self.cancel_button.click()

    def click_maintenance_password_field(self):
        self.maintenance_password_field.click()

    def enter_maintenance_password(self, maintenance_password):
        self.maintenance_password_field.fill(maintenance_password)

    def click_maintenance_login_button(self):
        self.maintenance_login_button.click()

    #############################################################################################################
    # Purge Records

    def click_maintenance_purge_records_submenu(self):
        self.maintenance_purge_records_submenu.click()

    def click_maintenance_purge_records_candidate_records_menu_item(self):
        self.maintenance_purge_records_candidate_records_menu_item.click()

    def click_maintenance_purge_candidate_vacancy_field(self):
        self.maintenance_purge_candidate_vacancy_field.click()

    def enter_maintenance_purge_candidate_vacancy_value(self, vacancy_name):
        if vacancy_name == "Software Engineer":
            self.maintenance_purge_candidate_vacancy_field.clear()
            self.maintenance_purge_candidate_vacancy_field.fill("Software Engineer")
            self.maintenance_purge_candidate_software_engineer_records_option.click()
        if vacancy_name == "Senior QA Lead":
            self.maintenance_purge_candidate_vacancy_field.clear()
            self.maintenance_purge_candidate_vacancy_field.fill("Senior QA Lead")
            self.maintenance_purge_candidate_senior_qa_lead_records_option.click()

    def click_maintenance_purge_candidate_search_button(self):
        self.maintenance_purge_candidate_search_button.click()

    def click_maintenance_purge_candidate_records_purge_all_button(self):
        self.maintenance_purge_candidate_records_purge_all_button.click()

    def click_maintenance_purge_candidate_confirm_purge_button(self):
        self.maintenance_purge_candidate_confirm_purge_button.click()

    #############################################################################################################
    # Access Records

    def click_maintenance_access_records_tab(self):
        self.maintenance_access_records_tab.click()

    def click_maintenance_access_records_employee_name_field(self):
        self.maintenance_access_records_employee_name_field.click()

    def enter_maintenance_access_records_employee_name_value(self, employee_name):
        if employee_name == "Peter Mac Anderson":
            self.maintenance_access_records_employee_name_field.fill(employee_name)
            self.maintenance_access_records_peter_mac_anderson_option.click()

    def click_maintenance_access_records_search_button(self):
        self.maintenance_access_records_search_button.click()

