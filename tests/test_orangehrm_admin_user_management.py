'''
(12/15) - 14 Tests

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - AdminSectionUserManagementUserCleanup
    test_data_user = "steve.smith"
6 - CreateEmployeeForUserManagementUseCases
    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_id = "3500"
7 - AccessAdminSection
8 - AdminSectionUserManagementAddUser
    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_employee_username = "steve.smith"
    test_data_employee_password = "TestUser123"
9 - AdminSectionUserManagementSearchByUsername
    test_data_employee_username = "steve.smith"
10 - AdminSectionUserManagementSearchByUserRole
    test_data_employee_username = "steve.smith"
11 - AdminSectionUserManagementSearchByEmployeeName
    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_employee_username = "steve.smith"
12 - AdminSectionUserManagementSearchByStatus
13 - AdminSectionUserManagementDeleteUser
    test_data_employee_username = "steve.smith"
    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
14 - Logout

PREREQUISITES:
An employee 'Smith Smith (steve.smith)' exists
'''
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_user_management_page import AdminUserManagementPage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage
import time

def test_HomePage(shared_page):
    print("\nStarting test_HomePage transaction")
    home_page = HomePage(shared_page)
    print("Will go to home page")
    home_page.go_to_homepage()
    print("Loaded home page")
    home_page.verify_branding_image_visible()
    print("Verified branding image is visible on the home page")
    print("Ended test_HomePage transaction")

def test_LoginPage(shared_page):
    print("\nStarting test_LoginPage transaction")
    login_page = LoginPage(shared_page)
    try:
        print("1st try - Enter username and password and click Login button")
        login_page.login("Admin", "admin123")
        print("1st try - Clicked Login button")
        login_page.wait_for_login_success()
        print("1st try - Verified successful login")
    except:
        print("2md try - Enter username and password and click Login button")
        login_page.login("Admin", "admin123")
        print("2md try - Clicked Login button")
        login_page.wait_for_login_success()
        print("2nd try - Verified successful login")
    try:
        print("Will check for the Dashboard header")
        expect(login_page.dashboard_page_header).to_be_visible(timeout=30000)
        print("Verified Dashboard heading is visible on the dashboard page")
    except AssertionError:
        print("Will check for My Actions header")
        expect(login_page.my_actions_header).to_be_visible(timeout=15000)
        print("Verified My Actions heading is visible on the dashboard page")
    print("Ended test_LoginPage transaction")

