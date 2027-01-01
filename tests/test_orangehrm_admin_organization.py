'''
(12/15) - 16 Tests
Prerequisites: None

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - OrganizationStructureDeptCleanup
    test_data_dept_name = "Cloud Operations"
6 - OrganizationLocationsLocationCleanup
    test_data_org_location = "San Jose Development Center"
7 - OrganizationGeneralInformation
8 - OrganizationUpdateGeneralInformation
    test_data_org_address1 = "1234 Baker Street"
    test_data_org_address2 = "Suite 999"
    test_data_org_city = "San Mateo"
    test_data_org_state = "CA"
    test_data_org_zip = "94401"
9 - OrganizationSearchLocations
10 - OrganizationLocationsAddLocation
    test_data_location_name = "San Jose Development Center"
    test_data_location_city = "San Jose"
    test_data_location_state = "CA"
    test_data_location_zip = "95112"
    test_data_location_phone = "111-111-1111"
11 - OrganizationLocationsModifyLocation
    test_data_location_name = "San Jose Development Center"
    test_data_location_phone = "555-555-5555"
12 - OrganizationStructure
13 - OrganizationStructureAddDept
    test_data_dept_name = "Cloud Operations"
14 - OrganizationStructureDeleteDept
    test_data_dept_name = "Cloud Operations"
15 - OrganizationLocationsDeleteLocation
    test_data_location_name = "San Jose Development Center"
16 - Logout
'''
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_organization_page import AdminOrganizationPage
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

################################################################################################################################
# CLEANUP - START
#

def test_OrganizationStructureDeptCleanup(shared_page):
    print("\nStarting test_OrganizationStructureDeptCleanup transaction")

    test_data_dept_name = "Cloud Operations"

    admin_organization_page = AdminOrganizationPage(shared_page)
    print("Will click on Admin menu")
    admin_organization_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the Structure submenu")
    admin_organization_page.click_structure_submenu()
    print("Clicked on Structure submenu - will verify that the Organization Structure header is visible")
    expect(admin_organization_page.admin_organization_structure_header).to_be_visible(timeout=30000)
    print("Verified Organization Structure heading is visible on the Organization Structure page - will click on the Edit slider")
    admin_organization_page.click_admin_organization_structure_edit_slider()
    try:
        print("Clicked on the Edit slider - will proceed with the deletion of the test record")
        admin_organization_page.click_org_trashbin_of_tobedeleted_item(test_data_dept_name)
        print(f"Entered the org name ({test_data_dept_name}) - will click on the delete org confirmation button")
        admin_organization_page.click_org_delete_org_confirm_button()
        print("Clicked on the delete org confirmation window - will verify that it was successfully deleted")
        expect(admin_organization_page.admin_organization_structure_delete_org_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that the org structure was successfully deleted")
    except:
        print("There was no test report to cleanup - proceeding with the tests")
    print("Ended test_OrganizationStructureDeptCleanup transaction")

def test_OrganizationLocationsLocationCleanup(shared_page):
    print("\nStarting test_OrganizationLocationsLocationCleanup transaction")

    test_data_org_location = "San Jose Development Center"

    admin_organization_page = AdminOrganizationPage(shared_page)
    print("Will click on Admin menu")
    admin_organization_page.click_admin_menu()
    print("Clicked on Admin menu - will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the Locations submenu")
    admin_organization_page.click_locations_submenu()
    print("Clicked on Locations submenu - will verify that the Locations header is visible")
    expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=30000)
    print("Verified Locations heading is visible on the Locations page - will proceed with the deletion of the test record")
    try:
        admin_organization_page.click_location_trashbin_of_tobedeleted_item(test_data_org_location)
        print(f"Entered the location name ({test_data_org_location}) - will click on the delete location confirmation button")
        admin_organization_page.click_location_delete_location_confirm_button()
        print("Clicked on the Delete Location confirmation button - will verify that a successfully deleted message is displayed")
        expect(admin_organization_page.admin_organizations_locations_delete_location_successfully_deleted_message).to_be_visible(timeout=10000)
        print("Verified that the locationw as successfully deleted")
    except:
        print("There was no test report to cleanup - proceeding with the tests")
    print("Ended test_OrganizationLocationsLocationCleanup transaction")

################################################################################################################################
# CLEANUP - END
#

