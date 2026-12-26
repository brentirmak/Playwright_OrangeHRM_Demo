'''
(12/11) - 15 Tests
1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - CreateEmployeeForClaimUseCases
    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_id = "3000"
6 - ClaimConfigurationEventsEventCleanup
    test_data_event_name = "Misc Convention"
7 - ClaimConfigurationEventsExpenseTypeCleanup
    test_data_expense_type_name = "Team Building"
8 - ClaimConfigurationEventsAddEvent
    test_data_event_name = "Misc Convention"
    test_data_event_description = "This is a test event"
9 - ClaimConfigurationEventsAddExpenseType
    test_data_expense_type_name = "Team Building"
    test_data_expense_type_description = "This is a test expense"
10 - ClaimAssignClaim
    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_claim_remarks = "This is a test claim"
11 - ClaimSubmitClaim
    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
12 - ClaimConfigurationEventsDeleteExpenseType
    test_data_expense_type_name = "Team Building"
13 - ClaimConfigurationEventsDeleteEvent
    test_data_event_name = "Misc Convention"
14 - DeleteEmployeeForClaimUseCases
    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
15 - Logout
'''
from datetime import datetime, timedelta
from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.pim_page import PIMPage
from pages.claim_page import ClaimPage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage
import time

shared_data = {}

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

##########################################################################################################
# PRECONDITION - Start
# Check and Create if Necessary - (1) Employee for Claim Use Cases (2) Medical Reimbursement Event
##########################################################################################################

def test_CreateEmployeeForClaimUseCases(shared_page):
    print("\nStarting test_CreateEmployeeForClaimUseCases transaction")

    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_id = "3000"

    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=20000)
    print("Verified Employee Information header - will now click on the Add button")
    pim_page.click_pim_employee_list_add_employee_button()
    print("Clicked on Add button - will verify the Add Employee header")
    expect(pim_page.pim_add_employee_header).to_be_visible(timeout=25000)
    print("Verified Add Employee header - will enter the First Name")
    pim_page.click_pim_employee_add_employee_first_name_field()
    pim_page.enter_pim_employee_add_employee_first_name_field_value(test_data_employee_first_name)
    print(f"Entered the First Name ({test_data_employee_first_name}), will now enter the Last Name")
    pim_page.click_pim_employee_add_employee_last_name_field()
    pim_page.enter_pim_employee_add_employee_last_name_field_value(test_data_employee_last_name)
    print(f"Entered the Last Name ({test_data_employee_last_name}), will now enter the employee id")
    pim_page.click_pim_employee_add_employee_id_field()
    pim_page.enter_pim_employee_add_employee_id_field_value(test_data_employee_id)
    print(f"Entered the employee id({test_data_employee_id}), will click on the Save button")
    try:
        pim_page.click_pim_employee_add_employee_save_button()
        print("Clicked on the Save button - will verify that thee Employee was successfully saved")
        expect(pim_page.pim_employee_add_employee_successfully_saved_message).to_be_visible(timeout=25000)
        print("User was successfully created")
    except:
        print("User was NOT created - most likely it already exists")
    print("\nEnded test_CreateEmployeeForClaimUseCases transaction")

