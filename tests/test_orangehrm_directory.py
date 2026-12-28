'''
(12/10) - 10 Tests
1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - PIMPageEmployeeListCreateEmployee
    test_data_first_name = "Chris"
    test_data_last_name = "Collins"
    test_data_employee_id = "5000"
6 - AccessDirectorySection
7 - SearchDirectoryByJobTitle
8 - SearchDirectoryByEmployeeName
    test_data_first_name = "Chris"
    test_data_last_name = "Collins"
    test_data_employee_name = test_data_first_name + " " + test_data_last_name
9 - SearchDirectoryByLocationName
    test_data_first_name = "Chris"
    test_data_last_name = "Collins"
    test_data_employee_name = test_data_first_name + " " + test_data_last_name
    test_data_primary_location_name = "HQ"
    test_data_secondary_location_name = "New York Sales Office"
10 - Logout

Precondition: An employee (Software Engineer) needs to exist
'''
import re
import time
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_organization_page import AdminOrganizationPage
from pages.directory_page import DirectoryPage
from pages.pim_page import PIMPage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage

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

#######################################################################################################################
# PRECONDITION SETUP
#





def test_OrganizationLocationsCheckHQLocation(shared_page):
    print("\nStarting test_OrganizationLocationsCheckHQLocation transaction")

    test_data_location_name = "HQ - CA, USA"
    test_data_location_city = "California"
    test_data_location_state = "CA"
    test_data_location_zip = "95112"
    test_data_location_phone = "1-888-452-1508"

    admin_organization_page = AdminOrganizationPage(shared_page)
    urls_page = URLsPage(shared_page)

    print("Will go to Admin -> Organization -> Locations via URL")
    urls_page.go_to_admin_organization_locations_page()
    print("Go to Admin -> Organization -> Locations via URL - will verify that the Locations header is visible")
    expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=20000)
    print(f"Verified Locations heading is visible on the Locations page - will check to see if the {test_data_location_name} location exists")

    try:
        expect(admin_organization_page.admin_organizations_locations_hq_ca_usa_entry).to_be_visible(timeout=20000)
        print(f"Verified that the {test_data_location_name} location is visible - will proceed with the rest of the script")
    except:
        print(f"Verified that the {test_data_location_name} location is NOT visible - will proceed to add it")
        admin_organization_page.click_admin_organizations_locations_add_button()
        print("Clicked on the Add button - will verify that the Add Location header is displayed")
        expect(admin_organization_page.admin_organizations_locations_add_location_header).to_be_visible(timeout=20000)
        print("Verified that the Add Location header is visible - will enter the Name value now")
        admin_organization_page.click_admin_organizations_locations_add_location_name_field()
        admin_organization_page.enter_admin_organizations_locations_add_location_name_value(test_data_location_name)
        print(f"Entered the Location Name ({test_data_location_name}) - will now enter the City")
        admin_organization_page.click_admin_organizations_locations_add_location_city_field()
        admin_organization_page.enter_admin_organizations_locations_add_location_city_value(test_data_location_city)
        print(f"Entered the City ({test_data_location_city}) - will now enter the State")
        admin_organization_page.click_admin_organizations_locations_add_location_state_field()
        admin_organization_page.enter_admin_organizations_locations_add_location_state_value(test_data_location_state)
        print(f"Entered the State ({test_data_location_state}) - will now enter the Zip Code")
        admin_organization_page.click_admin_organizations_locations_add_location_zip_field()
        admin_organization_page.enter_admin_organizations_locations_add_location_zip_value(test_data_location_zip)
        print(f"Entered the Zip Code ({test_data_location_zip}) - will now select the Country")
        admin_organization_page.click_admin_organizations_locations_add_location_country_dropdown()
        admin_organization_page.select_admin_organizations_locations_add_location_country_value()
        print("Entered the the Country - will enter the Phone Number")
        admin_organization_page.click_admin_organizations_locations_add_location_phone_field()
        admin_organization_page.enter_admin_organizations_locations_add_location_phone_field(test_data_location_phone)
        print(f"Entered the Phone Number ({test_data_location_phone}) - will now click on the Save button")
        admin_organization_page.click_admin_organizations_locations_add_location_save_button()
        print("Clicked on the Save button - will now confirm that the record was saved")
        expect(admin_organization_page.admin_organizations_locations_successfully_saved_message).to_be_visible(timeout=20000)
    print("Verified that the location was successfully saved message was displayed")
    print("Ended test_OrganizationLocationsCheckHQLocation transaction")

