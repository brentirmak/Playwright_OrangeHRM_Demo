from playwright.sync_api import Page, expect
import re
class AdminJobPage:

    def __init__(self, page):
        self.page = page

        #####################################################################################################################
        # Admin section identifiers
        #####################################################################################################################
        self.admin_menu = page.get_by_role("link", name="Admin")

        #####################################################################################################################
        # User Management section identifiers
        #####################################################################################################################
        self.admin_user_management_system_users_label = page.locator("//h5[contains(.,'System Users')]")
       
        #####################################################################################################################
        # Job section identifiers
        #####################################################################################################################
        self.job_submenu = page.get_by_role("listitem").filter(has_text="Job")
        self.job_titles_submenu = page.get_by_role("menuitem", name="Job Titles")
        self.pay_grades_submenu = page.locator("xpath=//a[contains(.,'Pay Grades')]")
        self.employment_status_submenu = page.get_by_role("menuitem", name="Employment Status")
        self.job_categories_submenu = page.get_by_role("menuitem", name="Job Categories")
        self.work_shifts_submenu = page.get_by_role("menuitem", name="Work Shifts")

        # Add Job Title identifiers
        self.admin_job_titles_header = page.locator("xpath=//h6[contains(.,'Job Titles')]")
        self.admin_job_titles_automation_tester_entry = page.get_by_text("Automaton Tester", exact=True)
        self.admin_job_titles_qa_engineer_entry = page.get_by_text("QA Engineer", exact=True)
        self.admin_job_titles_job_description_column_header = page.locator("xpath=//div[@class='oxd-table-header-cell oxd-padding-cell oxd-table-th'][contains(.,'Job Description')]")
        self.admin_job_titles_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.admin_job_titles_add_job_title_header = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Add Job Title')]")
        self.admin_job_titles_add_job_title_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.admin_job_titles_add_job_title_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_job_titles_add_job_title_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Delete Job Title identifiers
        self.admin_job_titles_delete_job_title_delete_selected_button = page.locator("xpath=//button[contains(.,'Delete Selected')]")
        self.admin_job_titles_delete_job_title_delete_confirmation_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_job_titles_delete_job_title_delete_confirmation_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Add Pay Grades Identifiers
        self.admin_job_pay_grades_header = page.locator("xpath=//h6[contains(.,'Pay Grades')]")
        self.admin_job_pay_grades_currency_column_header = page.locator("xpath=//div[@class='oxd-table-header-cell oxd-padding-cell oxd-table-th'][contains(.,'Currency')]")
        self.admin_job_pay_grades_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.admin_job_pay_grades_add_pay_grade_header = page.locator("xpath=//h6[contains(.,'Add Pay Grade')]")
        self.admin_job_pay_grades_add_pay_grade_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/input")
        self.admin_job_pay_grades_add_pay_grade_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_job_pay_grades_edit_pay_grade_header = page.locator("xpath=//h6[contains(.,'Edit Pay Grade')]")

        # Delete Pay Grades identifiers
        self.admin_job_pay_grades_delete_pay_grade_delete_selected_button = page.locator("xpath=//button[contains(.,'Delete Selected')]")
        self.admin_job_pay_grades_delete_pay_grade_delete_confirmation_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_job_pay_grades_delete_pay_grade_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Add Employment Status identifiers
        self.admin_job_employment_status_header = page.locator("xpath=//h6[contains(.,'Employment Status')]")
        self.admin_job_employment_status_column_header = page.locator("xpath=//div[@class='oxd-table-header-cell oxd-padding-cell oxd-table-th'][contains(.,'Employment Status')]")
        self.admin_job_employment_status_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.admin_job_employment_status_add_employment_status_header = page.locator("xpath=//h6[contains(.,'Add Employment Status')]")
        self.admin_job_employment_status_add_employment_status_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.admin_job_employment_status_full_time_permanent_record = page.get_by_text("Full-Time Permanent",exact=True)
        self.admin_job_employment_status_full_time_contract_record = page.get_by_text("Full-Time Contract",exact=True)
        self.admin_job_employment_status_add_employment_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_job_employment_status_add_employment_status_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Delete Employment Status identifiers
        self.admin_job_employment_status_delete_status_delete_selected_button = page.locator("xpath=//button[contains(.,'Delete Selected')]")
        self.admin_job_employment_status_delete_status_delete_confirmation_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_job_employment_status_delete_status_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Add Job Categories identifiers
        self.admin_job_categories_header = page.locator("xpath=//h6[contains(.,'Job Categories')]")
        self.admin_job_categories_job_category_column_header = page.locator("xpath=//div[@class='oxd-table-header-cell oxd-padding-cell oxd-table-th'][contains(.,'Job Category')]")
        self.officials_and_managers_job_category = page.locator("xpath=//div[@class='oxd-table-cell oxd-padding-cell'][contains(.,'Officials and Managers')]")
        self.admin_job_categories_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.admin_job_categories_add_job_category_header = page.locator("xpath=//h6[contains(.,'Add Job Category')]")
        self.admin_job_categories_add_job_category_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.admin_job_categories_add_job_category_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_job_categories_add_job_category_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Delete Job Categories identifiers
        self.admin_job_categories_delete_category_trash_icon = page.locator("(//i[@class='oxd-icon bi-trash'])[1]")
        self.admin_job_categories_delete_category_delete_selected_button = page.locator("xpath=//button[contains(.,'Delete Selected')]")
        self.admin_job_categories_delete_category_delete_confirmation_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_job_categories_delete_category_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Add Work Shifts identifiers
        self.admin_job_work_shifts_header = page.locator("xpath=//h6[contains(.,'Work Shifts')]")
        self.admin_job_work_shifts_hours_per_day_column_header = page.locator("xpath=//div[@class='oxd-table-header-cell oxd-padding-cell oxd-table-th'][contains(.,'Hours Per Day')]")
        self.admin_job_work_shifts_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.admin_job_work_shifts_add_work_shift_header = page.locator("xpath=//h6[contains(.,'Add Work Shift')]")
        self.admin_job_work_shifts_add_work_shift_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/input")
        self.admin_job_work_shifts_add_work_shift_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_job_work_shifts_add_work_shift_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Delete Work Shifts identifiers
        self.admin_job_work_shifts_delete_work_shift_delete_selected_button = page.locator("xpath=//button[contains(.,'Delete Selected')]")
        self.admin_job_work_shifts_delete_work_shift_delete_confirmation_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_job_work_shifts_delete_work_shift_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

    #####################################################################################################################
    # Admin page/section methods
    #####################################################################################################################
    def click_admin_menu(self):
        self.admin_menu.click()
        self.page.wait_for_load_state("networkidle")
    ################################################

   

    #####################################################################################################################
    # Job section methods
    #####################################################################################################################
    #def go_to_admin_job_categories_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/jobCategory", timeout=35000)

    #def go_to_admin_add_job_title_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveJobTitle", timeout=35000)

    #def go_to_admin_work_shifts_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/workShift", timeout=35000)

    #def go_to_admin_job_titles_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewJobTitleList", timeout=35000)

    #def go_to_admin_organization_locations_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewLocations", timeout=35000)

    #def go_to_admin_qualifications_education_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewEducation", timeout=35000)

    def click_job_submenu(self):
        self.job_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_job_titles_submenu(self):
        self.job_titles_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_pay_grades_submenu(self):
        self.pay_grades_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_employment_status_submenu(self):
        self.employment_status_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_job_categories_submenu(self):
        self.job_categories_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_work_shifts_submenu(self):
        self.work_shifts_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_admin_job_titles_add_button(self):
        self.admin_job_titles_add_button.click()

    def click_admin_job_titles_add_job_title_field(self):
        self.admin_job_titles_add_job_title_field.click()

    def enter_admin_job_titles_add_job_title_field_value(self,job_title):
        self.admin_job_titles_add_job_title_field.fill(job_title)

    def click_admin_job_titles_add_job_title_save_button(self):
        self.admin_job_titles_add_job_title_save_button.click()
    
    # Delete Job methods
    def click_admin_job_titles_click_checkbox_by_jobtitle(self, job_title):
        checkbox_locator = self.page.locator(f"//div[@class='oxd-table-card']//div[normalize-space()='{job_title}']/ancestor::div[@class='oxd-table-card']//span[contains(@class, 'oxd-checkbox-input')]")
        checkbox_locator.click()

    def click_admin_job_titles_delete_job_title_delete_selected_button(self):
        self.admin_job_titles_delete_job_title_delete_selected_button.click()

    def click_admin_job_titles_delete_job_title_delete_confirmation_button(self):
        self.admin_job_titles_delete_job_title_delete_confirmation_button.click()

    # Add Pay Grade methods

    #def go_to_admin_configuration_pay_grades_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewPayGrades", timeout=35000)

    def click_admin_job_pay_grades_add_button(self):
        self.admin_job_pay_grades_add_button.click()

    def click_admin_job_pay_grades_add_pay_grade_field(self):
        self.admin_job_pay_grades_add_pay_grade_field.click()

    def enter_admin_job_pay_grades_add_pay_grade_field_value(self, pay_grade):
        self.admin_job_pay_grades_add_pay_grade_field.fill(pay_grade)

    def click_admin_job_pay_grades_add_pay_grade_save_button(self):
        self.admin_job_pay_grades_add_pay_grade_save_button.click()
    
    # Delete Pay Grade methods
    def click_admin_job_pay_grades_click_checkbox_by_paygrade(self, pay_grade):
        checkbox_locator = self.page.locator(f"//div[@class='oxd-table-card']//div[normalize-space()='{pay_grade}']/ancestor::div[@class='oxd-table-card']//span[contains(@class, 'oxd-checkbox-input')]")
        checkbox_locator.click()

    def click_admin_job_pay_grades_delete_pay_grade_delete_selected_button(self):
        self.admin_job_pay_grades_delete_pay_grade_delete_selected_button.click()

    def click_admin_job_pay_grades_delete_pay_grade_delete_confirmation_button(self):
        self.admin_job_pay_grades_delete_pay_grade_delete_confirmation_button.click()

    # Add Employment Status methods
    #def go_to_admin_employment_status_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/employmentStatus", timeout=35000)

    #def go_to_admin_add_employment_status_page(self):
    #    self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveEmploymentStatus", timeout=35000)

    def click_admin_job_employment_status_add_button(self):
        self.admin_job_employment_status_add_button.click()

    def click_admin_job_employment_status_add_employment_status_name_field(self):
        self.admin_job_employment_status_add_employment_status_name_field.click()

    def enter_admin_job_employment_status_add_employment_status_name_field_value(self,employment_status):
        self.admin_job_employment_status_add_employment_status_name_field.fill(employment_status)

    def click_admin_job_employment_status_add_employment_save_button(self):
        self.admin_job_employment_status_add_employment_save_button.click()

    # Delete Employment Status methods
    def click_admin_job_employment_status_click_checkbox_by_status(self, status):
        checkbox_locator = self.page.locator(f"//div[@class='oxd-table-card']//div[normalize-space()='{status}']/ancestor::div[@class='oxd-table-card']//span[contains(@class, 'oxd-checkbox-input')]")
        checkbox_locator.click()

    def click_admin_job_employment_status_delete_status_delete_selected_button(self):
        self.admin_job_employment_status_delete_status_delete_selected_button.click()

    def click_admin_job_employment_status_delete_status_delete_confirmation_button(self):
        self.admin_job_employment_status_delete_status_delete_confirmation_button.click()

    # Add Job Categories methods
    def click_admin_job_categories_add_button(self):
        self.admin_job_categories_add_button.click()

    def click_admin_job_categories_add_job_category_field(self):
        self.admin_job_categories_add_job_category_field.click()

    def enter_admin_job_categories_add_job_category_field_value(self, job_category):
        self.admin_job_categories_add_job_category_field.fill(job_category)

    def click_admin_job_categories_add_job_category_save_button(self):
        self.admin_job_categories_add_job_category_save_button.click()

    # Delete Job Categories
    def click_admin_job_categories_click_checkbox_by_category(self, job_category):
        checkbox_locator = self.page.locator(f"//div[@class='oxd-table-card']//div[normalize-space()='{job_category}']/ancestor::div[@class='oxd-table-card']//span[contains(@class, 'oxd-checkbox-input')]")
        checkbox_locator.click()

    def click_admin_job_categories_delete_category_delete_selected_button(self):
        self.admin_job_categories_delete_category_delete_selected_button.click()

    def click_admin_job_categories_delete_category_delete_confirmation_button(self):
        self.admin_job_categories_delete_category_delete_confirmation_button.click()

    # Add Work Shift
    def click_admin_job_work_shifts_add_button(self):
        self.admin_job_work_shifts_add_button.click()

    def click_admin_job_work_shifts_add_work_shift_name_field(self):
        self.admin_job_work_shifts_add_work_shift_name_field.click()

    def enter_admin_job_work_shifts_add_work_shift_name_field_value(self, shift_name):
        self.admin_job_work_shifts_add_work_shift_name_field.fill(shift_name)

    def click_admin_job_work_shifts_add_work_shift_save_button(self):
        self.admin_job_work_shifts_add_work_shift_save_button.click()

    # Delete Work Shift
    def click_admin_job_work_shifts_click_checkbox_by_shift(self, work_shift):
        checkbox_locator = self.page.locator(f"//div[@class='oxd-table-card']//div[normalize-space()='{work_shift}']/ancestor::div[@class='oxd-table-card']//span[contains(@class, 'oxd-checkbox-input')]")
        checkbox_locator.click()

    def click_admin_job_work_shifts_delete_work_shift_delete_selected_button(self):
        self.admin_job_work_shifts_delete_work_shift_delete_selected_button.click()

    def click_admin_job_work_shifts_delete_work_shift_delete_confirmation_button(self):
        self.admin_job_work_shifts_delete_work_shift_delete_confirmation_button.click()