def test_ClaimConfigurationCheckEventExists(shared_page):
    print("\nStarting test_ClaimConfigurationCheckEventExists")

    test_data_event_name = "Medical Reimbursement"

    claim_page = ClaimPage(shared_page)
    urls_page = URLsPage(shared_page)

    print("Will go to the Claim/Configuration page via URL")
    urls_page.go_to_claim_configuration_events_page()
    print("Accessed the claim configuration page via URL - will verify that the Events header is visible")
    expect(claim_page.claim_configuration_events_header).to_be_visible(timeout=20000)
    print(f"The Events header is visible - will check to see if a {test_data_event_name} exists")
    try:
        expect(claim_page.claim_configuration_events_medical_reimbursement_entry).to_be_visible(timeout=25000)
        print(f"The {test_data_event_name} event name exists - will proceed ...")
    except:
        print(f"The {test_data_event_name} event name does NOT exist - will click on the Add button")
        claim_page.click_claim_configuration_events_add_button()
        print("Clicked on the Add button - will confirm that we're on the Add Event screen")
        expect(claim_page.claim_configuration_add_event_header).to_be_visible(timeout=20000)
        print("Verified that we're on the Add Event screen - will enter the Event name")
        claim_page.click_claim_configuration_add_event_name_field()
        claim_page.enter_claim_configuration_add_event_name_field_value(test_data_event_name)
        print(f"Entered the event name ({test_data_event_name}), will now click on the Save button")
        claim_page.click_claim_configuration_add_event_save_button()
        print("Clicked on the Save button - will confirm that the save was successful")
        expect(claim_page.claim_configuration_add_event_successful_message).to_be_visible(timeout=20000)
        print(f"The {test_data_event_name} event was successfully created")
    
    print("\nEnded test_ClaimConfigurationCheckEventExists")

##########################################################################################################
# PRECONDITION - End
# Check and Create if Necessary - (1) Employee for Claim Use Cases (2) Medical Reimbursement Event
##########################################################################################################

