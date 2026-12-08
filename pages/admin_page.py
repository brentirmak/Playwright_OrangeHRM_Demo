from playwright.sync_api import Page, expect
import re
class AdminPage:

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
        self.admin_job_categories_add_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.admin_job_categories_add_job_category_header = page.locator("xpath=//h6[contains(.,'Add Job Category')]")
        self.admin_job_categories_add_job_category_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.admin_job_categories_add_job_category_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_job_categories_add_job_category_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Delete Job Categories identifiers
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
        self.admin_organization_geenral_information_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_organization_general_information_successfully_updated_message = page.locator("xpath=//p[contains(.,'Successfully Updated')]")

        # Location identifiers
        self.admin_organizations_locations_header = page.locator("xpath=//h5[contains(.,'Locations')]")

        # Search Location identifiers
        self.admin_organization_locations_country_dropdown = page.locator("xpath=//i[@class='oxd-icon bi-caret-down-fill oxd-select-text--arrow']")
        self.admin_organization_locations_united_states_option = page.get_by_role("listbox").get_by_text("United States", exact=True)
        self.admin_organization_locations_search_button = page.locator("xpath=//button[contains(.,'Search')]")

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
        # Nationalities/Corporate Branding section
        #####################################################################################################################
        self.nationalities_submenu = page.get_by_role("link", name="Nationalities")
        self.nationalities_header = page.locator("xpath=//h6[contains(.,'Nationalities')]")
        self.nationalities_add_button = page.locator("xpath=//button[@type='button'][contains(.,'Add')]")
        self.nationalities_add_nationality_header = page.locator("xpath=//h6[@class='oxd-text oxd-text--h6 orangehrm-main-title'][contains(.,'Add Nationality')]")
        self.nationalities_add_nationality_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/input")
        self.nationalities_save_button = page.locator("xpath=//button[@type='submit'][contains(.,'Save')]")
        self.nationalities_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.nationalities_pagination_link = page.locator("xpath=//button[@type='button'][contains(.,'4')]")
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
        # Configuration section
        #####################################################################################################################
        self.configuration_submenu = page.get_by_role("listitem").filter(has_text="Configuration")
        self.email_configuration_submenu = page.get_by_role("menuitem", name="Email Configuration")
        self.email_subscription_submenu = page.get_by_role("menuitem", name="Email Subscriptions")
        self.localization_submenu = page.get_by_role("menuitem", name="Localization")
        self.language_packages_submenu = page.get_by_role("menuitem", name="Language Packages")
        self.modules_submenu = page.get_by_role("menuitem", name="Modules")
        self.social_media_authentication_submenu = page.get_by_role("menuitem", name="Social Media Authentication")
        self.register_oauth_client_submenu = page.get_by_role("menuitem", name="Register OAuth Client")
        self.ldap_configuration_submenu = page.get_by_role("menuitem", name="LDAP Configuration")

        # Configuration - Email Subscriptions
        self.admin_configuration_email_subscriptions_leave_applications_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[1]")
        self.admin_configuration_email_subscriptions_leave_approvals_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[2]")
        self.admin_configuration_email_subscriptions_leave_assignments_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[3]")
        self.admin_configuration_email_subscriptions_leave_cancellations_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[4]")
        self.admin_configuration_email_subscriptions_leave_rejections_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[5]")
        self.admin_configuration_email_subscriptions_leave_applications_header = page.locator("xpath=//h6[contains(.,'Subscribers: Leave Applications')]")
        self.admin_configuration_email_subscriptions_add_subscriber_button = page.locator("xpath=//button[contains(.,'Add')]")
        self.admin_configuration_email_subscriptions_add_subscriber_header = page.locator("xpath=//p[contains(.,'Add Subscriber')]")
        self.admin_configuration_email_subscriptions_add_subscriber_name_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[2]/div/div/div/form/div[1]/div/div[2]/input")
        self.admin_configuration_email_subscriptions_add_subscriber_email_field = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div[2]/div/div/div/form/div[2]/div/div[2]/input")
        self.admin_configuration_email_subscriptions_add_subscriber_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_configuration_email_subscriptions_add_subscriber_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")
        self.admin_configuration_email_subscriptions_record_found_header = page.locator("xpath=//span[contains(.,'(1) Record Found')]")
        self.admin_configuration_email_subscriptions_multiple_records_found_header = page.locator("xpath=//span[contains(.,'Records Found')]")
        self.admin_configuration_email_subscriptions_delete_subscriber_icon = page.locator("xpath=//i[@class='oxd-icon bi-trash']")
        self.admin_configuration_email_subscriptions_delete_subscriber_confirmation_header = page.locator("xpath=//p[contains(.,'Are you Sure?')]")
        self.admin_configuration_email_subscriptions_delete_subscriber_delete_button = page.locator("xpath=//button[contains(.,'Yes, Delete')]")
        self.admin_configuration_email_subscriptions_delete_subscriber_successfully_deleted_message = page.locator("xpath=//p[contains(.,'Successfully Deleted')]")
        self.admin_configuration_email_subscriptions_delete_all_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/div[3]/div/div[1]/div/div[1]/div/label/span/i")
        self.admin_configuration_email_subscriptions_delete_selected_button = page.locator("xpath=//button[contains(.,'Delete Selected')]")
        
        # Configuration - Modules
        self.admin_configuration_module_configuration_header = page.locator("xpath=//h6[contains(.,'Module Configuration')]")
        self.admin_configuration_modules_admin_module_label = page.locator("xpath=//p[contains(.,'Admin Module')]")
        self.admin_configuration_modules_leave_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[3]/div/label/span")
        self.admin_configuration_modules_leave_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[3]/div//input[@type='checkbox']")
        self.admin_configuration_modules_time_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[4]/div/label/span")
        self.admin_configuration_modules_time_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[4]/div//input[@type='checkbox']")
        self.admin_configuration_modules_recruitment_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[5]/div/label/span")
        self.admin_configuration_modules_recruitment_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[5]/div//input[@type='checkbox']")
        self.admin_configuration_modules_performance_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[6]/div/label/span")
        self.admin_configuration_modules_performance_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[6]/div//input[@type='checkbox']")
        self.admin_configuration_modules_directory_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[7]/div/label/span")
        self.admin_configuration_modules_directory_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[7]/div//input[@type='checkbox']")
        self.admin_configuration_modules_maintenance_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[8]/div/label/span")
        self.admin_configuration_modules_maintenance_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[8]/div//input[@type='checkbox']")
        self.admin_configuration_modules_mobile_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[9]/div/label/span")
        self.admin_configuration_modules_mobile_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[9]/div//input[@type='checkbox']")
        self.admin_configuration_modules_claim_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[10]/div/label/span")
        self.admin_configuration_modules_claim_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[10]/div//input[@type='checkbox']")
        self.admin_configuration_modules_buzz_module_slider = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[11]/div/label/span")
        self.admin_configuration_modules_buzz_module_checkbox = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[11]/div//input[@type='checkbox']")
        self.admin_configuration_modules_save_button = page.locator("xpath=//button[contains(.,'Save')]")
        self.admin_configuration_modules_successfully_saved_message = page.locator("xpath=//p[contains(.,'Successfully Saved')]")

        # Configuration - Email Configuration
        self.admin_configuration_email_configuration_header = page.locator("xpath=//p[contains(.,'Email Configuration')]")

        # Configuration - Email Subscriptions
        self.admin_configuration_email_subscriptions_header = page.locator("xpath=//h6[contains(.,'Email Subscriptions')]")

        # Configuration - Localization
        self.admin_configuration_localization_localization_header = page.locator("xpath=//h6[contains(.,'Localization')]")
        self.admin_configuration_localization_language_dropdown = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/div/div[1]/div[2]/i")
        self.admin_configuration_localization_english_option = page.locator("xpath=//div[@role='option'][contains(.,'English (United States)')]")
        self.admin_configuration_localization_date_format_dropdown = page.locator("xpath=/html/body/div[1]/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div/div/div[2]/div/div[1]/div[2]/i")
        self.admin_configuration_localization_date_option = page.locator("xpath=//span[contains(.,'yyyy-mm-dd')]")

        # Configuration - Language Packages
        self.admin_configuration_language_packages_header = page.locator("xpath=//h6[contains(.,'Language Packages')]")

        # Configuration - Module Configuration
        self.admin_configuration_module_configuration_header = page.locator("xpath=//h6[contains(.,'Module Configuration')]")

        # Configuration - Social Media Authentication
        self.admin_configuration_social_media_authentication_header = page.locator("xpath=//h6[contains(.,'Provider List')]")

        # Configuration - Register OAuth Client
        self.admin_configuration_register_oauth_client_header = page.locator("xpath=//h6[contains(.,'OAuth Client List')]")

        # Configuration - LDAP Configuration
        self.admin_configuration_ldap_configuration_header = page.locator("xpath=//h6[contains(.,'LDAP Configuration')]")

        self.admin_configuration_localization_save_button = page.locator("xpath=//button[@type='submit']")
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

    #####################################################################################################################
    # Job section methods
    #####################################################################################################################
    def go_to_admin_job_categories_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/jobCategory", timeout=35000)

    def go_to_admin_add_job_title_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveJobTitle", timeout=35000)

    def go_to_admin_work_shifts_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/workShift", timeout=35000)

    def go_to_admin_job_titles_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewJobTitleList", timeout=35000)

    def go_to_admin_organization_locations_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewLocations", timeout=35000)

    def go_to_admin_qualifications_education_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewEducation", timeout=35000)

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

    def go_to_admin_configuration_pay_grades_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewPayGrades", timeout=35000)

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
    def go_to_admin_employment_status_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/employmentStatus", timeout=35000)

    def go_to_admin_add_employment_status_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveEmploymentStatus", timeout=35000)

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

    def select_admin_organization_locations_united_states_option(self):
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

        trash_button = parent.locator(
            "button:has(i.bi-trash-fill)"
        )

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


    #####################################################################################################################
    # Qualifications section methods
    #####################################################################################################################
    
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

    #####################################################################################################################
    # Nationalities/Corporate Branding section methods
    #####################################################################################################################
    def click_nationalities_submenu(self):
        self.nationalities_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_nationalities_pagination_button(self):
        self.nationalities_pagination_link.click()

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

    def enter_corporate_branding_primary_color_value(self):
        self.corporate_branding_primary_color_field.fill("#15f4e9")

    def click_corporate_branding_primary_font_color(self):
        self.corporate_branding_primary_font_color.click()

    def click_corporate_branding_primary_font_color_field(self):
        self.corporate_branding_primary_font_color_field.click()

    def enter_corporate_branding_primary_font_color_value(self):
        self.corporate_branding_primary_font_color_field.fill("#060000")

    def click_corporate_branding_primary_gradient_color1(self):
        self.corporate_branding_primary_gradient_color1.click()

    def click_corporate_branding_primary_gradient_color1_field(self):
        self.corporate_branding_primary_gradient_color1_field.click()

    def enter_corporate_branding_primary_gradient_color1_value(self):
        self.corporate_branding_primary_gradient_color1_field.fill("#60ff0b")

    def click_corporate_branding_primary_gradient_color2(self):
        self.corporate_branding_primary_gradient_color2.click()

    def click_corporate_branding_primary_gradient_color2_field(self):
        self.corporate_branding_primary_gradient_color2_field.click()

    def enter_corporate_branding_primary_gradient_color2_value(self):
        self.corporate_branding_primary_gradient_color2_field.fill("#2d17f3")

    def click_corporate_branding_secondary_font_color(self):
        self.corporate_branding_secondary_font_color.click()

    def click_corporate_branding_secondary_font_color_field(self):
        self.corporate_branding_secondary_font_color_field.click()

    def enter_corporate_branding_secondary_font_color_value(self):
        self.corporate_branding_secondary_font_color_field.fill("#e2c90e")

    def click_corporate_branding_secondary_color(self):
        self.corporate_branding_secondary_color.click()
    
    def click_corporate_branding_secondary_color_field(self):
        self.corporate_branding_secondary_color_field.click()
    
    def enter_corporate_branding_secondary_color_value(self):
        self.corporate_branding_secondary_color_field.fill("#d91442")

    def click_corporate_branding_publish_button(self):
        self.corporate_branding_publish_button.click()

    #####################################################################################################################
    # Configuration section methods
    #####################################################################################################################

    def go_to_admin_user_management_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers", timeout=35000)

    def go_to_admin_configuration_modules_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewModules", timeout=35000)

    def click_configuration_submenu(self):
        self.configuration_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def go_to_admin_configuration_email_configuration_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/listMailConfiguration", timeout=35000)

    def click_email_configuration_submenu(self):
        self.email_configuration_submenu.click()
        self.page.wait_for_load_state("networkidle")    

    def click_email_subscription_submenu(self):
        self.email_subscription_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_localization_submenu(self):
        self.localization_submenu.click()
        self.page.wait_for_load_state("networkidle")    

    def click_language_packages_submenu(self):
        self.language_packages_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_modules_submenu(self):
        self.modules_submenu.click()
        self.page.wait_for_load_state("networkidle")

    def click_social_media_authentication_submenu(self):
        self.social_media_authentication_submenu.click()
        self.page.wait_for_load_state("networkidle")
        
    def click_register_oauth_client_submenu(self):
        self.register_oauth_client_submenu.click()
        self.page.wait_for_load_state("networkidle")   

    def click_ldap_configuration_submenu(self):
        self.ldap_configuration_submenu.click()
        self.page.wait_for_load_state("networkidle")    


    #
    # Admin/Configuration - Email Subscriptions
    #

    def click_admin_configuration_email_subscriptions_leave_applications_subscriber_icon(self):
        self.admin_configuration_email_subscriptions_leave_applications_subscriber_icon.click()

    def click_admin_configuration_email_subscriptions_leave_approvals_subscriber_icon(self):
        self.admin_configuration_email_subscriptions_leave_approvals_subscriber_icon.click()

    def click_admin_configuration_email_subscriptions_leave_assignments_subscriber_icon(self):
        self.admin_configuration_email_subscriptions_leave_assignments_subscriber_icon.click()

    def click_admin_configuration_email_subscriptions_leave_cancellations_subscriber_icon(self):
        self.admin_configuration_email_subscriptions_leave_cancellations_subscriber_icon.click()

    def click_admin_configuration_email_subscriptions_leave_rejections_subscriber_icon(self):
        self.admin_configuration_email_subscriptions_leave_rejections_subscriber_icon.click()

    def click_admin_configuration_email_subscriptions_add_subscriber_button(self):
        self.admin_configuration_email_subscriptions_add_subscriber_button.click()

    def click_admin_configuration_email_subscriptions_add_subscriber_name_field(self):
        self.admin_configuration_email_subscriptions_add_subscriber_name_field.click()
        
    def enter_admin_configuration_email_subscriptions_add_subscriber_name_field_value(self,subscriber_name):
        self.admin_configuration_email_subscriptions_add_subscriber_name_field.fill(subscriber_name)

    def click_admin_configuration_email_subscriptions_add_subscriber_email_field(self):
        self.admin_configuration_email_subscriptions_add_subscriber_email_field.click()
        
    def enter_admin_configuration_email_subscriptions_add_subscriber_email_field_value(self,subscriber_email):
        self.admin_configuration_email_subscriptions_add_subscriber_email_field.fill(subscriber_email)

    def click_admin_configuration_email_subscriptions_add_subscriber_save_button(self):
        self.admin_configuration_email_subscriptions_add_subscriber_save_button.click()

    def click_admin_configuration_email_subscriptions_delete_subscriber_icon(self):
        self.admin_configuration_email_subscriptions_delete_subscriber_icon.click()

    def click_admin_configuration_email_subscriptions_delete_subscriber_delete_button(self):
        self.admin_configuration_email_subscriptions_delete_subscriber_delete_button.click()

    def click_admin_configuration_email_subscriptions_delete_all_checkbox(self):
        self.admin_configuration_email_subscriptions_delete_all_checkbox.click()

    def click_admin_configuration_email_subscriptions_delete_selected_button(self):
        self.admin_configuration_email_subscriptions_delete_selected_button.click()






    #
    # Admin/Confguration - Localization Methods
    #
    def go_to_admin_configuration_localization_page(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/admin/localization", timeout=35000)

    def click_admin_configuration_localization_language_dropdown(self):
        self.admin_configuration_localization_language_dropdown.click()

    def select_admin_configuration_localization_english_dropdown_option(self):
        self.admin_configuration_localization_english_option.click()

    def click_admin_configuration_localization_date_format_dropdown(self):
        self.admin_configuration_localization_date_format_dropdown.click()

    def select_admin_configuration_localization_date_option(self):
        self.admin_configuration_localization_date_option.click()

    def click_admin_configuration_localization_save_button(self):
        self.admin_configuration_localization_save_button.click()


    






















    #
    # Modules - Methods
    #

    def verify_admin_configuration_modules_leave_module_slider_status(self):
        is_on = self.admin_configuration_modules_leave_module_checkbox.is_checked()
        if is_on == False:
            print("The leave slider is False, need to toggle it")
            self.admin_configuration_modules_leave_module_slider.click()
            print("Clicked on the leave slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_leave_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_time_module_slider_status(self):
        is_on = self.admin_configuration_modules_time_module_checkbox.is_checked()
        if is_on == False:
            print("The time slider is False, need to toggle it")
            self.admin_configuration_modules_time_module_slider.click()
            print("Clicked on the time slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_time_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_recruitment_module_slider_status(self):
        is_on = self.admin_configuration_modules_recruitment_module_checkbox.is_checked()
        if is_on == False:
            print("The recruitment slider is False, need to toggle it")
            self.admin_configuration_modules_recruitment_module_slider.click()
            print("Clicked on the recruitment slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_recruitment_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_performance_module_slider_status(self):
        is_on = self.admin_configuration_modules_performance_module_checkbox.is_checked()
        if is_on == False:
            print("The performance slider is False, need to toggle it")
            self.admin_configuration_modules_performance_module_slider.click()
            print("Clicked on the performance slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_performance_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_directory_module_slider_status(self):
        is_on = self.admin_configuration_modules_directory_module_checkbox.is_checked()
        if is_on == False:
            print("The directory slider is False, need to toggle it")
            self.admin_configuration_modules_directory_module_slider.click()
            print("Clicked on the directory slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_directory_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_maintenance_module_slider_status(self):
        is_on = self.admin_configuration_modules_maintenance_module_checkbox.is_checked()
        if is_on == False:
            print("The maintenance slider is False, need to toggle it")
            self.admin_configuration_modules_maintenance_module_slider.click()
            print("Clicked on the maintenance slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_maintenance_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_mobile_module_slider_status(self):
        is_on = self.admin_configuration_modules_mobile_module_checkbox.is_checked()
        if is_on == False:
            print("The mobile slider is False, need to toggle it")
            self.admin_configuration_modules_mobile_module_slider.click()
            print("Clicked on the mobile slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_mobile_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_claim_module_slider_status(self):
        is_on = self.admin_configuration_modules_claim_module_checkbox.is_checked()
        if is_on == False:
            print("The claim slider is False, need to toggle it")
            self.admin_configuration_modules_claim_module_slider.click()
            print("Clicked on the claim slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_claim_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

    def verify_admin_configuration_modules_buzz_module_slider_status(self):
        is_on = self.admin_configuration_modules_buzz_module_checkbox.is_checked()
        if is_on == False:
            print("The buzz slider is False, need to toggle it")
            self.admin_configuration_modules_buzz_module_slider.click()
            print("Clicked on the buzz slider to toggle it - will click on the Save button")
            self.admin_configuration_modules_save_button.click()
            print("Clicked on the Save button - will confirm that the slider is ON")
            is_on = self.admin_configuration_modules_buzz_module_checkbox.is_checked()
            print("Status: ", is_on)
        else:
            print("Status already set to True: ", is_on)