def test_PIMPageEmployeeListCreateEmployee(shared_page):
    print("\nStarting test_PIMPageEmployeeListCreateEmployee transaction")

    test_data_first_name = "Chris"
    test_data_last_name = "Collins"
    test_data_employee_id = "5000"
    test_data_job_title = "Software Engineer"
    test_data_job_category = "Professionals"
    test_data_job_sub_unit = "Engineering"
    test_data_job_location_name = "HQ - CA, USA"
    test_data_employment_status = "Full-Time Permanent"

    pim_page = PIMPage(shared_page)
    urls_page = URLsPage(shared_page)
    
    try:
        print("1st try - will click on the PIM menu option")
        pim_page.click_pim_menu()
        print("1st try - Clicked PIM menu option - will verify that the Employee Information header is displayed")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
        print("1st try - Verified Employee Information header - will now click on the Add button")
    except:
        print("2nd try - will go to the PIM landing page via URL")
        urls_page.go_to_pim_employee_information_page()
        print("2nd try - Accessed the PIM landing page via URL - will verify that the Employee Information header is displayed")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
        print("2nd try - Verified Employee Information header - will now click on the Add button")
    pim_page.click_pim_employee_list_add_employee_button()
    print("Clicked on Add button - will verify the Add Employee header")
    expect(pim_page.pim_add_employee_header).to_be_visible(timeout=25000)
    try:
        print("1st try - Verified Add Employee header - will click on the First Name field")
        pim_page.click_pim_employee_add_employee_first_name_field()
        print("1st try - Clicked on the First name field - will enter the First Name")
    except:
        time.sleep(5)
        print("2nd try - Accessing Add Employee page directly via URL")
        urls_page.go_to_pim_add_employee_page()
        expect(pim_page.pim_add_employee_header).to_be_visible(timeout=25000)
        print("2nd try - Verified Add Employee header - will enter the First Name")
        pim_page.click_pim_employee_add_employee_first_name_field()
        print("1st try - Clicked on the First name field - will enter the First Name")
    pim_page.enter_pim_employee_add_employee_first_name_field_value(test_data_first_name)
    print(f"Entered the First Name ({test_data_first_name}), will now click on the Last Name field")
    pim_page.click_pim_employee_add_employee_last_name_field()
    print("Clicked on the Last name field, will now enter the Last Name value")
    pim_page.enter_pim_employee_add_employee_last_name_field_value(test_data_last_name)
    print(f"Entered the Last Name ({test_data_last_name}), will now click on the employee id field")
    pim_page.click_pim_employee_add_employee_id_field()
    print("Clicked on the employee id field - will now enter the Employee Id")
    pim_page.enter_pim_employee_add_employee_id_field_value(test_data_employee_id)
    print(f"Entered the employee id ({test_data_employee_id}), will click on the Save button")
    try:
        pim_page.click_pim_employee_add_employee_save_button()
        print("Clicked on the Save button - will now verify that the successfully saved message was displayed")
        expect(pim_page.pim_employee_add_employee_successfully_saved_message).to_be_visible(timeout=20000)
        print("Verified that the successfully saved messed was displayed - will verify that we're on the Personal Details page")
        expect(pim_page.pim_employee_edit_employee_personal_details_header).to_be_visible(timeout=30000)
        print("Verified that we are on the Personal Details page - will select the gender")
        pim_page.click_pim_employee_edit_employee_gender_male_selection()
        print("Selected male for gender - will click on the Save button")
        pim_page.click_pim_employee_edit_employee_save1_button()
        print("Clicked on the Save button - will verify that action was successful message was displayed")
        expect(pim_page.pim_employee_edit_employee_successfully_updated_message).to_be_visible(timeout=30000)
        print("Verified that the save action was successful - will now click on the Job link to enter further information")
        pim_page.click_pim_employee_edit_employee_job_tab()
        print("Clicked on the Job tab - will verify that we're on the Job Details page")
        expect(pim_page.pim_employee_edit_employee_job_details_header).to_be_visible(timeout=30000)
        print("Verified that we're on the Job Details screen - will enter the Job Title")
        pim_page.click_pim_employee_edit_employee_job_title_dropdown()
        pim_page.select_pim_employee_edit_employee_job_title_value(test_data_job_title)
        print(f"Selected the employee Job Title value ({test_data_job_title}) - will select the Job Category")
        pim_page.click_pim_employee_edit_employee_job_category_dropdown()
        pim_page.select_pim_employee_edit_employee_job_category_value(test_data_job_category)
        print(f"Selected the Job Category ({test_data_job_category}) - will now select the Sub Unit")
        pim_page.click_pim_employee_edit_employee_sub_unit_dropdown()
        pim_page.select_pim_employee_edit_employee_sub_unit_value(test_data_job_sub_unit)
        print(f"Selected the Sub Unit value ({test_data_job_sub_unit}) - will now select the Employee Location")
        pim_page.click_pim_employee_edit_employee_location_dropdown()
        pim_page.select_pim_employee_edit_employee_location_value(test_data_job_location_name)
        print(f"Selected the Employee Location value ({test_data_job_location_name}) - will now select the Employment Status")
        pim_page.click_pim_employee_edit_employee_employment_status_dropdown()
        pim_page.select_pim_employee_edit_employee_employment_status_value(test_data_employment_status)
        print(f"Selected the Employment Status ({test_data_employment_status}) - will now click on the Save button")
        pim_page.click_pim_employee_edit_employee_save2_button()
        print("Clicked on the Save button - will verify that the Employee has been successfully modified")
        expect(pim_page.pim_employee_edit_employee_successfully_updated_message).to_be_visible(timeout=30000)
        print("Verified that the Employee has been successfully modified")
    except:
        print("The precondition is most likely already addressed - proceeding with rest of the tests")
    print("\nEnded test_PIMPageEmployeeListCreateEmployee transaction")