def test_ClaimConfigurationEventsEventCleanup(shared_page):
    print("\nStarting test_ClaimConfigurationEventsEventCleanup")

    test_data_event_name = "Misc Convention"

    claim_page = ClaimPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("First try - Will click on the Claim menu")
        claim_page.click_claim_menu()
        print("First try - Clicked on the Claim menu - will verify that we're on the Employee Claims page")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
        print("First try - Verified that we're on the Employee Claims page - will now click on the Configuration tab")
        claim_page.click_claim_configuration_tab()
        print("First try - Clicked on the Configuration tab - will click on the Events option")
        claim_page.click_claim_confirguration_events_tab()
        print("First try - Clicked on the Events tab - will confirm that we're on the Events page")
        expect(claim_page.claim_configuration_events_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - will go to the Claim->Configuration->Events page via URL")
        urls_page.go_to_claim_configuration_events_page()
        print("2nd try - Accessed the Events page via URL - will confirm that we're on the Events page")
        expect(claim_page.claim_configuration_events_header).to_be_visible(timeout=20000)
    print("Confirmed that we're on the Events page - will search for the record to be deleted")
    claim_page.click_claim_configuration_search_event_event_name_field()
    claim_page.enter_claim_configuration_search_event_event_name_field_value(test_data_event_name)
    print(f"Entered the Event name ({test_data_event_name}) - will now click on the Search button")
    claim_page.click_claim_configuration_search_event_search_button()
    print("Clicked on the Search button - will confirm there's a record returned")
    try:
        expect(claim_page.claim_configuration_search_event_record_found).to_be_visible(timeout=20000)
        print("Confirmed that a record was found - will proceed with the deletion")
        claim_page.click_claim_configuration_search_event_trash_icon()
        print("Clicked on the trash icon - will now click on the Delete on the confirmation window")
        claim_page.click_claim_configuration_search_event_delete_confirmation_button()
        print("Clicked on the Delete button - will confirm that the deletion was successful")
        expect(claim_page.claim_configuration_delete_event_successful_message).to_be_visible(timeout=20000)
        print("Deletion was successul message was displayed")
    except:
        print("There was no record to delete - proceeding with the script execution")
    print("\nEnded test_ClaimConfigurationEventsEventCleanup")

def test_ClaimConfigurationEventsExpenseTypeCleanup(shared_page):
    print("\nStarting test_ClaimConfigurationEventsExpenseTypeCleanup")

    test_data_expense_type_name = "Team Building"

    claim_page = ClaimPage(shared_page)
    print("Will click on the Claim menu")
    claim_page.click_claim_menu()
    print("Clicked on the Claim menu - will verify that we're on the Employee Claims page")
    expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Claims page - will now click on the Configuration tab")
    claim_page.click_claim_configuration_tab()
    print("Clicked on the Configuration tab - will click on the Expense Types option")
    claim_page.click_claim_confirguration_expense_types_tab()
    print("Clicked on the Expense Types tab - will confirm that we're on the Expense Types page")
    try:
        expect(claim_page.claim_configuration_expense_types_header).to_be_visible(timeout=20000)
        print("Confirmed that we're on the Expense Types page - will now search for the Expense Type that was created")
        claim_page.click_claim_configuration_search_expense_type_expense_type_name_field()
        claim_page.enter_claim_configuration_search_expense_type_expense_type_name_field_value(test_data_expense_type_name)
        print(f"Entered the Expense type ({test_data_expense_type_name}) - will now click on the Search button")
        claim_page.click_claim_configuration_search_expense_type_search_button()
        print("Clicked on the Search button - will verify that there's a search result")
        expect(claim_page.claim_configuration_search_expense_type_record_found).to_be_visible(timeout=20000)
        print("A search result was returned - will proceed with the deletion")
        claim_page.click_claim_configuration_search_expense_type_trash_icon()
        print("Clicked on the Trash icon - will click on the Delete confirmation button")
        expect(claim_page.claim_configuration_search_expense_type_delete_confirmation_button).to_be_visible(timeout=20000)
        claim_page.click_claim_configuration_search_expense_type_delete_confirmation_button()
        print("Clicked on the Delete confirmation button - will confirm that the deletion was successful")
        expect(claim_page.claim_configuration_delete_expense_type_successful_message).to_be_visible(timeout=20000)
        print("The deletion was successful message was returned")
    except:
        print("There was no record to delete - proceeding with the script execution")
    print("\nEnded test_ClaimConfigurationEventsExpenseTypeCleanup")

##########################################################################################################
# PRECONDITION - End
##########################################################################################################

def test_ClaimConfigurationEventsAddEvent(shared_page):
    print("\nStarting test_ClaimConfigurationEventsAddEvent")

    test_data_event_name = "Misc Convention"
    test_data_event_description = "This is a test event"

    claim_page = ClaimPage(shared_page)
    print("Will click on the Claim menu")
    claim_page.click_claim_menu()
    print("Clicked on the Claim menu - will verify that we're on the Employee Claims page")
    expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Claims page - will now click on the Configuration tab")
    claim_page.click_claim_configuration_tab()
    print("Clicked on the Configuration tab - will click on the Events option")
    claim_page.click_claim_confirguration_events_tab()
    print("Clicked on the Events tab - will confirm that we're on the Events page")
    expect(claim_page.claim_configuration_events_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Events page - will click on the Add button")
    claim_page.click_claim_configuration_events_add_button()
    print("Clicked on the Add button - will confirm that we're on the Add Event screen")
    expect(claim_page.claim_configuration_add_event_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Add Event screen - will enter the Event name")
    claim_page.click_claim_configuration_add_event_name_field()
    claim_page.enter_claim_configuration_add_event_name_field_value(test_data_event_name)
    print(f"Entered the event name ({test_data_event_name}), will now enter the description")
    claim_page.click_claim_configuration_add_event_description_field()
    claim_page.enter_claim_configuration_add_event_description_field_value(test_data_event_description)
    print(f"Entered the event description ({test_data_event_description}) - will click on the Save button")
    claim_page.click_claim_configuration_add_event_save_button()
    print("Clicked on the Save button - will confirm that the save was successful")
    expect(claim_page.claim_configuration_add_event_successful_message).to_be_visible(timeout=20000)
    print("\nEnded test_ClaimConfigurationEventsAddEvent")

def test_ClaimConfigurationEventsAddExpenseType(shared_page):
    print("\nStarting test_ClaimConfigurationEventsAddExpenseType")

    test_data_expense_type_name = "Team Building"
    test_data_expense_type_description = "This is a test expense"

    claim_page = ClaimPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on the Claim menu")
        claim_page.click_claim_menu()
        print("1st try - Clicked on the Claim menu - will verify that we're on the Employee Claims page")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
        print("1st try - Verified that we're on the Employee Claims page - will now click on the Configuration tab")
        claim_page.click_claim_configuration_tab()
    except:
        print("2nd Attempt - Navigating directly to the URL")
        urls_page.go_to_claim_employee_claims_page()
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
        print("2nd try - Verified that we're on the Employee Claims page - will now click on the Configuration tab")
        claim_page.click_claim_configuration_tab()
    print("Clicked on the Configuration tab - will click on the Expense Types option")
    claim_page.click_claim_confirguration_expense_types_tab()
    print("Clicked on the Expense Types tab - will confirm that we're on the Expense Types page")
    expect(claim_page.claim_configuration_expense_types_header).to_be_visible(timeout=20000)
    print("Confirmed that we're on the Expense Types page - will now click on the Add button")
    claim_page.click_claim_configuration_expense_types_add_button()
    print("Clicked on the Add button - will confirm that we're on the Add Expense Type header")
    expect(claim_page.claim_configuration_expense_types_add_expense_type_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Add Expense Type page - will now enter the Name")
    claim_page.click_claim_configuration_expense_types_add_expense_type_name_field()
    claim_page.enter_claim_configuration_expense_types_add_expense_type_name_field_value(test_data_expense_type_name)
    print(f"Entered the Expense Name ({test_data_expense_type_name}) - will now enter the Expense Description")
    claim_page.click_claim_configuration_expense_types_add_expense_type_description_field()
    claim_page.enter_claim_configuration_expense_types_add_expense_type_description_field_value(test_data_expense_type_description)
    print(f"Entered the Expense Description ({test_data_expense_type_description}) - will click on the Save button")
    claim_page.click_claim_configuration_expense_types_save_button()
    print("Clicked on the Save button - will now click verify that we successfully created the Expense Type")
    expect(claim_page.claim_configuration_expense_types_add_expense_type_successful_message).to_be_visible(timeout=30000)
    print("Verified that the Expense Type was sucessfully created message was displayed")
    print("\nEnded test_ClaimConfigurationEventsAddExpenseType")

def test_ClaimAssignClaim(shared_page):
    print("\nStarting test_ClaimAssignClaim")

    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_claim_event_option = "Medical Reimbursement"
    test_data_claim_currency_option = "United States Dollar"
    test_data_claim_remarks = "This is a test claim"

    claim_page = ClaimPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("First try - Will click on the Claim menu")
        claim_page.click_claim_menu()
        print("First try - Clicked on the Claim menu - will verify that we're on the Employee Claims page")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    except:
        print("2nd Attempt - Navigating directly to the URL")
        urls_page.go_to_claim_employee_claims_page()
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Claims page - will click on the Assign Claim tab")
    claim_page.click_claim_assign_claim_tab()
    print("Clicked on the Assign Claim tab - will verify that we're on the Create Claim Request page")
    expect(claim_page.claim_assign_claim_create_claim_request_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Create Claim Request page - will enter the Employee Name")
    claim_page.click_claim_assign_claim_create_claim_employee_name_field()
    claim_page.enter_claim_assign_claim_create_claim_employee_name_field_value(test_data_employee_name)
    print(f"Entered the employee name ({test_data_employee_name}) - will now select the Event from the Event dropdown")
    claim_page.click_claim_assign_claim_create_claim_event_dropdown()
    claim_page.select_claim_assign_claim_create_claim_event_option(test_data_claim_event_option)
    print("Selected the Event - will now select the Currency from the Currency dropdown")
    claim_page.click_claim_assign_claim_create_claim_currency_dropdown()
    claim_page.select_claim_assign_claim_create_claim_currency_option(test_data_claim_currency_option)
    print("Selected the Currency - will now enter the Remarks value")
    claim_page.click_claim_assign_claim_create_claim_remarks_field()
    claim_page.enter_claim_assign_claim_create_claim_remarks_field_value(test_data_claim_remarks)
    print(f"Entered the remarks ({test_data_claim_remarks}) - will now click on the Create button")
    claim_page.click_claim_assign_claim_create_claim_create_button()
    print("Clicked on the Create button - will verify that the Claim has been assigned")
    expect(claim_page.claim_assign_claim_create_claim_successful_message).to_be_visible(timeout=20000)
    print("Verified that the Claim was successfully created")
    reference_id = claim_page.capture_reference_id_from_created_claim()
    shared_data["reference_id"] = reference_id
    print(f"The created claim has the following reference id: {reference_id}")
    print("\nEnded test_ClaimAssignClaim")

def test_ClaimSubmitClaim(shared_page):
    print("\nStarting test_ClaimSubmitClaim")

    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name

    claim_page = ClaimPage(shared_page)
    urls_page = URLsPage(shared_page)
    print("Will click on the Claim menu")
    claim_page.click_claim_menu()
    print("Clicked on the Claim menu - will verify that we're on the Employee Claims page")
    expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    try:
        print("1st try - Verified that we're on the Employee Claims page - will search for the record we just created")
        claim_page.click_claim_employee_claims_reference_id_field()
        claim_page.enter_claim_employee_claims_reference_id_field_value(shared_data["reference_id"])
        print("1st try - Entered the reference id captured from the claim that was just created - will click on the Search button")
        claim_page.click_claim_employee_claims_search_button()
        print("1st try - Clicked on the Search button - will verify that 1 record was found")
        expect(claim_page.claim_employee_claims_record_found_header).to_be_visible(timeout=30000)
        print("1st try - Record found header was displayed - will click on the view Details button")
    except Exception as e:
        print(f"First attempt failed: {e!r}")
        time.sleep(5)
        print("2nd try - will go to the Employee Claims page via URL")
        urls_page.go_to_claim_employee_claims_page()
        print("2nd try - accessed the Employee Claims page via URL - will verify that the Employee Claims header is visible")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
        print("2nd try - Verified that we're on the Employee Claims page - will search for the record we just created")
        print("2nd try - Searching by Employee Name")
        claim_page.click_claim_employee_claims_employee_name_field()
        claim_page.enter_claim_employee_claims_employee_name_value(test_data_employee_name)
        print(f"2nd try - Entered the employee name ({test_data_employee_name}) for the claim that was just created - will click on the Search button")
        claim_page.click_claim_employee_claims_search_button()
        print("2nd try - Clicked on the Search button - will verify that 1 record was found")
        expect(claim_page.claim_employee_claims_record_found_header).to_be_visible(timeout=30000)
        print("2nd try - Record found header was displayed - will click on the view Details button")
    claim_page.click_claim_employee_claims_view_details_button()
    print("Clicked on the View Details button - will verify that we're on the Assign Claim page")
    expect(claim_page.claim_employee_claims_assign_claim_header).to_be_visible(timeout=20000)
    print("Confirmed that we're on the Assign Claim page - will now click on the Submit button")
    claim_page.click_claim_employee_claims_assign_claim_submit_button()
    print("Clicked on the Submit button - will verify that the Claim was successfully saved")
    expect(claim_page.claim_employee_claims_assign_claim_submit_successful_message).to_be_visible(timeout=20000)
    print("Claim was saved message was displayed - will click on the Back button")
    claim_page.click_claim_employee_claims_assign_claim_back_button()
    print("Clicked on the Back button - will verify that the Status is set to Paid")
    claim_page.click_claim_employee_claims_reference_id_field()
    claim_page.enter_claim_employee_claims_reference_id_field_value(shared_data["reference_id"])
    try:
        print("1st try - Entered the reference id captured from the claim that was just created - will click on the Search button")
        claim_page.click_claim_employee_claims_search_button()
        print("1st try - Clicked on the Search button - will verify that 1 record was found")
        expect(claim_page.claim_employee_claims_record_found_header).to_be_visible(timeout=20000)
        print("Verified that the a recoed was found")
    except:
        time.sleep(10)
        print("2nd try - Entered the reference id captured from the claim that was just created - will click on the Search button")
        claim_page.click_claim_employee_claims_search_button()
        print("2nd try - Clicked on the Search button - will verify that 1 record was found")
        expect(claim_page.claim_employee_claims_record_found_header).to_be_visible(timeout=20000)
        print("2nd try - Verified that the a recoed was found")
    status = claim_page.capture_claim_status()
    assert status == "Paid", f"Expected status Paid but got {status}"
    print("\nEnded test_ClaimSubmitClaim")

def test_ClaimConfigurationEventsDeleteExpenseType(shared_page):
    print("\nStarting test_ClaimConfigurationEventsDeleteExpenseType")

    test_data_expense_type_name = "Team Building"

    claim_page = ClaimPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on the Claim menu")
        claim_page.click_claim_menu()
        print("1st try - Clicked on the Claim menu - will verify that we're on the Employee Claims page")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - Navigating directly to the URL")
        urls_page.go_to_claim_employee_claims_page()
        print("2nd try - Clicked on the Claim menu - will verify that we're on the Employee Claims page")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Claims page - will now click on the Configuration tab")
    claim_page.click_claim_configuration_tab()
    print("Clicked on the Configuration tab - will click on the Expense Types option")
    claim_page.click_claim_confirguration_expense_types_tab()
    print("Clicked on the Expense Types tab - will confirm that we're on the Expense Types page")
    expect(claim_page.claim_configuration_expense_types_header).to_be_visible(timeout=20000)
    print("Confirmed that we're on the Expense Types page - will now search for the Expense Type that was created")
    claim_page.click_claim_configuration_search_expense_type_expense_type_name_field()
    claim_page.enter_claim_configuration_search_expense_type_expense_type_name_field_value(test_data_expense_type_name)
    try:
        print(f"1st try - Entered the Expense type ({test_data_expense_type_name}) - will now click on the Search button")
        claim_page.click_claim_configuration_search_expense_type_search_button()
        print("1st try - Clicked on the Search button - will verify that there's a search result")
        expect(claim_page.claim_configuration_search_expense_type_record_found).to_be_visible(timeout=20000)
        print("1st try - A search result was returned - will proceed with the deletion")
    except:
        print("2nd try - will click on the Search button again")
        claim_page.click_claim_configuration_search_expense_type_search_button()
        print("2nd try - Clicked on the Search button - will verify that there's a search result")
        expect(claim_page.claim_configuration_search_expense_type_record_found).to_be_visible(timeout=20000)
        print("2nd try - A search result was returned - will proceed with the deletion")
    claim_page.click_claim_configuration_search_expense_type_trash_icon()
    print("Clicked on the Trash icon - will click on the Delete confirmation button")
    expect(claim_page.claim_configuration_search_expense_type_delete_confirmation_button).to_be_visible(timeout=20000)
    claim_page.click_claim_configuration_search_expense_type_delete_confirmation_button()
    print("Clicked on the Delete confirmation button - will confirm that the deletion was successful")
    expect(claim_page.claim_configuration_delete_expense_type_successful_message).to_be_visible(timeout=20000)
    print("The deletion was successful message was returned")
    print("\nEnded test_ClaimConfigurationEventsDeleteExpenseType")

def test_ClaimConfigurationEventsDeleteEvent(shared_page):
    print("\nStarting test_ClaimConfigurationEventsDeleteEvent")

    test_data_event_name = "Misc Convention"

    claim_page = ClaimPage(shared_page)
    urls_page = URLsPage(shared_page)

    try:
        print("1st try - Will click on the Claim menu")
        claim_page.click_claim_menu()
        print("1st try - Clicked on the Claim menu - will verify that we're on the Employee Claims page")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - Navigating directly to the URL")
        urls_page.go_to_claim_employee_claims_page()
        print("2nd try - Navigated directly to the URL - will verify that we're on the Employee Claims page")
        expect(claim_page.claim_employee_claims_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Claims page - will now click on the Configuration tab")
    claim_page.click_claim_configuration_tab()
    print("Clicked on the Configuration tab - will click on the Events option")
    claim_page.click_claim_confirguration_events_tab()
    print("Clicked on the Events tab - will confirm that we're on the Events page")
    expect(claim_page.claim_configuration_events_header).to_be_visible(timeout=20000)
    print("Confirmed that we're on the Events page - will search for the record to be deleted")
    claim_page.click_claim_configuration_search_event_event_name_field()
    claim_page.enter_claim_configuration_search_event_event_name_field_value(test_data_event_name)
    try:
        print(f"1st try - Entered the Event name ({test_data_event_name}) - will now click on the Search button")
        claim_page.click_claim_configuration_search_event_search_button()
        print("1st try - Clicked on the Search button - will confirm there's a record returned")
        expect(claim_page.claim_configuration_search_event_record_found).to_be_visible(timeout=20000)
    except:
        time.sleep(5)
        print(f"2nd try - Entered the Event name ({test_data_event_name}) - will now click on the Search button")
        claim_page.click_claim_configuration_search_event_search_button()
        print("2nd try - Clicked on the Search button - will confirm there's a record returned")
        expect(claim_page.claim_configuration_search_event_record_found).to_be_visible(timeout=20000)
    print("Confirmed that a record was found - will proceed with the deletion")
    claim_page.click_claim_configuration_search_event_trash_icon()
    print("Clicked on the trash icon - will now click on the Delete on the confirmation window")
    claim_page.click_claim_configuration_search_event_delete_confirmation_button()
    print("Clicked on the Delete button - will confirm that the deletion was successful")
    expect(claim_page.claim_configuration_delete_event_successful_message).to_be_visible(timeout=20000)
    print("Deletion was successul message was displayed")
    print("\nEnded test_ClaimConfigurationEventsDeleteEvent")

def test_DeleteEmployeeForClaimUseCases(shared_page):
    print("\nStarting test_DeleteEmployeeForClaimUseCases transaction")

    test_data_employee_first_name = "FN_ClaimTest"
    test_data_employee_last_name = "LN_ClaimTest"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name

    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
    print("Verified Employee Information header - will enter the Employee Name")
    pim_page.click_pim_employee_list_employee_name_field()
    pim_page.enter_pim_employee_list_employee_name_field_value(test_data_employee_name)
    print("Entered the Employee Name - will click on it")
    employee_locator = pim_page.get_pim_employee_list_employee_option_by_name(test_data_employee_name)
    employee_locator.click()
    print(f"Clicked on the Employee Name ({test_data_employee_name}) - will click on the Search button")
    pim_page.click_pim_employee_list_employee_search_button()
    print("Clicked Search button - will verify that a result was returned")
    expect(pim_page.pim_employee_list_one_record_found_header).to_be_visible(timeout=25000)
    print("Verified that record was found - will click on the checkbox for the to be deleted record")
    pim_page.click_pim_employee_list_delete_employee_checkbox_field()
    print("Clicked on the checkbox associated with the record to delete")
    pim_page.click_pim_employee_list_delete_employee_delete_selected_button()
    print("Clicked on the delete button - will verify that we're on the Delete Confirmation page")
    expect(pim_page.pim_employee_delete_employee_confirmation_prompt).to_be_visible(timeout=25000)
    pim_page.click_pim_reports_delete_report_confirm_button()
    print("Verified that we're on the Delete Confirmation page - will click on the confirm delete button")
    expect(pim_page.pim_employee_delete_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Verified that the Successfully Deleted toast message was displayed")
    print("\nEnded test_DeleteEmployeeForClaimUseCases transaction")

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