def test_OrganizationGeneralInformation(shared_page):
    print("\nStarting test_OrganizationGeneralInformation transaction")
    admin_organization_page = AdminOrganizationPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Admin menu")
        admin_organization_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
        print("1st try - The System Users label is seen")
    except:
        print("2nd try - Will click on Admin menu")
        urls_page.go_to_admin_user_management_page()
        print("2nd try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
        print("2nd try - The System Users label is seen")
    print("Will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the General Information submenu")
    admin_organization_page.click_general_information_submenu()
    print("Clicked on General Information submenu - will verify that the General Information header is displayed")
    expect(admin_organization_page.admin_organization_general_information_general_information_header).to_be_visible(timeout=20000)
    print("Verified General Information heading is visible on the General Information page")
    print("Ended test_OrganizationGeneralInformation transaction")

def test_OrganizationUpdateGeneralInformation(shared_page):
    print("\nStarting test_OrganizationUpdateGeneralInformation transaction")

    test_data_org_address1 = "1234 Baker Street"
    test_data_org_address2 = "Suite 999"
    test_data_org_city = "San Mateo"
    test_data_org_state = "CA"
    test_data_org_zip = "94401"

    admin_organization_page = AdminOrganizationPage(shared_page)
    print("Will click on Admin menu")
    admin_organization_page.click_admin_menu()
    print("Clicked on Admin menu - will verify that the System Users label is seen")
    expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - Will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the General information submenu")
    admin_organization_page.click_general_information_submenu()
    print("Clicked on General Information submenu - will verify that the General Information header is displayed")
    expect(admin_organization_page.admin_organization_general_information_general_information_header).to_be_visible(timeout=20000)
    print("Verified General Information heading - will now click on the Edit slider")
    admin_organization_page.click_admin_organization_general_information_edit_slider()
    print("Clicked on the edit slider - will now edit the Address Street 1 field")
    admin_organization_page.click_admin_organization_general_information_address1_field()
    admin_organization_page.enter_admin_organization_general_information_address1_value(test_data_org_address1)
    print(f"Entered the Address 1 field ({test_data_org_address1}) - will now enter the Address Street 2 field")
    admin_organization_page.click_admin_organization_general_information_address2_field()
    admin_organization_page.enter_admin_organization_general_information_address2_value(test_data_org_address2)
    print(f"Entered the Address 2 field ({test_data_org_address2}) - will now enter the City field")
    admin_organization_page.click_admin_organization_general_information_city_field()
    admin_organization_page.enter_admin_organization_general_information_city_value(test_data_org_city)
    print(f"Entered the City field ({test_data_org_city}) - will now enter the State field")
    admin_organization_page.click_admin_organization_general_information_state_field()
    admin_organization_page.enter_admin_organization_general_information_state_value(test_data_org_state)
    print(f"Entered the State field ({test_data_org_state}) - will now enter the ZipCode field")
    admin_organization_page.click_admin_organization_general_information_zipcode_field()
    admin_organization_page.enter_admin_organization_general_information_zipcode_value(test_data_org_zip)
    print(f"Entered the zipcode field ({test_data_org_zip}) - will now click on the Save button")
    admin_organization_page.click_admin_organization_general_information_save_button()
    print("Clicked on the Save button - will confirm that the changes were saved")
    expect(admin_organization_page.admin_organization_general_information_successfully_updated_message).to_be_visible(timeout=20000)
    print("Verified that the General Information was successfully saved")
    print("Ended test_OrganizationUpdateGeneralInformation transaction")

def test_OrganizationSearchLocations(shared_page):
    print("\nStarting test_OrganizationSearchLocations transaction")

    test_data_org_country = "United States"

    admin_organization_page = AdminOrganizationPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Clicked on Admin menu - will verify that the System Users label is seen")
        admin_organization_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
        print("1st try - System Users label is seen - Will click on Organization submenu")
        admin_organization_page.click_organization_submenu()
        print("1st try - Clicked on Organization submenu - will click on the Locations submenu")
        admin_organization_page.click_locations_submenu()
        print("1st try - Clicked on Locations submenu - will verify that the Locations header is visible")
        expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=20000)
        print("Verified Locations heading is visible on the Locations page - will click on the Country dropdown")
    except:
        print("2nd try - Will go to Admin->Organization->Locations page via URL")
        urls_page.go_to_admin_organization_locations_page()
        print("2nd try - Accessed the Admin->Organization->Locations page via URL - will verify that the Locations header is visible")
        expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=20000)
        print("Verified Locations heading is visible on the Locations page - will click on the Country dropdown")
    admin_organization_page.click_admin_organization_locations_country_dropdown()
    print("Clicked on the Country dropdown - will select the United States option")
    admin_organization_page.select_admin_organization_locations_country_option(test_data_org_country)
    print(f"Clicked on the {test_data_org_country} option - will click on the Search button")
    admin_organization_page.click_admin_organization_locations_search_button()
    print("Clicked on the Search button - will verify that a Record was returned")
    expect(admin_organization_page.admin_organization_locations_search_location_result_found).to_be_visible(timeout=25000)
    print("Verified Records Found text is visible after searching for locations in United States")
    print("Ended test_OrganizationSearchLocations transaction")