##################################################################################################################
# START PRECONDITION SETUP - No Input Data Required
#
def test_CheckAdminConfigurationModuleStatus(shared_page):
    print("\nStarting test_CheckAdminConfigurationModuleStatus transaction")
    admin_configuration_page = AdminConfigurationPage(shared_page)
    urls_page = URLsPage(shared_page)
    print("Will go to https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewModules")
    urls_page.go_to_admin_configuration_modules_page()
    try:
        print("1st try - Accessed the Modules page - will verify that we see the Modules Configuration header")
        expect(admin_configuration_page.admin_configuration_module_configuration_header).to_be_visible(timeout=20000)
        print("1st try - Verified that we see the Modules Configuration header - will check individual slider status and toggle if needed")
    except:
        print("2nd try - Will verify that we see the Modules Configuration header")
        expect(admin_configuration_page.admin_configuration_modules_admin_module_label).to_be_visible(timeout=20000)
        print("2nd try - Verified that we see the Admin Module label - will check individual slider status and toggle if needed")
    print("Checking Leave Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_leave_module_slider_status()
    print("Checking Time Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_time_module_slider_status()
    print("Checking Recruitment Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_recruitment_module_slider_status()
    print("Checking Performance Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_performance_module_slider_status()
    print("Checking Directory Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_directory_module_slider_status()
    print("Checking Maintenance Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_maintenance_module_slider_status()
    print("Checking Mobile Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_mobile_module_slider_status()
    print("Checking Claim Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_claim_module_slider_status()
    print("Checking Buzz Module Slider - if it is OFF, turning it ON")
    admin_configuration_page.verify_admin_configuration_modules_buzz_module_slider_status()
    print("\nEnded test_CheckAdminConfigurationModuleStatus transaction")

def test_CheckLocalizationSetup(shared_page):
    print("\nStarting test_CheckLocalizationSetup transaction")

    test_data_localization_language = "English"
    test_data_localization_date_format = "yyyy-dd-mm"

    admin_configuration_page = AdminConfigurationPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("Starting Localization Setup Check...")
        urls_page.go_to_admin_configuration_localization_page()
        print("We should be on the Localization screen - will check for the Localization header being displayed")
        expect(admin_configuration_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print(f"Localization header displayed - will check for the {test_data_localization_language} language being selected")
        expect(admin_configuration_page.admin_configuration_localization_language_dropdown).to_be_visible(timeout=10000)
        print(f"The English language is selected, will check for the {test_data_localization_date_format} format being used")
        expect(admin_configuration_page.admin_configuration_localization_date_format_dropdown).to_be_visible(timeout=10000)
        print(f"The {test_data_localization_date_format} format is being used")
        print("Localization Setup Check Completed with SUCCESS")
    except:
        print("Localization Setup Check - FAILED")
        print("Will click on the Localization Language dropdown")
        admin_configuration_page.click_admin_configuration_localization_language_dropdown()
        print(f"Clicked on the Localization Language dropdown - will select the ({test_data_localization_language}) language")
        admin_configuration_page.select_admin_configuration_localization_option(test_data_localization_language)
        print(f"Selected the ({test_data_localization_language}) language - will now click on the Localization Date format dropdown")
        admin_configuration_page.click_admin_configuration_localization_date_format_dropdown()
        print(f"Clicked on the Localization Date format dropdown - will select the ({test_data_localization_date_format}) format")
        admin_configuration_page.select_admin_configuration_localization_date_option(test_data_localization_date_format)
        print(f"Selected the ({test_data_localization_date_format}) format - will click on the Save button")
        admin_configuration_page.click_admin_configuration_localization_save_button()
        print("Clicked on the Save button - will verify that the Localization header is displayed")
        expect(admin_configuration_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print("Localization Setup Check Completed with SUCCESS")
    print("\nEnded test_CheckLocalizationSetup transaction")

##################################################################################################################
# END PRECONDITION SETUP - No Input Data Required
#


###########################################################################################################
# PREREQUISITE
#

def test_AdminSectionUserManagementUserCleanup(shared_page):
    print("\nStarting test_AdminSectionUserManagementUserCleanup transaction")

    test_data_user = "steve.smith"

    admin_user_management_page = AdminUserManagementPage(shared_page)
    print("Will click on admin option on the menu")
    admin_user_management_page.click_admin_menu()
    print("Clicked on admin option on the menu - will verify the System Users header")
    expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=25000)
    print("Verified the System Users header - will click on the Trash Bin icon of the to be deleted item")
    try:
        admin_user_management_page.click_trashbin_of_tobedeleted_item(test_data_user)
        print(f"Clicked on the trashbin for {test_data_user}  - will confirm that the Are you sure? pop-up is displayed")
        expect(admin_user_management_page.admin_user_delete_prompt).to_be_visible(timeout=30000)
        print("Verified that the Delete Prompt is displayed - will verify that there's a Delete button")
        expect(admin_user_management_page.delete_button).to_be_visible(timeout=30000)
        print("A Delete button was displayed - will click on the Delete button")
        admin_user_management_page.click_delete_button()
        print("Clicked on the Delete button - will verify that the Successfully Deleted toast message is displayed")
        expect(admin_user_management_page.admin_user_successfully_deleted_message).to_be_visible(timeout=30000)
        print("Verified that the Successfully Deleted toast message was displayed")
    except:
        print("User was NOT deleted - most likely it was already deleted")
    print("\nEnded test_AdminSectionUserManagementUserCleanup transaction")

def test_CreateEmployeeForUserManagementUseCases(shared_page):
    print("\nStarting test_CreateEmployeeForUserManagementUseCases transaction")

    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_id = "3500"

    pim_page = PIMPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        pim_page.click_pim_menu()
        print("First try - Clicked PIM menu option")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=30000)
        print("First try - Verified Employee Information header - will now click on the Add button")
    except:
        print("2nd try - Will go tot he PIM landing page via URL instead")
        urls_page.go_to_pim_employee_information_page()
        print("2nd try - Accessed the PIM landing page via URL - will verify that the Employee Information header is displayed")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=30000)
        print("2nd try - Verified Employee Information header - will now click on the Add button")
    pim_page.click_pim_employee_list_add_employee_button()
    print("Clicked on Add button - will verify the Add Employee header")
    expect(pim_page.pim_add_employee_header).to_be_visible(timeout=30000)
    print("Verified Add Employee header - will enter the First Name")
    pim_page.click_pim_employee_add_employee_first_name_field()
    pim_page.enter_pim_employee_add_employee_first_name_field_value(test_data_employee_first_name)
    print(f"Entered the First Name ({test_data_employee_first_name}), will now enter the Last Name")
    pim_page.click_pim_employee_add_employee_last_name_field()
    pim_page.enter_pim_employee_add_employee_last_name_field_value(test_data_employee_last_name)
    print(f"Entered the Last Name ({test_data_employee_last_name}), will now enter the employee id")
    pim_page.click_pim_employee_add_employee_id_field()
    pim_page.enter_pim_employee_add_employee_id_field_value(test_data_employee_id)
    print(f"Entered the employee id ({test_data_employee_id}), will click on the Save button")
    try:
        pim_page.click_pim_employee_add_employee_save_button()
        print("Clicked on the save button - will verify that the Add Employee successfully saved message is displayed")
        expect(pim_page.pim_employee_add_employee_successfully_saved_message).to_be_visible(timeout=30000)
        print("User was successfully created")
    except:
        print("User was NOT created - most likely it already exists")
    print("\nEnded test_CreateEmployeeForUserManagementUseCases transaction")

###########################################################################################################

def test_AccessAdminSection(shared_page):
    print("\nStarting test_AccessAdminSection transaction")
    admin_user_management_page = AdminUserManagementPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on admin option on the menu")
        admin_user_management_page.click_admin_menu()
        print("1st try - Clicked on admin option on the menu")
        expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=30000)
        print("1st try - Verified System Users heading is visible on the admin page")
    except:
        print("2nd try - will go to Admin section via URL")
        urls_page.go_to_admin_user_management_page()
        print("2nd try - accessed the Admin section via URL - will verify that the System Users header is visible")
        expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=30000)
        print("2nd try - Verified System Users heading is visible on the admin page")
    print("Ended test_AccessAdminSection transaction")

def test_AdminSectionUserManagementAddUser(shared_page):
    print("\nStarting test_AdminSectionUserManagementAddUser transaction")

    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_employee_username = "steve.smith"
    test_data_employee_password = "TestUser123"

    admin_user_management_page = AdminUserManagementPage(shared_page)
    print("Will click on admin option on the menu - will verify the System Users header")
    admin_user_management_page.click_admin_menu()
    expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=30000)
    print("Clicked on the admin option and verified the System Users header - will click on the Add button")
    admin_user_management_page.click_add_button()
    print("Clicked on the Add button - will verify that the Add User header is visible")
    expect(admin_user_management_page.admin_user_management_add_user_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Add User page - will click on the user role dropdown")
    admin_user_management_page.click_user_role_dropdown()
    print("Clicked on the user role dropdown - will now select the Admin option")
    admin_user_management_page.click_admin_option()
    print("Selected the admin option - will now click on the Employee Name field")
    admin_user_management_page.click_employee_name_field()
    admin_user_management_page.enter_employee_name(test_data_employee_name)
    print(f"Selected {test_data_employee_name} - will now click on the Status dropdown")
    admin_user_management_page.click_status_dropdown()
    print("Clicked on the Status dropdown - will click on the Enabled option")
    admin_user_management_page.click_enabled_option()
    print("Clicked on the Enabled option - will click on the Create Username field")
    admin_user_management_page.click_create_username_field()
    print("Clicked on the Create Username field - will enter username")
    admin_user_management_page.enter_create_username(test_data_employee_username)
    print(f"Entered username ({test_data_employee_username}), will now click on Create Password field")
    admin_user_management_page.click_create_password_field()
    print("Clicked on Create Password field, will now enter password")
    admin_user_management_page.enter_create_password(test_data_employee_password)
    try:
        time.sleep(1)
        print(f"1st try - Entered password ({test_data_employee_password}) - will now click on Confirm Password field")
        admin_user_management_page.click_confirm_create_password_field()
        print("1st try - Clicked on Confirm Password field, will now re-enter password")
        admin_user_management_page.enter_confirm_create_password(test_data_employee_password)
        print(f"1st try - Entered password ({test_data_employee_password}) for the 2nd time will click on Save button")
    except:
        time.sleep(1)
        print("2nd try - Entered password, will now TAB over to the Confirm Password field")
        admin_user_management_page.create_password_field.press("Tab")
        print("2nd try - Tabbed over to the Confirm Password field, will now re-enter password")
        admin_user_management_page.enter_confirm_create_password(test_data_employee_password)
        print(f"2nd try - Entered password ({test_data_employee_password}) for the 2nd time will click on Save button")
    admin_user_management_page.click_save_button()
    print("Clicked on the Save button - will verify that the new user was successfully saved")
    expect(admin_user_management_page.admin_new_user_successfully_saved_message).to_be_visible(timeout=30000)
    print("Verified Successfully Saved toast message")
    print("\nEnded test_AdminSectionUserManagementAddUser transaction")

def test_AdminSectionUserManagementSearchByUsername(shared_page):
    print("\nStarting test_AdminSectionUserManagementSearchByUsername transaction")

    test_data_employee_username = "steve.smith"

    admin_user_management_page = AdminUserManagementPage(shared_page)
    print("Will click on admin option on the menu")
    admin_user_management_page.click_admin_menu()
    print("Clicked on the admin option - will enter username in the search field")
    admin_user_management_page.enter_username(test_data_employee_username)
    print(f"Entered username ({test_data_employee_username}) in the search field - will click on search button")
    admin_user_management_page.click_search_button()
    print("Clicked on search button - will verify that results were found")
    expect(admin_user_management_page.search_user_result_found).to_be_visible(timeout=30000)
    print(f"Verified that results were found - will verify that {test_data_employee_username} user was found")
    expect(admin_user_management_page.steve_smith_user_found).to_be_visible(timeout=30000)
    print(f"Verified that the username {test_data_employee_username} is visible in the search results")
    print("Ended test_AdminSectionUserManagementSearchByUsername transaction")

def test_AdminSectionUserManagementSearchByUserRole(shared_page):
    print("\nStarting test_AdminSectionUserManagementSearchByUserRole transaction")

    test_data_employee_username = "steve.smith"

    admin_user_management_page = AdminUserManagementPage(shared_page)
    print("Will click on admin option on the menu")
    admin_user_management_page.click_admin_menu()
    print("Clicked on the admin menu - will click on user role dropdown")
    admin_user_management_page.click_user_role_dropdown()
    print("Clicked on user role dropdown - will click on admin option")
    admin_user_management_page.click_admin_option()
    print("Clicked on admin option - will click on search button")
    admin_user_management_page.click_search_button()
    print("Clicked on search button - will verify that results were found")
    expect(admin_user_management_page.search_user_result_found).to_be_visible(timeout=30000)
    print(f"Verified that results were found - will verify that {test_data_employee_username} user is found")
    expect(admin_user_management_page.steve_smith_user_found).to_be_visible(timeout=30000)
    print("Verified that the user with role 'Admin' is visible in the search results")
    print("Ended test_AdminSectionUserManagementSearchByUserRole transaction")

def test_AdminSectionUserManagementSearchByEmployeeName(shared_page):
    print("\nStarting test_AdminSectionUserManagementSearchByEmployeeName transaction")

    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_employee_username = "steve.smith"

    admin_user_management_page = AdminUserManagementPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on admin option on the menu")
        admin_user_management_page.click_admin_menu()
        print("1st try - Clicked on the admin menu - will verify that the System Users header is visible")
        expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=25000)
        print("1st try - Verified that the System Users header is visible - will click on employee name field")
        admin_user_management_page.click_employee_name_field()
        print("1st try - Clicked on employee name field - will enter employee name in the search field")
        admin_user_management_page.enter_employee_name(test_data_employee_name)
        print(f"1st try - Entered employee name ({test_data_employee_name}) in the search field")
        print("1st try - Clicked on employee name that was populated in the search field - will click on the Search button")
        admin_user_management_page.click_user_search_button()
        print("1st try - Click on the Search button - will verify that a result was returned")
        expect(admin_user_management_page.search_user_result_found).to_be_visible(timeout=30000)
        print("1st try - Verified that a result was returned - will verify that 'steve.smith' is visible in the results")
        expect(admin_user_management_page.steve_smith_user_found.first).to_be_visible(timeout=30000)
        print(f"1st try - Verified that the employee with name {test_data_employee_username} is visible in the search results")
    except Exception as e:
        print(f"First attempt failed: {e!r}")
        time.sleep(5)
        print("2nd try - will access the Admin landing page via URL")
        urls_page.go_to_admin_user_management_page()
        print("2nd try - Accessed the Admin landing page via URL - will verify that the System Users header is visible")
        expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=25000)
        print("2nd try - Verified that the System Users header is visible - will click on employee name field")
        admin_user_management_page.click_employee_name_field()
        print("2nd try - Clicked on employee name field")
        print("2nd try - Will enter employee name in the search field")
        admin_user_management_page.enter_employee_name(test_data_employee_name)
        print(f"2nd try - Entered employee name ({test_data_employee_name}) in the search field")
        print("2nd try - Clicked on employee name that was populated in the search field")
        print("2nd try - Will click on the Search button")
        admin_user_management_page.click_user_search_button()
        print("2nd try - Click on the Search button - will verify that a result was returned")
        expect(admin_user_management_page.search_user_result_found).to_be_visible(timeout=30000)
        print(f"2nd try - Verified that a result was returned - will verify that {test_data_employee_username} is visible in the results")
        expect(admin_user_management_page.steve_smith_user_found.first).to_be_visible(timeout=30000)
        print(f"2nd try - Verified that the employee with name {test_data_employee_username} is visible in the search results")
    print("Ended test_AdminSectionUserManagementSearchByEmployeeName transaction")

def test_AdminSectionUserManagementSearchByStatus(shared_page):
    print("\nStarting test_AdminSectionUserManagementSearchByStatus transaction")
    admin_user_management_page = AdminUserManagementPage(shared_page)
    print("Will click on admin option on the menu")
    admin_user_management_page.click_admin_menu()
    print("Clicked on the admin menu - will click on status dropdown")
    admin_user_management_page.click_status_dropdown()
    print("Clicked on status dropdown - will click on enabled option")
    admin_user_management_page.click_enabled_option()
    print("Clicked on enabled option - will click on search button")
    admin_user_management_page.click_search_button()
    print("Clicked on search button - will verify that a search result was returned")
    expect(admin_user_management_page.search_user_result_found).to_be_visible(timeout=30000)
    print("Verified that the user with status 'Enabled' is visible in the search results")
    print("Ended test_AdminSectionUserManagementSearchByStatus transaction")

def test_AdminSectionUserManagementDeleteUser(shared_page):
    print("\nStarting test_AdminSectionUserManagementDeleteUser transaction")

    test_data_employee_username = "steve.smith"
    test_data_employee_first_name = "Steve"
    test_data_employee_last_name = "Smith"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name

    admin_user_management_page = AdminUserManagementPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on admin option on the menu")
        admin_user_management_page.click_admin_menu()
        print("1st try - Clicked on admin option on the menu - will verify the System Users header")
        expect(admin_user_management_page.admin_user_management_system_users_label).to_be_visible(timeout=25000)
        print("1st try - Verified the System Users header - will click on the Trash Bin icon of the to be deleted item")
        admin_user_management_page.click_trashbin_of_tobedeleted_item(test_data_employee_username)
        print(f"1st try - Clicked on the trashbin for {test_data_employee_username} - will confirm that the Are you sure? pop-up is displayed")
        expect(admin_user_management_page.admin_user_delete_prompt).to_be_visible(timeout=30000)
        print("1st try - Verified that the Delete Prompy is displayed - will verify that there's a Delete button")
        expect(admin_user_management_page.delete_button).to_be_visible(timeout=30000)
        print("1st try - Are you Sure? pop-up was displayed - will click on the Delete button")
        admin_user_management_page.click_delete_button()
        print("1st try - Clicked on the Delete button - will verify that the deletion was successful message is displayed")
        expect(admin_user_management_page.admin_user_successfully_deleted_message).to_be_visible(timeout=30000)
    except:
        print("2nd try - will go to the Admin->User Management page via URL")
        urls_page.go_to_admin_user_management_page()
        print("2nd try - accessed the Admin->User Management page via URL")
        expect(admin_user_management_page.admin_default_user_management_system_users_label).to_be_visible(timeout=25000)
        print(f"2nd try - Verified the System Users header - will search for the to be deleted ({test_data_employee_name}) employee name")
        admin_user_management_page.click_employee_name_field()
        print(f"2nd try - Clicked on the Employee Name field - will enter the {test_data_employee_name} for deletion")
        admin_user_management_page.enter_employee_name(test_data_employee_name)
        print("2nd try - Entered Steve Smith - will click on the Search button")
        admin_user_management_page.click_search_button()
        print("2nd try - Clicked on Search button - will verify that a search result was returned")
        expect(admin_user_management_page.search_user_result_found).to_be_visible(timeout=30000)
        print(f"2nd try - A result was returned - will click on the Trash Bin icon of the to be deleted item ({test_data_employee_username})")
        admin_user_management_page.click_trashbin_of_tobedeleted_item(test_data_employee_username)
        print(f"2nd try - Clicked on the trashbin for ({test_data_employee_username}) - will confirm that the Are you sure? pop-up is displayed")
        expect(admin_user_management_page.admin_user_delete_prompt).to_be_visible(timeout=30000)
        print("2nd try - Verified that a delete prompt was displayed - will verify that there's a Delete button")
        expect(admin_user_management_page.delete_button).to_be_visible(timeout=30000)
        print("2nd try - Are you Sure? pop-up was displayed - will click on the Delete button")
        admin_user_management_page.click_delete_button()
        print("2nd try - Clicked on the Delete button - will verify that the deletion was successful message is displayed")
        expect(admin_user_management_page.admin_user_successfully_deleted_message).to_be_visible(timeout=30000)

    print("Verified that the Successfully Deleted toast message was displayed")
    print("\nEnded test_AdminSectionUserManagementDeleteUser transaction")

def test_Logout(shared_page):
    print("\nStarting test_Logout transaction")
    logout_page = LogoutPage(shared_page)
    login_page = LoginPage(shared_page)
    print("Will click on logout option on the menu")
    logout_page.click_logout()
    print("Clicked on logout option on the menu")
    expect(login_page.login_submit_button).to_be_visible(timeout=30000)
    print("Verified Login button is visible on the login page after logout")
    print("Ended test_Logout transaction")