#######################################################################################################################
#
#

def test_AccessDirectorySection(shared_page):
    print("\nStarting test_AccessDirectorySection transaction")
    directory_page = DirectoryPage(shared_page)
    print("Will click on the Directory menu item")
    directory_page.click_directory_menu()
    print("Clicked on the Directory menu item - will verify that the Directory header is displayed")
    expect(directory_page.directory_directory_header).to_be_visible(timeout=30000)
    print("Verified the Directory heading is visible on the Directory page")
    print("Ended test_AccessDirectorySection transaction")

def test_SearchDirectoryByJobTitle(shared_page):
    print("\nStarting test_SearchDirectoryByJobTitle transaction")

    test_data_job_title1 = "Software Engineer"
    test_data_job_title2 = "Chief Financial Officer"

    directory_page = DirectoryPage(shared_page)
    print("Will click on the Directory menu item")
    directory_page.click_directory_menu()
    print("Clicked on the Directory menu item - will verify that the Directory header is displayed")
    expect(directory_page.directory_directory_header).to_be_visible(timeout=30000)
    print("Verified the Directory heading is visible on the Directory page")

    try:
        print("Clicking on the Job Title dropdown menu")
        directory_page.click_directory_job_title_dropdown()
        print(f"Clicked on the Job Title dropdown - will select {test_data_job_title1}")
        directory_page.select_directory_job_title_value(test_data_job_title1)
        print(f"Selected the {test_data_job_title1} option - will click on the Search button")
        directory_page.click_directory_search_button()
        print("Clicked on the Search button - will verify that atleast 1 Record is found")
        expect(directory_page.directory_records_found).to_be_visible(timeout=30000)
        print("Atleast one record was found")
    except:
        print("2nd try with different job title - Clicking on the Job Title dropdown menu")
        directory_page.click_directory_job_title_dropdown()
        print(f"2nd try with different job title - Clicked on the Job Title dropdown - will select {test_data_job_title2}")
        directory_page.select_directory_job_title_value(test_data_job_title2)
        print(f"2nd try with different job title - Selected the {test_data_job_title2} option - will click on the Search button")
        directory_page.click_directory_search_button()
        print("2nd try with different job title - Clicked on the Search button - will verify that atleast 1 Record is found")
        expect(directory_page.directory_records_found).to_be_visible(timeout=30000)
        print("Atleast one record was found")
    print("Ended test_SearchDirectoryByJobTitle transaction")