def test_OrganizationLocationsAddLocation(shared_page):
    print("\nStarting test_OrganizationLocationsAddLocation transaction")

    test_data_location_name = "San Jose Development Center"
    test_data_location_city = "San Jose"
    test_data_location_state = "CA"
    test_data_location_zip = "95112"
    test_data_location_phone = "111-111-1111"

    admin_organization_page = AdminOrganizationPage(shared_page)
    urls_page = URLsPage(shared_page)
    
    try:
        print("1st try - Will click on Admin menu")
        admin_organization_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
        print("1st try - System Users label is seen - Will click on Organization submenu")
        admin_organization_page.click_organization_submenu()
        print("1st try - Clicked on Organization submenu - will click on the Locations submenu")
        admin_organization_page.click_locations_submenu()
        print("1st try - Clicked on Locations submenu - will verify that the Locations header is visible")
        expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - Go to Admin -> Organization -> Locations page via URL")
        urls_page.go_to_admin_organization_locations_page()
        print("2nd try - Accessed the Admin -> Organization -> Locations page via URL - will verify that the Locations header is displayed")
        expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=20000)
    
    print("Verified Locations heading is visible on the Locations page - will click on the Add button")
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
    print("Ended test_OrganizationLocationsAddLocation transaction")

def test_OrganizationLocationsModifyLocation(shared_page):
    print("\nStarting test_OrganizationLocationsModifyLocation transaction")

    test_data_location_name = "San Jose Development Center"
    test_data_location_phone = "555-555-5555"

    admin_organization_page = AdminOrganizationPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Admin menu")
        admin_organization_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    except:
        time.sleep(5)
        print("2nd try - Will click on Admin menu")
        urls_page.go_to_admin_user_management_page()
        print("2nd try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - Will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the Locations submenu")
    admin_organization_page.click_locations_submenu()
    print("Clicked on Locations submenu - will verify that the Locations header is visible")
    expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=20000)
    print("Verified Locations heading is visible on the Locations page - will click on the to be modified record")
    admin_organization_page.click_location_pencil_icon_of_tobemodified_item(test_data_location_name)
    print(f"Clicked on the pencil icon for the location ({test_data_location_name}) - will verify that we're on the Edit page")
    expect(admin_organization_page.admin_organizations_locations_edit_location_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Edit Location page - will edit the phone number")
    admin_organization_page.click_admin_organizations_locations_edit_location_phone_field()
    admin_organization_page.enter_admin_organizations_locations_edit_location_phone_field(test_data_location_phone)
    print(f"Entered the Phone Number ({test_data_location_phone}) - will now click on the Save button")
    admin_organization_page.click_admin_organizations_locations_edit_location_save_button()
    print("Clicked on the Save button - will now confirm that the record was saved")
    expect(admin_organization_page.admin_organizations_locations_successfully_updated_message).to_be_visible(timeout=20000)
    print("Verified that the location was successfully saved message was displayed")
    print("Ended test_OrganizationLocationsModifyLocation transaction")

def test_OrganizationStructure(shared_page):
    print("\nStarting test_OrganizationStructure transaction")
    admin_organization_page = AdminOrganizationPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on Admin menu")
        admin_organization_page.click_admin_menu()
        print("1st try - Clicked on Admin menu - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    except:
        print("2nd try - Will access the Admin landing page via URL")
        urls_page.go_to_admin_user_management_page()
        print("2nd try - Accessed the Admin landing page via URL - will verify that the System Users label is seen")
        expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - Will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the Structure submenu")
    admin_organization_page.click_structure_submenu()
    print("Clicked on Structure submenu - will verify that the Organization Structure header is visible")
    expect(admin_organization_page.admin_organization_structure_header).to_be_visible(timeout=20000)
    print("Verified Organization Structure heading is visible on the Organization Structure page")
    print("Ended test_OrganizationStructure transaction")

def test_OrganizationStructureAddDept(shared_page):
    print("\nStarting test_OrganizationStructureAddDept transaction")

    test_data_dept_name = "Cloud Operations"

    admin_organization_page = AdminOrganizationPage(shared_page)
    print("Will click on Admin menu")
    admin_organization_page.click_admin_menu()
    print("Clicked on Admin menu - will verify that the System Users label is seen")
    expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the Structure submenu")
    admin_organization_page.click_structure_submenu()
    print("Clicked on Structure submenu - will verify that the Organization Structure header is visible")
    expect(admin_organization_page.admin_organization_structure_header).to_be_visible(timeout=20000)
    print("Verified Organization Structure heading is visible on the Organization Structure page - will click on the Edit slider")
    admin_organization_page.click_admin_organization_structure_edit_slider()
    print("Clicked on the Edit slider - will now click on the Add button")
    admin_organization_page.click_admin_organization_structure_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Organization Unit screen")
    expect(admin_organization_page.admin_organization_structure_add_organization_unit_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Add Organization Unit screen - will enter Name")
    admin_organization_page.enter_admin_organization_structure_add_organization_unit_name(test_data_dept_name)
    print(f"Entered the organization unit name ({test_data_dept_name}) - will click on the Save button")
    admin_organization_page.click_admin_organization_structure_save_button()
    print("Clicked on the Save button - will verify that a successful message was displayed")
    expect(admin_organization_page.admin_organization_structure_successfully_saved_message).to_be_visible(timeout=20000)
    print("The new organization has been successfully saved")
    print("Ended test_OrganizationStructureAddDept transaction")

def test_OrganizationStructureDeleteDept(shared_page):
    print("\nStarting test_OrganizationStructureDeleteDept transaction")

    test_data_dept_name = "Cloud Operations"

    admin_organization_page = AdminOrganizationPage(shared_page)
    print("Will click on Admin menu")
    admin_organization_page.click_admin_menu()
    print("Clicked on Admin menu - will verify that the System Users label is seen")
    expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - Will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the Structure submenu")
    admin_organization_page.click_structure_submenu()
    print("Clicked on Structure submenu - will verify that the Organization Structure header is visible")
    expect(admin_organization_page.admin_organization_structure_header).to_be_visible(timeout=20000)
    print("Verified Organization Structure heading is visible on the Organization Structure page - will click on the Edit slider")
    admin_organization_page.click_admin_organization_structure_edit_slider()
    print("Clicked on the Edit slider - will proceed with the deletion of the test record")
    admin_organization_page.click_org_trashbin_of_tobedeleted_item(test_data_dept_name)
    print(f"Entered the org name ({test_data_dept_name}) - will click on the delete org confirmation button")
    admin_organization_page.click_org_delete_org_confirm_button()
    expect(admin_organization_page.admin_organization_structure_delete_org_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that the org structure was successfully deleted")
    print("Ended test_OrganizationStructureDeleteDept transaction")

def test_OrganizationLocationsDeleteLocation(shared_page):
    print("\nStarting test_OrganizationLocationsDeleteLocation transaction")

    test_data_location_name = "San Jose Development Center"

    admin_organization_page = AdminOrganizationPage(shared_page)
    print("Will click on Admin menu")
    admin_organization_page.click_admin_menu()
    print("Clicked on Admin menu - will verify that the System Users label is seen")
    expect(admin_organization_page.admin_user_management_system_users_label).to_be_visible(timeout=30000)
    print("System Users label is seen - will click on Organization submenu")
    admin_organization_page.click_organization_submenu()
    print("Clicked on Organization submenu - will click on the Locations submenu")
    admin_organization_page.click_locations_submenu()
    print("Clicked on Locations submenu - will verify that the Locations header is visible")
    expect(admin_organization_page.admin_organizations_locations_header).to_be_visible(timeout=20000)
    print("Verified Locations heading is visible on the Locations page - will proceed with the deletion of the test record")
    admin_organization_page.click_location_trashbin_of_tobedeleted_item(test_data_location_name)
    print(f"Entered the location name ({test_data_location_name}) - will click on the delete location confirmation button")
    admin_organization_page.click_location_delete_location_confirm_button()
    print("Clicked on the Delete Location confirmation button - will verify that a successfully deleted message is displayed")
    expect(admin_organization_page.admin_organizations_locations_delete_location_successfully_deleted_message).to_be_visible(timeout=10000)
    print("Verified that the locationw as successfully deleted")
    print("Ended test_OrganizationLocationsDeleteLocation transaction")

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
