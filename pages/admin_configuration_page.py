from playwright.sync_api import Page, expect
import re
class AdminConfigurationPage:

    def __init__(self, page):
        self.page = page

        #####################################################################################################################
        # Admin section identifiers
        #####################################################################################################################
        self.admin_menu = page.get_by_role("link", name="Admin")
        self.admin_default_user_management_system_users_label = page.locator("//h5[contains(.,'System Users')]")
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
        self.admin_configuration_workspace_notification_configuration_submenu = page.locator("xpath=//a[contains(.,'Workspace Notification Configuration')]")

        # Configuration - Email Subscriptions
        self.admin_configuration_email_subscriptions_leave_applications_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[1]")
        self.admin_configuration_email_subscriptions_leave_approvals_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[2]")
        self.admin_configuration_email_subscriptions_leave_assignments_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[3]")
        self.admin_configuration_email_subscriptions_leave_cancellations_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[4]")
        self.admin_configuration_email_subscriptions_leave_rejections_subscriber_icon = page.locator("xpath=(//i[@class='oxd-icon bi-person-plus-fill'])[5]")
        self.admin_configuration_email_subscriptions_leave_applications_header = page.locator("xpath=//h6[contains(.,'Subscribers: Leave Applications')]")
        self.admin_configuration_email_subscriptions_leave_approvals_header = page.locator("xpath=//h6[contains(.,'Subscribers: Leave Approvals')]")
        self.admin_configuration_email_subscriptions_leave_assignments_header = page.locator("xpath=//h6[contains(.,'Subscribers: Leave Assignments')]")
        self.admin_configuration_email_subscriptions_leave_cancellations_header = page.locator("xpath=//h6[contains(.,'Subscribers: Leave Cancellations')]")
        self.admin_configuration_email_subscriptions_leave_rejections_header = page.locator("xpath=//h6[contains(.,'Subscribers: Leave Rejections')]")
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
        self.admin_configuration_localization_date_option = page.locator("xpath=//span[contains(.,'yyyy-dd-mm')]")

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

        # Configuration - Workspace Notification Configuration
        self.admin_configuration_workspace_notification_configuration_header = page.locator("xpath=//h6[contains(.,'Workspace Notification Configuration')]")
        
        self.admin_configuration_localization_save_button = page.locator("xpath=//button[@type='submit']")
    #####################################################################################################################
    # Admin page/section methods
    #####################################################################################################################
    def click_admin_menu(self):
        self.admin_menu.click()
        self.page.wait_for_load_state("networkidle")
    ################################################

    #####################################################################################################################
    # Configuration section methods
    #####################################################################################################################

    def click_configuration_submenu(self):
        self.configuration_submenu.click()
        self.page.wait_for_load_state("networkidle")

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

    def click_admin_configuration_workspace_notification_configuration_submenu(self):
        self.admin_configuration_workspace_notification_configuration_submenu.click()
        
    #
    # Admin/Configuration - Email Subscriptions
    #

    def click_admin_configuration_email_subscriptions_notification_type(self, notification_type):
        if notification_type == "Leave Applications":
            self.admin_configuration_email_subscriptions_leave_applications_subscriber_icon.click()
        if notification_type == "Leave Approvals":
            self.admin_configuration_email_subscriptions_leave_approvals_subscriber_icon.click()
        if notification_type == "Leave Assignments":
            self.admin_configuration_email_subscriptions_leave_assignments_subscriber_icon.click()
        if notification_type == "Leave Cancellations":
            self.admin_configuration_email_subscriptions_leave_cancellations_subscriber_icon.click()
        if notification_type == "Leave Rejections":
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
    
    def click_admin_configuration_localization_language_dropdown(self):
        self.admin_configuration_localization_language_dropdown.click()

    def select_admin_configuration_localization_option(self, language):
        if language == "English":
            self.admin_configuration_localization_english_option.click()

    def click_admin_configuration_localization_date_format_dropdown(self):
        self.admin_configuration_localization_date_format_dropdown.click()

    def select_admin_configuration_localization_date_option(self, date_format):
        if date_format == "yyyy-dd-mm":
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