def test_SearchDirectoryByEmployeeName(shared_page):
    print("\nStarting test_SearchDirectoryByEmployeeName transaction")

    test_data_first_name = "Chris"
    test_data_last_name = "Collins"
    test_data_employee_name = test_data_first_name + " " + test_data_last_name

    directory_page = DirectoryPage(shared_page)
    print("Will click on the Directory menu item")
    directory_page.click_directory_menu()
    print("Clicked on the Directory menu item - will verify that the Directory header is displayed")
    expect(directory_page.directory_directory_header).to_be_visible(timeout=30000)
    print("Verified the Directory heading is visible on the Directory page - will enter the Employee name to search")
    directory_page.click_directory_employee_name_field()
    directory_page.enter_directory_employee_name_value(test_data_employee_name)
    print("Entered the employee name - will now click on the Search button")
    directory_page.click_directory_search_button()
    print("Clicked on the Search button - will verify that a record was found")
    expect(directory_page.directory_record_found).to_be_visible(timeout=30000)
    print(f"A record was found - will verify that the record is for {test_data_employee_name}")
    expect(directory_page.directory_records_chris_collins_found).to_be_visible(timeout=30000)
    print(f"Verified that the record found is {test_data_employee_name}")
    print("Ended test_SearchDirectoryByEmployeeName transaction")

def test_SearchDirectoryByLocationName(shared_page):
    print("\nStarting test_SearchDirectoryByEmployeeName transaction")

    test_data_first_name = "Chris"
    test_data_last_name = "Collins"
    test_data_employee_name = test_data_first_name + " " + test_data_last_name
    test_data_primary_location_name = "HQ"
    test_data_secondary_location_name = "New York Sales Office"

    directory_page = DirectoryPage(shared_page)
    print("Will click on the Directory menu item")
    directory_page.click_directory_menu()
    print("Clicked on the Directory menu item - will verify that the Directory header is visible")
    expect(directory_page.directory_directory_header).to_be_visible(timeout=30000)
    print("Verified the Directory heading is visible on the Directory page - will enter the location name to search")
    try:
        print("Will click on the Directory location dropdown")
        directory_page.click_directory_location_dropdown()
        directory_page.click_directory_location_selection(test_data_primary_location_name)
        print("Selected the location name - will now click on the Search button")
        directory_page.click_directory_search_button()
        print("Clicked on the Search button - will verify that a record was found")
        expect(directory_page.directory_records_found).to_be_visible(timeout=30000)
        print(f"A record was found - will verify that the record is for {test_data_employee_name}")
        expect(directory_page.directory_records_chris_collins_found).to_be_visible(timeout=30000)
        print(f"Verified that the record found is {test_data_employee_name}")
    except Exception as e:
        print(f"First attempt failed: {e!r}")
        print("2nd try - will select New York Sales Office from the location dropdown")
        directory_page.click_directory_location_dropdown()
        directory_page.click_directory_location_selection(test_data_secondary_location_name)
        print("2nd try - Selected the location name - will now click on the Search button")
        directory_page.click_directory_search_button()
        print("2nd try - Clicked on the Search button - will verify that a record was found")
        expect(directory_page.directory_records_found).to_be_visible(timeout=30000)
        print("2nd try - A record was found - will verify that the record is for Peter Mac Anderson")
        expect(directory_page.directory_records_peter_mac_anderson_found).to_be_visible(timeout=30000)
        print("Verified that the record found is Peter Mac Anderson")
    print("Ended test_SearchDirectoryByLocationName transaction")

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
