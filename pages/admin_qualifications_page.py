from playwright.sync_api import Page, expect
import re
class AdminQualificationsPage:

    def __init__(self, page):
        self.page = page

        #####################################################################################################################
        # Admin section identifiers
        #####################################################################################################################
        self.admin_menu = page.get_by_role("link", name="Admin")
        self.admin_default_user_management_system_users_label = page.locator("//h5[contains(.,'System Users')]")
        #####################################################################################################################
        # Qualifications section identifiers
        #####################################################################################################################
        self.qualifications_submenu = page.locator("xpath=//span[@class='oxd-topbar-body-nav-tab-item'][contains(.,'Qualifications')]")
        self.skills_submenu = page.get_by_role("menuitem", name="Skills")
        self.education_submenu = page.get_by_role("menuitem", name="Education")
        self.licenses_submenu = page.get_by_role("menuitem", name="Licenses")
        self.languages_submenu = page.get_by_role("menuitem", name="Languages")
        self.memberships_submenu = page.get_by_role("menuitem", name="Memberships")

        # Skills
        self.qualifications_skills_header = page.locator("xpath=//h6[contains(.,'Skills')]")
        self.qualifications_skills_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.qualifications_add_skill_header = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Add Skill')]")
        self.qualifications_add_skill_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.qualifications_add_skill_description_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[2]/textarea")
        self.qualifications_add_skill_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.qualifications_successfully_added_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.qualifications_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Education
        self.qualifications_education_header = page.locator("xpath=//h6[contains(.,'Education')]")
        self.qualifications_education_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.qualifications_add_education_header = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Add Education')]")
        self.qualifications_add_education_level_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.qualifications_add_education_save_button = page.locator("xpath=//button[@type='submit'][contains(.,'Save')]")
        self.qualifications_education_successfully_added_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.qualifications_education_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Licenses
        self.qualifications_licenses_header = page.locator("xpath=//h6[contains(.,'Licenses')]")
        self.qualifications_licenses_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.qualifications_add_license_header = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Add License')]")
        self.qualifications_add_license_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.qualifications_add_license_save_button = page.locator("xpath=//button[@type='submit'][contains(.,'Save')]")
        self.qualifications_license_successfully_added_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.qualifications_license_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Languages
        self.qualifications_languages_header = page.locator("xpath=//h6[contains(.,'Languages')]")

        # Memberships
        self.qualifications_memberships_header = page.locator("xpath=//h6[contains(.,'Memberships')]")

    #####################################################################################################################
    # Admin page/section methods
    #####################################################################################################################
    def click_admin_menu(self):
        self.admin_menu.click()
        self.page.wait_for_load_state("networkidle")
    ################################################

    #####################################################################################################################
    # Qualifications section methods
    #####################################################################################################################
    
    def go_to_admin_qualifications_education_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewEducation", timeout=35000)

    def go_to_admin_qualifications_add_skill_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveSkills", timeout=35000)

    def go_to_admin_qualifications_memberships_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/membership", timeout=35000)

    def click_qualifications_submenu(self):
        self.qualifications_submenu.click()
        self.page.wait_for_load_state("networkidle")

    # Skills
    def click_qualifications_skills_add_button(self):
        self.qualifications_skills_add_button.click()

    def click_qualifications_add_skill_name_field(self):
        self.qualifications_add_skill_name_field.click()

    def enter_qualifications_add_skill_name_value(self, skill_name):
        self.qualifications_add_skill_name_field.fill(skill_name)

    def click_qualifications_add_skill_description_field(self):
        self.qualifications_add_skill_description_field.click()

    def enter_qualifications_add_skill_description_value(self, skill_description):
        self.qualifications_add_skill_description_field.fill(skill_description)

    def click_qualifications_add_skill_save_button(self):
        self.qualifications_add_skill_save_button.click()

    def delete_qualifications_by_skill_name(self, skill_name):
        row = self.page.locator(f"xpath=//h6[text()='Skills']/following::div[@class='orangehrm-container'][1]//div[@role='row'][.//*[text()='{skill_name}']]")
        row.locator("button i.bi-trash").click()
        self.page.get_by_role("button", name="Yes, Delete").click()

    # Education
    def click_qualifications_education_add_button(self):
        self.qualifications_education_add_button.click()

    def click_qualifications_add_education_level_field(self):
        self.qualifications_add_education_level_field.click()

    def enter_qualifications_add_education_level_value(self, education_level):
        self.qualifications_add_education_level_field.fill(education_level)

    def click_qualifications_add_education_save_button(self):
        self.qualifications_add_education_save_button.click()

    def delete_qualifications_by_education_level(self, education_level):
        row = self.page.locator(f"xpath=//h6[text()='Education']/following::div[@class='orangehrm-container'][1]//div[@role='row'][.//*[text()='{education_level}']]")
        row.locator("button i.bi-trash").click()
        self.page.get_by_role("button", name="Yes, Delete").click()

    # Licenses
    def click_qualifications_licenses_add_button(self):
        self.qualifications_licenses_add_button.click()

    def click_qualifications_add_license_name_field(self):
        self.qualifications_add_license_name_field.click()

    def enter_qualifications_add_license_name_value(self, license_name):
        self.qualifications_add_license_name_field.fill(license_name)

    def click_qualifications_add_license_save_button(self):
        self.qualifications_add_license_save_button.click()

    def delete_qualifications_by_license_name(self, license_name):
        row = self.page.locator(f"xpath=//h6[text()='Licenses']/following::div[@class='orangehrm-container'][1]//div[@role='row'][.//*[text()='{license_name}']]")
        row.locator("button i.bi-trash").click()
        self.page.get_by_role("button", name="Yes, Delete").click()

    def click_skills_submenu(self):
        self.skills_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_education_submenu(self):
        self.education_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_licenses_submenu(self):
        self.licenses_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_languages_submenu(self):
        self.languages_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_memberships_submenu(self):
        self.memberships_submenu.click()
        self.page.wait_for_load_state("networkidle")
