from playwright.sync_api import Page, expect
import re
class AdminOrganizationPage:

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
        # Organization section identifiers
        #####################################################################################################################
        self.organization_submenu = page.locator("xpath=//span[@class='oxd-topbar-body-nav-tab-item'][contains(.,'Organization')]")
        self.general_information_submenu = page.get_by_role("menuitem", name="General Information")
        self.locations_submenu = page.get_by_role("menuitem", name="Locations")
        self.structure_submenu = page.get_by_role("menuitem", name="Structure")

        # General Information identifiers
        self.admin_organization_general_information_general_information_header = page.locator("xpath=//h6[contains(.,'General Information')]")
        self.admin_organization_general_information_edit_slider = page.locator("xpath=//span[@class='oxd-switch-input oxd-switch-input--active --label-left']")
        self.admin_organization_general_information_address1_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[4]/div/div[1]/div/div[2]/input")
        self.admin_organization_general_information_address2_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[4]/div/div[2]/div/div[2]/input")
        self.admin_organization_general_information_city_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[4]/div/div[3]/div/div[2]/input")
        self.admin_organization_general_information_state_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[5]/div/div[1]/div/div[2]/input")
        self.admin_organization_general_information_zipcode_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[5]/div/div[2]/div/div[2]/input")
        self.admin_organization_general_information_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_organization_general_information_successfully_updated_message = page.locator("xpath=//p[contains(.,'Successfully Updated')]")

        # Location identifiers
        self.admin_organizations_locations_header = page.locator("xpath=//h5[contains(.,'Locations')]")
        self.admin_organizations_locations_hq_ca_usa_entry = page.locator("xpath=//div[@class='oxd-table-cell oxd-padding-cell'][contains(.,'HQ - CA, USA')]").first

        # Search Location identifiers
        self.admin_organization_locations_country_dropdown = page.locator("xpath=//i[@class='oxd-icon bi-caret-down-fill oxd-select-text--arrow']")
        self.admin_organization_locations_united_states_option = page.get_by_role("listbox").get_by_text("United States", exact=True)
        self.admin_organization_locations_search_button = page.locator("xpath=//button[contains(.,'Search')]")
        self.admin_organization_locations_search_location_result_found = page.locator("xpath=//span[contains(., 'Record Found') or contains(., 'Records Found')]")

        # Add Location identifiers
        self.admin_organizations_locations_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.admin_organizations_locations_add_location_header = page.locator("xpath=//h6[contains(.,'Add Location')]")
        self.admin_organizations_locations_add_location_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/input")
        self.admin_organizations_locations_add_location_city_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[1]/div/div[2]/input")
        self.admin_organizations_locations_add_location_state_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[2]/div/div[2]/input")
        self.admin_organizations_locations_add_location_zip_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[3]/div/div[2]/input")
        self.admin_organizations_locations_add_location_country_dropdown = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[4]/div/div[2]/div/div[1]/div[2]/i")
        self.admin_organizations_locations_add_location_us_option = page.locator("xpath=(//span[contains(.,'United States')])[1]")
        self.admin_organizations_locations_add_location_phone_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[5]/div/div[2]/input")
        self.admin_organizations_locations_add_location_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_organizations_locations_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Edit Location identifiers
        self.admin_organizations_locations_edit_location_header = page.locator("xpath=//h6[contains(.,'Edit Location')]")
        self.admin_organizations_locations_edit_location_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/input")
        self.admin_organizations_locations_edit_location_city_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[1]/div/div[2]/input")
        self.admin_organizations_locations_edit_location_state_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[2]/div/div[2]/input")
        self.admin_organizations_locations_edit_location_zip_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[3]/div/div[2]/input")
        self.admin_organizations_locations_edit_location_country_dropdown = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[4]/div/div[2]/div/div[1]/div[2]/i")
        self.admin_organizations_locations_edit_location_us_option = page.locator("xpath=(//span[contains(.,'United States')])[1]")
        self.admin_organizations_locations_edit_location_phone_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[5]/div/div[2]/input")
        self.admin_organizations_locations_edit_location_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_organizations_locations_successfully_updated_message = page.locator("xpath=//p[contains(.,'Successfully Updated')]")

        # Delete Location identifiers
        self.admin_organizations_locations_delete_location_confirm_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_organizations_locations_delete_location_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

        # Structure identifiers
        # Add Structure
        self.admin_organization_structure_header = page.locator("xpath=//h6[contains(.,'Organization Structure')]")
        self.admin_organization_structure_edit_slider = page.locator("xpath=//span[@class='oxd-switch-input oxd-switch-input--active --label-left']")
        self.admin_organization_structure_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.admin_organization_structure_add_organization_unit_header = page.locator("xpath=//p[contains(.,'Add Organization Unit')]")
        self.admin_organization_structure_add_organization_unit_name = page.locator("xpath=(//input[@class='oxd-input oxd-input--active'])[3]")
        self.admin_organization_structure_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_organization_structure_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Delete Structure identifiers
        self.admin_organization_structure_delete_org_confirm_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_organization_structure_delete_org_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")

    #####################################################################################################################
    # Admin page/section methods
    #####################################################################################################################
    def click_admin_menu(self):
        self.admin_menu.click()
        self.page.wait_for_load_state("networkidle")
    ################################################

    #####################################################################################################################
    # Organization section methods
    #####################################################################################################################
    # Tab methods
    def click_organization_submenu(self):
        self.organization_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_general_information_submenu(self):
        self.general_information_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_locations_submenu(self):
        self.locations_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_structure_submenu(self):
        self.structure_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_admin_organization_locations_country_dropdown(self):
        self.admin_organization_locations_country_dropdown.click()

    def select_admin_organization_locations_country_option(self, country):
        if country == "United States":
            self.admin_organization_locations_united_states_option.click()

    def click_admin_organization_locations_search_button(self):
        self.admin_organization_locations_search_button.click()

    #####################################################################################################################
    # General Information methods
    # Edit
    def click_admin_organization_general_information_edit_slider(self):
        self.admin_organization_general_information_edit_slider.click()

    def click_admin_organization_general_information_address1_field(self):
        self.admin_organization_general_information_address1_field.click()

    def enter_admin_organization_general_information_address1_value(self, address1):
        self.admin_organization_general_information_address1_field.fill(address1)

    def click_admin_organization_general_information_address2_field(self):
        self.admin_organization_general_information_address2_field.click()

    def enter_admin_organization_general_information_address2_value(self, address2):
        self.admin_organization_general_information_address2_field.fill(address2)
    
    def click_admin_organization_general_information_city_field(self):
        self.admin_organization_general_information_city_field.click()

    def enter_admin_organization_general_information_city_value(self, city):
        self.admin_organization_general_information_city_field.fill(city)

    def click_admin_organization_general_information_state_field(self):
        self.admin_organization_general_information_state_field.click()

    def enter_admin_organization_general_information_state_value(self, state):
        self.admin_organization_general_information_state_field.fill(state)

    def click_admin_organization_general_information_zipcode_field(self):
        self.admin_organization_general_information_zipcode_field.click()

    def enter_admin_organization_general_information_zipcode_value(self, state):
        self.admin_organization_general_information_zipcode_field.fill(state)

    def click_admin_organization_general_information_save_button(self):
        self.admin_organization_general_information_save_button.click()

    #####################################################################################################################
    # Locations methods
    # Add
    def click_admin_organizations_locations_add_button(self):
        self.admin_organizations_locations_add_button.click()

    def click_admin_organizations_locations_add_location_name_field(self):
        self.admin_organizations_locations_add_location_name_field.click()

    def enter_admin_organizations_locations_add_location_name_value(self,location_name):
        self.admin_organizations_locations_add_location_name_field.fill(location_name)

    def click_admin_organizations_locations_add_location_city_field(self):
        self.admin_organizations_locations_add_location_city_field.click()

    def enter_admin_organizations_locations_add_location_city_value(self,city):
        self.admin_organizations_locations_add_location_city_field.fill(city)

    def click_admin_organizations_locations_add_location_state_field(self):
        self.admin_organizations_locations_add_location_state_field.click()

    def enter_admin_organizations_locations_add_location_state_value(self, state):
        self.admin_organizations_locations_add_location_state_field.fill(state)

    def click_admin_organizations_locations_add_location_zip_field(self):
        self.admin_organizations_locations_add_location_zip_field.click()

    def enter_admin_organizations_locations_add_location_zip_value(self, zip):
        self.admin_organizations_locations_add_location_zip_field.fill(zip)

    def click_admin_organizations_locations_add_location_country_dropdown(self):
        self.admin_organizations_locations_add_location_country_dropdown.click()

    def select_admin_organizations_locations_add_location_country_value(self):
        self.admin_organizations_locations_add_location_us_option.click()

    def click_admin_organizations_locations_add_location_phone_field(self):
        self.admin_organizations_locations_add_location_phone_field.click()

    def click_admin_organizations_locations_add_location_phone_field(self):
        self.admin_organizations_locations_add_location_phone_field.click()

    def enter_admin_organizations_locations_add_location_phone_field(self, phone_number):
        self.admin_organizations_locations_add_location_phone_field.fill(phone_number)

    def click_admin_organizations_locations_add_location_save_button(self):
        self.admin_organizations_locations_add_location_save_button.click()

    # Edit
    def click_location_pencil_icon_of_tobemodified_item(self, location_name):
        row = self.page.locator("div.oxd-table-card").filter(has_text=location_name)
        row.get_by_role("button").filter(has=self.page.locator("i.bi-pencil-fill")).click()
        self.page.wait_for_load_state("networkidle")

    def click_admin_organizations_locations_edit_location_name_field(self):
        self.admin_organizations_locations_edit_location_name_field.click()

    def enter_admin_organizations_locations_edit_location_name_value(self,location_name):
        self.admin_organizations_locations_edit_location_name_field.fill(location_name)

    def click_admin_organizations_locations_edit_location_city_field(self):
        self.admin_organizations_locations_edit_location_city_field.click()

    def enter_admin_organizations_locations_edit_location_city_value(self,city):
        self.admin_organizations_locations_edit_location_city_field.fill(city)

    def click_admin_organizations_locations_edit_location_state_field(self):
        self.admin_organizations_locations_edit_location_state_field.click()

    def enter_admin_organizations_locations_edit_location_state_value(self, state):
        self.admin_organizations_locations_edit_location_state_field.fill(state)

    def click_admin_organizations_locations_edit_location_zip_field(self):
        self.admin_organizations_locations_edit_location_zip_field.click()

    def enter_admin_organizations_locations_edit_location_zip_value(self, zip):
        self.admin_organizations_locations_edit_location_zip_field.fill(zip)

    def click_admin_organizations_locations_edit_location_country_dropdown(self):
        self.admin_organizations_locations_edit_location_country_dropdown.click()

    def select_admin_organizations_locations_edit_location_country_value(self):
        self.admin_organizations_locations_edit_location_us_option.click()

    def click_admin_organizations_locations_edit_location_phone_field(self):
        self.admin_organizations_locations_edit_location_phone_field.click()

    def click_admin_organizations_locations_edit_location_phone_field(self):
        self.admin_organizations_locations_edit_location_phone_field.click()

    def enter_admin_organizations_locations_edit_location_phone_field(self, phone_number):
        self.admin_organizations_locations_edit_location_phone_field.fill(phone_number)

    def click_admin_organizations_locations_edit_location_save_button(self):
        self.admin_organizations_locations_edit_location_save_button.click()

    #####################################################################################################################
    # Structure methods
    # Modify/Add

    def click_admin_organization_structure_edit_slider(self):
        self.admin_organization_structure_edit_slider.click()

    def click_admin_organization_structure_add_button(self):
        self.admin_organization_structure_add_button.click()

    def click_admin_organization_structure_add_organization_unit_name(self):
        self.admin_organization_structure_add_organization_unit_name.click()

    def enter_admin_organization_structure_add_organization_unit_name(self, org_name):
        self.admin_organization_structure_add_organization_unit_name.fill(org_name)

    def click_admin_organization_structure_save_button(self):
        self.admin_organization_structure_save_button.click()

    # Delete
    def click_org_trashbin_of_tobedeleted_item(self, org_name):
        org = self.page.get_by_text(org_name, exact=True)
        parent = org.locator("xpath=..")
        trash_button = parent.locator("button:has(i.bi-trash-fill)")
        expect(trash_button).to_have_count(1)
        expect(trash_button).to_be_visible()
        trash_button.click()

    def click_org_delete_org_confirm_button(self):
        self.admin_organization_structure_delete_org_confirm_button.click()

    # Delete
    def click_location_trashbin_of_tobedeleted_item(self, location_name):
        row = self.page.locator("div.oxd-table-card").filter(has_text=location_name)
        row.get_by_role("button").filter(has=self.page.locator("i.bi-trash")).click()
        self.page.wait_for_load_state("networkidle")

    def click_location_delete_location_confirm_button(self):
        self.admin_organizations_locations_delete_location_confirm_button.click()

