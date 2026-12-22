import re
from playwright.sync_api import expect
import time

class RecruitmentPage:

    def __init__(self, page):
        self.page = page
        self.recruitment_menu = page.locator(".oxd-main-menu").get_by_role("link", name="Recruitment")
        self.recruitment_candidates_tab = page.locator("//a[contains(.,'Candidates')]")
        self.recruitment_vacancies_tab = page.locator("//a[contains(.,'Vacancies')]")

        ########################################################################################################################################
        # Candidates section/page
        #
        self.recruitment_candidates_submenu = page.get_by_role("link", name="Candidates")
        self.recruitment_candidates_candidates_header = page.locator("xpath=//h5[contains(.,'Candidates')]")
        # Add
        self.recruitment_candidates_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.recruitment_candidates_add_candidate_header = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Add Candidate')]")
        self.recruitment_candidates_add_candidate_first_name_field = page.locator("//input[@name='firstName']")
        self.recruitment_candidates_add_candidate_last_name_field = page.locator("//input[@name='lastName']")
        self.recruitment_candidates_add_candidate_vacancy_dropdown = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div/div/div[2]/div/div/div[2]/i")
        self.recruitment_candidates_add_candidate_select_principle_qa_test_option = page.locator("//span[contains(.,'Principle QA Test')]")
        self.recruitment_candidates_add_candidate_email_address_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[3]/div/div[1]/div/div[2]/input")
        self.recruitment_candidates_add_candidate_save_button = page.locator("//button[contains(.,'Save')]")
        self.recruitment_candidates_add_candidate_new_record_saved = page.locator("//p[contains(.,'Successfully Saved')]")
        # Delete
        self.recruitment_candidates_delete_candidate_delete_all_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[2]/div[3]/div/div[1]/div/div[1]/div/label/span/i")
        self.recruitment_candidates_delete_candidate_delete_selected_button = page.locator("xpath=//button[@type='button'][contains(.,'Delete Selected')]")
        self.recruitment_candidates_delete_candidate_confirm_delete_button = page.locator("xpath=//button[@type='button'][contains(.,'Yes, Delete')]")
        self.recruitment_candidates_delete_candidate_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        # Search
        self.recruitment_candidates_search_candidate_job_title_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[1]")
        self.recruitment_candidates_search_candidate_job_title_software_engineer_option = page.locator("xpath=//div[@role='option'][contains(.,'Software Engineer')]")
        self.recruitment_candidates_search_candidate_vacancy_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[2]")
        self.recruitment_candidates_search_candidate_principle_qa_test_option = page.locator("xpath=//span[contains(.,'Principle QA Test')]")
        self.recruitment_candidates_search_candidate_hiring_manager_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[3]")
        self.recruitment_candidates_search_candidate_charles_carter_option = page.locator("xpath=//div[@role='option'][contains(.,'Charles Carter')]")
        self.recruitment_candidates_search_candidate_status_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[4]")
        self.recruitment_candidates_search_candidate_status_application_initiated_option = page.locator("xpath=//span[contains(.,'Application Initiated')]")
        self.recruitment_candidates_search_candidate_candidate_name_field = page.locator("xpath=//input[contains(@placeholder,'Type for hints...')]")
        self.recruitment_candidates_search_candidate_candidate_name_field_value = page.locator("xpath=//span[contains(.,'Mike  Jones')]")
        self.recruitment_candidates_search_candidate_keywords_field = page.locator("xpath=//input[contains(@placeholder,'Enter comma seperated words...')]")
        self.recruitment_candidates_search_candidate_search_button = page.locator("xpath=//button[contains(.,'Search')]")
        self.recruitment_candidates_search_candidate_record_found_header = page.locator("xpath=//span[contains(.,'(1) Record Found')]")
        self.recruitment_candidates_search_candidate_records_found_header = page.locator("span", has_text=re.compile(r"Records? Found"))
        self.recruitment_candidates_search_candidate_no_record_found_header = page.locator("xpath=//span[@class='oxd-text oxd-text--span'][contains(.,'No Records Found')]")

        ########################################################################################################################################
        # Vacancies section/page
        #
        self.recruitment_vacancies_submenu = page.get_by_role("link", name="Vacancies")
        self.recruitment_vacancies_vacancies_header = page.locator("xpath=//h5[contains(.,'Vacancies')]")
        # Add
        self.recruitment_vacancies_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.recruitment_vacancies_add_vacancy_header = page.locator("xpath=//h6[text()='Add Vacancy']")
        self.recruitment_vacancies_add_vacancy_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div[1]/div/div[2]/input")
        self.recruitment_vacancies_add_vacancy_job_title_dropdown = page.locator("xpath=//div[@class='oxd-select-text-input'][contains(.,'-- Select --')]")
        self.recruitment_vacancies_add_vacancy_job_title_software_engineer_option = page.locator("xpath=//span[contains(.,'Software Engineer')]")
        self.recruitment_vacancies_add_vacancy_description_field = page.locator("xpath=//textarea[@placeholder='Type description here']")
        self.recruitment_vacancies_add_vacancy_hiring_manager_field = page.get_by_role("textbox", name="Type for hints...")
        self.recruitment_vacancies_add_vacancy_hiring_manager_charles_carter_option = page.get_by_text("Charles Carter")
        self.recruitment_vacancies_add_vacancy_save_button = page.locator("xpath=//button[@type='submit'][contains(.,'Save')]")
        self.recruitment_vacancies_add_vacancy_already_exists_message = page.locator("xpath=//span[contains(.,'Already exists')]")
        # Edit
        self.recruitment_vacancies_edit_vacancy_edit_vacancy_title = page.locator("//h6[contains(.,'Edit Vacancy')]")
        # Delete
        self.recruitment_vacancies_delete_vacancy_delete_all_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[2]/div[3]/div/div[1]/div/div[1]/div/label/span/i")
        self.recruitment_vacancies_delete_vacancy_delete_selected_button = page.locator("xpath=//button[@type='button'][contains(.,'Delete Selected')]")
        self.recruitment_vacancies_delete_vacancy_confirm_delete_button = page.locator("xpath=//button[@type='button'][contains(.,'Yes, Delete')]")
        self.recruitment_vacancies_delete_vacancy_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        # Search
        self.recruitment_vacancies_search_vacancy_job_title_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[1]")
        self.recruitment_vacancies_search_vacancy_job_title_software_engineer_option = page.locator("xpath=//div[@role='option'][contains(.,'Software Engineer')]")
        self.recruitment_vacancies_search_vacancy_vacancy_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[2]")
        self.recruitment_vacancies_search_vacancy_job_title_principle_qa_test_option = page.locator("xpath=//span[contains(.,'Principle QA Test')]")
        self.recruitment_vacancies_search_vacancy_hiring_manager_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[3]")
        self.recruitment_vacancies_search_vacancy_charles_carter_option = page.locator("xpath=//span[contains(.,'Charles Carter')]")
        self.recruitment_vacancies_search_vacancy_status_dropdown = page.locator("xpath=(//div[@class='oxd-select-text-input'][contains(.,'-- Select --')])[4]")
        self.recruitment_vacancies_search_vacancy_active_option = page.locator("xpath=//div[@role='option'][contains(.,'Active')]")
        self.recruitment_vacancies_search_vacancy_search_button = page.locator("xpath=//button[contains(.,'Search')]")
        self.recruitment_vacancies_search_vacancy_record_found_header = page.get_by_text(re.compile(r"\(\d+\)\s+Records?\s+Found"))
        self.recruitment_vacancies_search_vacancy_records_found_header = page.locator("span", has_text=re.compile(r"Records? Found"))
    ########################################################################################################################################
    # Recruitment section/page methods
    #
    def click_recruitment_menu(self):
        self.recruitment_menu.click()

    def click_recruitment_candidates_tab(self):
        self.recruitment_candidates_tab.click()

    def click_recruitment_vacancies_tab(self):
        self.recruitment_vacancies_tab.click()

    ########################################################################################################################################
    # Candidates section/page methods
    # Add
    def click_recruitment_candidates_add_button(self):
        self.recruitment_candidates_add_button.click()

    def click_recruitment_candidates_add_candidate_first_name_field(self):
        self.recruitment_candidates_add_candidate_first_name_field.click()
    
    def enter_recruitment_candidates_add_candidate_first_name_field(self, first_name):
        self.recruitment_candidates_add_candidate_first_name_field.fill(first_name)
    
    def click_recruitment_candidates_add_candidate_last_name_field(self):
        self.recruitment_candidates_add_candidate_last_name_field.click()
        
    def enter_recruitment_candidates_add_candidate_last_name_field(self, last_name):
        self.recruitment_candidates_add_candidate_last_name_field.fill(last_name)
    
    def click_recruitment_candidates_add_candidate_vacancy_dropdown(self):
        self.recruitment_candidates_add_candidate_vacancy_dropdown.click()
    
    def select_recruitment_candidates_add_candidate_select_principle_qa_test_option(self):
        self.recruitment_candidates_add_candidate_select_principle_qa_test_option.click()
    
    def click_recruitment_candidates_add_candidate_email_address_field(self):
        self.recruitment_candidates_add_candidate_email_address_field.click()
    
    def enter_recruitment_candidates_add_candidate_email_address_field(self, email_address):
        self.recruitment_candidates_add_candidate_email_address_field.fill(email_address)
    
    def click_recruitment_candidates_add_candidate_save_button(self):
        self.recruitment_candidates_add_candidate_save_button.click()

    # Search
    def click_recruitment_candidates_search_candidate_vacancy_dropdown(self):
        self.recruitment_candidates_search_candidate_vacancy_dropdown.click()

    def select_recruitment_candidates_search_vacancy_vacancy_dropdown_option(self,vacancy):
        if vacancy == "Principle QA Test":
            self.recruitment_candidates_search_candidate_principle_qa_test_option.click()

    def click_recruitment_candidates_search_vacancy_hiring_manager_dropdown(self):
        self.recruitment_candidates_search_candidate_hiring_manager_dropdown.click()
    
    def select_recruitment_candidates_search_vacancy_hiring_manager_dropdown_option(self,hiring_manager):
        if hiring_manager == "Charles Carter":
            self.recruitment_candidates_search_candidate_charles_carter_option.click()

    def click_recruitment_candidates_search_candidate_status_dropdown(self):
        self.recruitment_candidates_search_candidate_status_dropdown.click()

    def select_recruitment_candidates_search_candidate_status_application_initiated_option(self, status):
        if status == "Application Initiated":
            self.recruitment_candidates_search_candidate_status_application_initiated_option.click()

    def click_recruitment_candidates_search_candidate_candidate_name_field(self):
        self.recruitment_candidates_search_candidate_candidate_name_field.click()

    def enter_recruitment_candidates_search_candidate_candidate_name_field_value(self, candidate_name):
        if candidate_name == "Mike Jones":
            candidate_search_criteria = "Mike"
            self.recruitment_candidates_search_candidate_candidate_name_field.fill(candidate_search_criteria)
            time.sleep(1)
            self.recruitment_candidates_search_candidate_candidate_name_field_value.click()

    def click_recruitment_candidates_search_candidate_keywords_field(self):
        self.recruitment_candidates_search_candidate_keywords_field.click()

    def enter_recruitment_candidates_search_candidate_keywords_field_value(self,keywords):
        self.recruitment_candidates_search_candidate_keywords_field.fill(keywords)

    def click_recruitment_candidates_search_candidate_search_button(self):
        self.recruitment_candidates_search_candidate_search_button.click()

    # Delete
    def click_recruitment_candidates_delete_candidate_delete_all_checkbox(self):
        self.recruitment_candidates_delete_candidate_delete_all_checkbox.click()

    def click_recruitment_candidates_delete_candidate_delete_selected_button(self):
        self.recruitment_candidates_delete_candidate_delete_selected_button.click(timeout=5000)

    def click_recruitment_candidates_delete_candidate_confirm_delete_button(self):
        self.recruitment_candidates_delete_candidate_confirm_delete_button.click()

    ########################################################################################################################################
    # Vacancies section/page methods
    # Add
    def click_recruitment_vacancies_add_button(self):
        self.recruitment_vacancies_add_button.click()

    def click_recruitment_vacancies_add_vacancy_name_field(self):
        self.recruitment_vacancies_add_vacancy_name_field.click()

    def enter_recruitment_vacancies_add_vacancy_name_field_value(self, vacancy_name):
        self.recruitment_vacancies_add_vacancy_name_field.fill(vacancy_name)

    def click_recruitment_vacancies_add_vacancy_job_title_dropdown(self):
        self.recruitment_vacancies_add_vacancy_job_title_dropdown.click()

    def select_recruitment_vacancies_add_vacancy_job_title_dropdown_option(self, job_title):
        self.recruitment_vacancies_add_vacancy_job_title_software_engineer_option.click()

    def click_recruitment_vacancies_add_vacancy_description_field(self):
        self.recruitment_vacancies_add_vacancy_description_field.click()

    def enter_recruitment_vacancies_add_vacancy_description_field_value(self, vacancy_description):
        self.recruitment_vacancies_add_vacancy_description_field.fill(vacancy_description)

    def click_recruitment_vacancies_add_vacancy_hiring_manager_field(self):
        self.recruitment_vacancies_add_vacancy_hiring_manager_field.click()

    def enter_recruitment_vacancies_hiring_manager(self, initial_character):
        self.recruitment_vacancies_add_vacancy_hiring_manager_field.fill(initial_character)
        self.recruitment_vacancies_add_vacancy_hiring_manager_charles_carter_option.first.click()

    def click_recruitment_vacancies_add_vacancy_save_button(self):
        self.recruitment_vacancies_add_vacancy_save_button.click()

    # Search
    def click_recruitment_vacancies_search_vacancy_job_title_dropdown(self):
        self.recruitment_vacancies_search_vacancy_job_title_dropdown.click()

    def select_recruitment_vacancies_search_vacancy_job_title_dropdown_option(self,job_title):
        if job_title == "Software Engineer":
            self.recruitment_vacancies_search_vacancy_job_title_software_engineer_option.click()

    def click_recruitment_vacancies_search_vacancy_vacancy_dropdown(self):
        self.recruitment_vacancies_search_vacancy_vacancy_dropdown.click()

    def select_recruitment_vacancies_search_vacancy_job_title_principle_qa_test_dropdown_option(self, vacancy_name):
        if vacancy_name == "Principle QA Test":
             self.recruitment_vacancies_search_vacancy_job_title_principle_qa_test_option.click()

    def click_recruitment_vacancies_search_vacancy_hiring_manager_dropdown(self):
        self.recruitment_vacancies_search_vacancy_hiring_manager_dropdown.click()

    def select_recruitment_vacancies_search_vacancy_charles_carter_dropdown_option(self,hiring_manager):
        if hiring_manager == "Charles Carter":
            self.recruitment_vacancies_search_vacancy_charles_carter_option.click()

    def click_recruitment_vacancies_search_vacancy_status_dropdown(self):
        self.recruitment_vacancies_search_vacancy_status_dropdown.click()

    def select_recruitment_vacancies_search_vacancy_active_dropdon_option(self, status):
        if status == "Active":
            self.recruitment_vacancies_search_vacancy_active_option.click()

    def click_recruitment_vacancies_search_vacancy_search_button(self):
        self.recruitment_vacancies_search_vacancy_search_button.click()

    # Delete
    def click_recruitment_vacancies_delete_vacancy_delete_all_checkbox(self):
        self.recruitment_vacancies_delete_vacancy_delete_all_checkbox.click()

    def click_recruitment_vacancies_delete_vacancy_delete_selected_button(self):
        self.recruitment_vacancies_delete_vacancy_delete_selected_button.click(timeout=5000)

    def click_recruitment_vacancies_delete_vacancy_confirm_delete_button(self):
        self.recruitment_vacancies_delete_vacancy_confirm_delete_button.click()
