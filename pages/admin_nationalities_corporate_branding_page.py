from playwright.sync_api import Page, expect
import re
class AdminNationalitiesCorporateBrandingPage:

    def __init__(self, page):
        self.page = page

        #####################################################################################################################
        # Admin section identifiers
        #####################################################################################################################
        self.admin_menu = page.get_by_role("link", name="Admin")

        # Languages
        self.qualifications_languages_header = page.locator("xpath=//h6[contains(.,'Languages')]")

        # Memberships
        self.qualifications_memberships_header = page.locator("xpath=//h6[contains(.,'Memberships')]")

        #####################################################################################################################
        # Nationalities/Corporate Branding section
        #####################################################################################################################
        self.nationalities_submenu = page.get_by_role("link", name="Nationalities")
        self.nationalities_header = page.locator("xpath=//h6[contains(.,'Nationalities')]")
        self.nationalities_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.nationalities_add_nationality_header = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Add Nationality')]")
        self.nationalities_add_nationality_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.nationalities_save_button = page.locator("xpath=//button[@type='submit'][contains(.,'Save')]")
        self.nationalities_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.nationalities_pagination_3_link = page.locator("xpath=//button[@type='button'][contains(.,'3')]")
        self.nationalities_pagination_4_link = page.locator("xpath=//button[@type='button'][contains(.,'4')]")
        self.nationalities_pagination_5_link = page.locator("xpath=//button[@type='button'][contains(.,'5')]")
        self.nationalities_US_citizen_checkbox = page.locator("xpath=//div[@class='oxd-table-row oxd-table-row--with-border'][contains(.,'US Citizen')]")
        self.nationalities_delete_selected_button = page.locator("xpath=//button[@type='button'][contains(.,'Delete Selected')]")
        self.nationalities_delete_confirmation_button = page.locator("xpath=//button[@type='button'][contains(.,'Yes, Delete')]")
        self.nationalities_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        self.corporate_branding_submenu = page.get_by_role("link", name="Corporate Branding")
        self.corporate_branding_header = page.locator("xpath=//h6[contains(.,'Corporate Branding')]")
        self.corporate_branding_primary_color = page.locator("xpath=(//div[contains(@class,'oxd-color-input-preview')])[1]")
        self.corporate_branding_primary_color_field = page.get_by_role("alert").get_by_role("textbox")
        self.corporate_branding_secondary_color = page.locator("xpath=(//div[contains(@class,'oxd-color-input-preview')])[2]")
        self.corporate_branding_secondary_color_field = page.get_by_role("alert").get_by_role("textbox")
        self.corporate_branding_primary_font_color = page.locator("xpath=(//div[contains(@class,'oxd-color-input-preview')])[3]")
        self.corporate_branding_primary_font_color_field = page.get_by_role("alert").get_by_role("textbox")
        self.corporate_branding_secondary_font_color = page.locator("xpath=(//div[contains(@class,'oxd-color-input-preview')])[4]")
        self.corporate_branding_secondary_font_color_field = page.get_by_role("alert").get_by_role("textbox")
        self.corporate_branding_primary_gradient_color1 = page.locator("xpath=(//div[contains(@class,'oxd-color-input-preview')])[5]")
        self.corporate_branding_primary_gradient_color1_field = page.get_by_role("alert").get_by_role("textbox")
        self.corporate_branding_primary_gradient_color2 = page.locator("xpath=(//div[contains(@class,'oxd-color-input-preview')])[6]")
        self.corporate_branding_primary_gradient_color2_field = page.get_by_role("alert").get_by_role("textbox")
        self.corporate_branding_publish_button = page.locator("xpath=//button[@type='submit'][contains(.,'Publish')]")
        self.corporate_branding_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

    #####################################################################################################################
    # Admin page/section methods
    #####################################################################################################################
    def click_admin_menu(self):
        self.admin_menu.click()
        self.page.wait_for_load_state("networkidle")
    ################################################

    
    #####################################################################################################################
    # Nationalities/Corporate Branding section methods
    #####################################################################################################################
    def click_nationalities_submenu(self):
        self.nationalities_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_nationalities_pagination_button(self, pagination_number):
        if pagination_number == 5:
            self.nationalities_pagination_5_link.click()
        if pagination_number == 4:
            self.nationalities_pagination_4_link.click()
        if pagination_number == 3:
            self.nationalities_pagination_3_link.click()

    def click_nationalities_add_button(self):
        self.nationalities_add_button.click()

    def click_nationalities_add_nationality_field(self):
        self.nationalities_add_nationality_field.click()

    def enter_nationalities_add_nationality_value(self, nationality):
        self.nationalities_add_nationality_field.fill(nationality)

    def click_nationalities_save_button(self):
        self.nationalities_save_button.click()

    def click_nationalities_US_Citizen_checkbox(self):
        self.nationalities_US_citizen_checkbox.click()

    def click_nationalities_delete_selected_button(self):
        self.nationalities_delete_selected_button.click()

    def click_nationalities_delete_confirmation_button(self):
        self.nationalities_delete_confirmation_button.click()

    def delete_nationality_by_name(self, nationality_name: str):
        # 1. Locate the specific table card/row containing the target nationality name
        row_locator = self.page.locator(".oxd-table-card", has_text=nationality_name)
        expect(row_locator).to_be_visible(timeout=5000)
        
        # 2. Click the trash delete icon button within that specific row
        delete_button = row_locator.locator("button.oxd-icon-button i.bi-trash")
        delete_button.click()
        
        # 3. Handle the confirmation popup modal ("Are you sure?")
        self.click_nationalities_delete_confirmation_button()

    def click_corporate_branding_submenu(self):
        self.corporate_branding_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_corporate_branding_primary_color(self):
        self.corporate_branding_primary_color.click()

    def click_corporate_branding_primary_color_field(self):
        self.corporate_branding_primary_color_field.click()

    def enter_corporate_branding_primary_color_value(self, primary_color):
        self.corporate_branding_primary_color_field.fill(primary_color)

    def click_corporate_branding_primary_font_color(self):
        self.corporate_branding_primary_font_color.click()

    def click_corporate_branding_primary_font_color_field(self):
        self.corporate_branding_primary_font_color_field.click()

    def enter_corporate_branding_primary_font_color_value(self, primary_font_color):
        self.corporate_branding_primary_font_color_field.fill(primary_font_color)

    def click_corporate_branding_primary_gradient_color1(self):
        self.corporate_branding_primary_gradient_color1.click()

    def click_corporate_branding_primary_gradient_color1_field(self):
        self.corporate_branding_primary_gradient_color1_field.click()

    def enter_corporate_branding_primary_gradient_color1_value(self, primary_gradient_color1):
        self.corporate_branding_primary_gradient_color1_field.fill(primary_gradient_color1)

    def click_corporate_branding_primary_gradient_color2(self):
        self.corporate_branding_primary_gradient_color2.click()

    def click_corporate_branding_primary_gradient_color2_field(self):
        self.corporate_branding_primary_gradient_color2_field.click()

    def enter_corporate_branding_primary_gradient_color2_value(self, primary_gradient_color2):
        self.corporate_branding_primary_gradient_color2_field.fill(primary_gradient_color2)

    def click_corporate_branding_secondary_font_color(self):
        self.corporate_branding_secondary_font_color.click()

    def click_corporate_branding_secondary_font_color_field(self):
        self.corporate_branding_secondary_font_color_field.click()

    def enter_corporate_branding_secondary_font_color_value(self, secondary_font_color):
        self.corporate_branding_secondary_font_color_field.fill(secondary_font_color)

    def click_corporate_branding_secondary_color(self):
        self.corporate_branding_secondary_color.click()
    
    def click_corporate_branding_secondary_color_field(self):
        self.corporate_branding_secondary_color_field.click()
    
    def enter_corporate_branding_secondary_color_value(self, secondary_color):
        self.corporate_branding_secondary_color_field.fill(secondary_color)

    def click_corporate_branding_publish_button(self):
        self.corporate_branding_publish_button.click()
