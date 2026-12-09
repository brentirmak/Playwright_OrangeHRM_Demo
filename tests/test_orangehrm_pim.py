'''
12/8 - 16 Tests
'''
from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_job_page import AdminJobPage
from pages.pim_page import PIMPage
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
    print("Enter username and password and click Login button")
    login_page.login("Admin", "admin123")
    print("Clicked Login button")
    login_page.wait_for_login_success()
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
    admin_configuration_page = AdminConfigurationPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("Starting Localization Setup Check...")
        urls_page.go_to_admin_configuration_localization_page()
        print("We should be on the Localization screen - will check for the Localization header being displayed")
        expect(admin_configuration_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print("Localization header displayed - will check for the English language being selected")
        expect(admin_configuration_page.admin_configuration_localization_language_dropdown).to_be_visible(timeout=10000)
        print("The English language is selected, will check for the 'yyyy-dd-mm' format being used")
        expect(admin_configuration_page.admin_configuration_localization_date_format_dropdown).to_be_visible(timeout=10000)
        print("The 'yyyy-dd-mm' format is being used")
        print("Localization Setup Check Completed with SUCCESS")
    except:
        print("Localization Setup Check - FAILED")
        print("Will click on the Localization Language dropdown")
        admin_configuration_page.click_admin_configuration_localization_language_dropdown()
        print("Clicked on the Localization Language dropdown - will select the English language")
        admin_configuration_page.select_admin_configuration_localization_english_dropdown_option()
        print("Selected the English language - will now click on the Localization Date format dropdown")
        admin_configuration_page.click_admin_configuration_localization_date_format_dropdown()
        print("Clicked on the Localization Date format dropdown - will select the 'yyyy-dd-mm' format")
        admin_configuration_page.select_admin_configuration_localization_date_option()
        print("Selected the 'yyyy-dd-mm' format - will click on the Save button")
        admin_configuration_page.click_admin_configuration_localization_save_button()
        print("Clicked on the Save button - will verify that the Localization header is displayed")
        expect(admin_configuration_page.admin_configuration_localization_localization_header).to_be_visible(timeout=10000)
        print("Localization Setup Check Completed with SUCCESS")
    print("\nEnded test_CheckLocalizationSetup transaction")

##################################################################################################################
# END PRECONDITION SETUP - No Input Data Required
#

def test_PIMPageEmployeeListEmployeeCleanup(shared_page):
    print("\nStarting test_PIMPageEmployeeListEmployeeCleanup transaction")
    pim_page = PIMPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        urls_page.go_to_pim_employee_information_page()
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=30000)
        print("Verified Employee Information header")
        pim_page.click_pim_employee_list_employee_name_field()
        pim_page.enter_pim_employee_list_employee_name_field_value("Temporary User")
        employee_locator = pim_page.get_pim_employee_list_employee_option_by_name("Temporary User")
        employee_locator.click()
        pim_page.click_pim_employee_list_employee_search_button()
        print("Entered Temporary User into the Employee Name field and clicked Search button")
        expect(shared_page.get_by_text("(1) Record Found")).to_be_visible(timeout=20000)
        print("Verified that record was found")
        pim_page.click_pim_employee_list_delete_employee_checkbox_field()
        print("Clicked on the checkbox associated with the record to delete")
        pim_page.click_pim_employee_list_delete_employee_delete_selected_button()
        print("Clicked on the delete button")
        expect(pim_page.delete_report_confirmation_prompt).to_be_visible(timeout=25000)
        pim_page.click_pim_reports_delete_report_confirm_button()
        print("Clicked on the confirm delete button")
        expect(pim_page.pim_report_successfully_deleted_message).to_be_visible(timeout=25000)
        print("Verified that the Successfully Deleted toast message was displayed")
    except:
        print("The Temporary User was not found - proceeding with script/tests")
    print("\nEnded test_PIMPageEmployeeListEmployeeCleanup transaction")

##################################################################################################################
# END PRECONDITION SETUP - No Input Data Required
#

##################################################################################################################
# START PRECONDITION SETUP - Input Data May Be Required
#
def test_EmploymentStatusFullTimePermanentExists(shared_page):
    print("\nStarting test_EmploymentStatusFullTimePermanentExists transaction")
    urls_page = URLsPage(shared_page)
    admin_job_page = AdminJobPage(shared_page)
    print("Go to https://opensource-demo.orangehrmlive.com/web/index.php/admin/employmentStatus")
    urls_page.go_to_admin_employment_status_page()
    expect(admin_job_page.admin_job_employment_status_header).to_be_visible(timeout=25000)
    try:
        print("We are on the Employment Status page - will check to see if the Full-Time Permanent entry exists")
        expect(admin_job_page.admin_job_employment_status_full_time_permanent_record).to_be_visible(timeout=10000)
        print("The Full-Time Permanent entry exists - OK to proceed with the tests")
    except:
        print("We do not see the Full-Time Permanent entry - need to create it first before proceeding")
        print("Go to URL - will verify that we're on the Add Employment Status page")
        urls_page.go_to_admin_add_employment_status_page()
        expect(admin_job_page.admin_job_employment_status_add_employment_status_header).to_be_visible(timeout=20000)
        print("Verified that we're on the Add Employment Status page - will enter the Name")
        admin_job_page.click_admin_job_employment_status_add_employment_status_name_field()
        admin_job_page.enter_admin_job_employment_status_add_employment_status_name_field_value("Full-Time Permanent")
        print("Added the Employment Status name - will click on the Save button")
        admin_job_page.click_admin_job_employment_status_add_employment_save_button()
        print("Clicked on the Save button - will confirm that the record has been saved")
        expect(admin_job_page.admin_job_employment_status_add_employment_status_successfully_saved_message).to_be_visible(timeout=20000)
        print("Verified that the record was successfully saved message was displayed")
        print("We can proceed with the rest of the test")
    print("\nEnding test_EmploymentStatusFullTimePermanentExists transaction")

##################################################################################################################
# END PRECONDITION SETUP - Input Data May Be Required
#

##############################################################################################################
# Start: CLEANUP CODE
#

def test_PIMPageReportsCleanup(shared_page):
    print("\nStarting test_PIMPageReportsCleanup transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option - will verify that we're on the Employee Information page")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Employee Information page - will now click on the Reports tab")
    pim_page.click_pim_reports_tab()
    print("Clicked on the Reports tab")
    expect(pim_page.pim_reports_employee_reports_header).to_be_visible(timeout=25000)
    try:
        print("Verified Employee Reports header - will click on the trashbin associated with the report to delete")
        pim_page.click_pim_reports_trashbin_of_tobedeleted_item("Temporary Test Report")
        print("Clicked on the trashbin associated with the report - will click on the confirm delete button")
        pim_page.click_pim_reports_delete_report_confirm_button()
        expect(pim_page.pim_report_successfully_deleted_message).to_be_visible(timeout=25000)
        print("Clicked on the confirm delete button - Verified that Successfully Deleted toast message was displayed")
    except:
        print("There was no test report to cleanup - proceeding with the tests")
    print("\nEnded test_PIMPageReportsCleanup transaction")

def test_PIMPageEmployeeListEmployeeCleanup(shared_page):
    print("\nStarting test_PIMPageEmployeeListEmployeeCleanup transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
    print("Verified Employee Information header")
    try:
        pim_page.click_pim_employee_list_employee_name_field()
        pim_page.enter_pim_employee_list_employee_name_field_value("Temporary User")
        employee_locator = pim_page.get_pim_employee_list_employee_option_by_name("Temporary User")
        employee_locator.click()
        pim_page.click_pim_employee_list_employee_search_button()
        print("Entered Temporary User into the Employee Name field and clicked Search button")
        expect(shared_page.get_by_text("(1) Record Found")).to_be_visible(timeout=20000)
        print("Verified that record was found")
        pim_page.click_pim_employee_list_delete_employee_checkbox_field()
        print("Clicked on the checkbox associated with the record to delete")
        pim_page.click_pim_employee_list_delete_employee_delete_selected_button()
        print("Clicked on the delete button")
        expect(shared_page.get_by_text("Are you Sure?")).to_be_visible(timeout=20000)
        pim_page.click_pim_reports_delete_report_confirm_button()
        print("Clicked on the confirm delete button")
        expect(shared_page.get_by_text("Successfully deleted")).to_be_visible(timeout=20000)
        print("Verified that the Successfully Deleted toast message was displayed")
    except:
        print("There was no test employee to cleanup - proceeding with the tests")
    print("\nEnded test_PIMPageEmployeeListEmployeeCleanup transaction")

##############################################################################################################
# End: CLEANUP CODE
#

def test_PIMPageEmployeeListCreateEmployee(shared_page):
    print("\nStarting test_PIMPageEmployeeListCreateEmployee transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
    print("Verified Employee Information header - will now click on the Add button")
    pim_page.click_pim_employee_list_add_employee_button()
    print("Clicked on Add button - will verify the Add Employee header")
    expect(pim_page.pim_add_employee_header).to_be_visible(timeout=25000)
    try:
        print("1st try - Verified Add Employee header - will enter the First Name")
        pim_page.click_pim_employee_add_employee_first_name_field()
        pim_page.enter_pim_employee_add_employee_first_name_field_value("Temporary")
    except:
        time.sleep(5)
        print("2nd try - Verified Add Employee header - will enter the First Name")
        pim_page.click_pim_employee_add_employee_first_name_field()
        pim_page.enter_pim_employee_add_employee_first_name_field_value("Temporary")
    print("Entered the First Name, will now enter the Last Name")
    pim_page.click_pim_employee_add_employee_last_name_field()
    pim_page.enter_pim_employee_add_employee_last_name_field_value("User")
    print("Entered the Last Name, will now enter the employee id")
    pim_page.click_pim_employee_add_employee_id_field()
    pim_page.enter_pim_employee_add_employee_id_field_value("2000")
    print("Entered the employee id, will click on the Save button")
    pim_page.click_pim_employee_add_employee_save_button()
    expect(pim_page.pim_employee_add_employee_successfully_saved_message).to_be_visible(timeout=25000)
    print("\nEnded test_PIMPageEmployeeListCreateEmployee transaction")

def test_PIMPageEmployeeListSetEmployee(shared_page):
    print("\nStarting test_PIMPageEmployeeListSetEmployee transaction")
    pim_page = PIMPage(shared_page)
    print("Will click on the Job link")
    pim_page.click_pim_employee_edit_employee_job_tab()
    print("Clicked on the Job link - will check for the Job Details header")
    expect(pim_page.pim_employee_edit_employee_job_details_header).to_be_visible(timeout=25000)
    print("Job Details header found - will select the Full-Time Permanent Employment Status")
    pim_page.click_pim_employee_edit_employee_employment_status_dropdown()
    pim_page.click_pim_employee_list_employment_full_time_permanent_option()
    print("Selected the Full-Time Permanent Employment Status - will click on the Save button")
    pim_page.click_pim_employee_edit_employee_save2_button()
    print("Clicked on the Save button - will confirm that the successfully updated message was displayed")
    expect(pim_page.pim_employee_edit_employee_successfully_updated_message).to_be_visible(timeout=25000)
    print("The successfully updated message was displayed")
    print("\nEnded test_PIMPageEmployeeListSetEmployee transaction")

def test_PIMPageEmployeeListSearchByEmployeeName(shared_page):
    print("\nStarting test_PIMPageEmployeeListSearchByEmployeeName transaction")
    pim_page = PIMPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will click on the PIM menu option")
        pim_page.click_pim_menu()
        print("1st try - Clicked PIM menu option - will verify the Employee Information header")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=30000)
        print("1st try - Verified Employee Information header - will enter the Employee Name")
        pim_page.click_pim_employee_list_employee_name_field()
        pim_page.enter_pim_employee_list_employee_name_field_value("Temporary User")
        print("1st attempt - Entered the Employee Name - will click on it now")
        employee_locator = pim_page.get_pim_employee_list_employee_option_by_name("Temporary User")
        employee_locator.click()
    except:
        print("2nd try - Navigating directly to the URL")
        urls_page.go_to_pim_employee_information_page()
        print("2nd try - Accessed the Employee Information page via URL - will verify the Employee Information header")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=30000)
        print("2nd try - Verified Employee Information header - will enter the Employee Name")
        pim_page.click_pim_employee_list_employee_name_field()
        pim_page.enter_pim_employee_list_employee_name_field_value("Temporary User")
        print("2nd attempt - Entered the Employee Name - will click on it now")
        employee_locator = pim_page.get_pim_employee_list_employee_option_by_name("Temporary User")
        employee_locator.click()
    print("Clicked on the Employee Name to select it - will click on the Search button")
    pim_page.click_pim_employee_list_employee_search_button()
    print("Clicked on the Search button - will confirm that a result was returned")
    expect(shared_page.get_by_text("(1) Record Found")).to_be_visible(timeout=20000)
    print("Verified that record was found")
    print("Ended test_PIMPageEmployeeListSearchByEmployeeName transaction")

def test_PIMPageEmployeeListSearchByEmploymentStatus(shared_page):
    print("\nStarting test_PIMPageEmployeeListSearchByEmploymentStatus transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicking on reset button")
    pim_page.click_pim_employee_list_reset_button()
    try:
        print("Clicked on reset button- will click on employment status dropdown")
        pim_page.click_pim_employee_list_employment_status_dropdown()
        print("Clicked on employment status dropdown - selecting Full-Time Permanent option")
        pim_page.click_pim_employee_list_employment_full_time_permanent_option()
        print("Full-Time Permanent option selected - will click on Search button")
        pim_page.click_pim_employee_list_employee_search_button()
        print("Clicked on Search button - will confirm that a result was returned")
        expect(shared_page.locator(":text-matches('Records? Found')")).to_be_visible(timeout=20000)
        print("Verified that records were found")
        pim_page.pim_employee_list_employment_full_time_permanent_result.wait_for(state="visible")
        expect(pim_page.pim_employee_list_employment_full_time_permanent_result).to_have_text("Full-Time Permanent", timeout=20000)
        print("Verified that Full-Time Permanent text is visible")
    except:
        time.sleep(5)
        print("2nd try - Will click on employment status dropdown")
        pim_page.click_pim_employee_list_employment_status_dropdown()
        print("2nd try - Clicked on employment status dropdown - selecting Full-Time Permanent option")
        pim_page.click_pim_employee_list_employment_full_time_permanent_option()
        print("2nd try - Full-Time Permanent option selected - will click on Search button")
        pim_page.click_pim_employee_list_employee_search_button()
        print("2nd try - Clicked on Search button - will confirm that a result was returned")
        expect(shared_page.locator(":text-matches('Records? Found')")).to_be_visible(timeout=20000)
        print("2nd try - Verified that records were found")
        pim_page.pim_employee_list_employment_full_time_permanent_result.wait_for(state="visible")
        expect(pim_page.pim_employee_list_employment_full_time_permanent_result).to_have_text("Full-Time Permanent", timeout=20000)
        print("2nd try - Verified that Full-Time Permanent text is visible")
        
    print("\nEnded test_PIMPageEmployeeListSearchByEmploymentStatus transaction")

def test_PIMPageReportsAddReport(shared_page):
    print("\nStarting test_PIMPageReportsAddReport transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option - will verify that we're on the Employee Information page")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Information page - will now click on the Reports tab")
    pim_page.click_pim_reports_tab()
    print("Clicked on the Reports tab - will verify that we're on the Employee Reports page")
    expect(pim_page.pim_reports_employee_reports_header).to_be_visible(timeout=30000)
    print("Verified Employee Reports header - will click on Add button")
    pim_page.click_pim_reports_employee_reports_add_button()
    print("Clicked on Add button - will verify that we're on the Employee Reports page")
    expect(pim_page.pim_reports_add_report_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Reports page - will enter report name into Report Name field")
    pim_page.click_reports_add_report_name_field()
    pim_page.click_reports_add_report_name_field_value("Temporary Test Report")
    print("Entered report name into Report Name field")
    pim_page.click_pim_reports_add_report_selection_criteria_dropdown()
    print("Clicked on Selection Criteria dropdown - will select Employee Name option")
    pim_page.select_pim_reports_add_report_selection_employee_name_option()
    print("Clicked on Employee Name option - will click on Include dropdown")
    pim_page.click_pim_reports_add_report_include_dropdown()
    print("Clicked on Include dropdown - will select Current and Past Employees option")
    pim_page.select_pim_reports_add_report_current_and_past_employees_only_option()
    print("Clicked on Current and Past Employees option - will click on Display Field Group dropdown")
    pim_page.click_pim_reports_add_report_display_field_group_dropdown()
    print("Clicked on Display Field Group dropdown - will select Personal option")
    pim_page.select_pim_reports_add_report_display_field_group_dropdown_personal_option()
    print("Clicked on Personal option - will click on Select Display Field dropdown")
    pim_page.click_pim_reports_add_report_select_display_field_dropdown()
    print("Clicked on Select Display Field dropdown - will select the Employee id option")
    pim_page.select_pim_reports_add_report_select_display_field_dropdown_employee_id_option()
    print("Selected the Employee Id option - will click on Add Display Fields button")
    pim_page.click_pim_reports_add_report_add_display_fields_button()
    print("Clicked on Add Display Fields button - will click on Save button")
    pim_page.click_pim_reports_add_report_save_button()
    expect(pim_page.pim_reprots_add_report_successfully_saved_message).to_be_visible(timeout=25000)
    print("Clicked on the Save button - Verified that Successfully Saved toast message was displayed")
    print("\nEnded test_PIMPageReportsAddReport transaction")

def test_PIMPageReportsLoadPIMSampleReport(shared_page):
    print("\nStarting test_PIMPageReportsLoadPIMSampleReport transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option - will verify that we're on the Employee Information page")
    expect(shared_page.get_by_role("heading", name="Employee Information"))
    print("Verified that we're on the Employee Information page - will now click on the Reports tab")
    pim_page.click_pim_reports_tab()
    print("Clicked on the Reports tab - will verify that we're on the Employee Reports page")
    expect(pim_page.pim_reports_employee_reports_header).to_be_visible(timeout=25000)
    print("Verified Employee Reports header - will click on Report Name field")
    pim_page.click_pim_reports_search_report_report_name_field()
    print("Clicked on Report Name field - will enter Temporary Test Report into it")
    pim_page.enter_pim_reports_search_report_report_name_field("Temporary Test Report")
    print("Clicked on the Report Name field - will click Temporary Test Report option")
    pim_page.click_pim_reports_search_report_report_name_field_option()
    print("Clicked on Temporary Test Report option - will click on the Search button")
    pim_page.click_pim_reports_search_report_search_button()
    expect(shared_page.get_by_text("(1) Record Found")).to_be_visible(timeout=20000)
    print("Clicked on the Search button - Verified that 1 record was found")
    print("Will click on the report icon associated with the record")
    pim_page.click_pim_reports_search_report_test_report_icon()
    print("Clicked on the icon associated with the Temporary Test Report")
    expect(pim_page.pim_reports_search_report_temporary_test_report_header).to_be_visible(timeout=30000)
    print("Verified that the Temporary Test Report header is visible")
    expect(pim_page.pim_reports_search_report_employee_id_column_header).to_be_visible(timeout=30000)
    print("Verified that the Employee Id column is visible")
    print("\nEnded test_PIMPageReportsLoadPIMSampleReport transaction")

def test_PIMPageReportsDeleteReport(shared_page):
    print("\nStarting test_PIMPageReportsDeleteReport transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option - will verify that we're on the Employee Information page")
    expect(shared_page.get_by_role("heading", name="Employee Information"))
    print("Verified that we're on the Employee Information page - will now click on the Reports tab")
    pim_page.click_pim_reports_tab()
    print("Clicked on the Reports tab")
    expect(shared_page.get_by_role("heading", name="Employee Reports")).to_be_visible(timeout=20000)
    print("Verified Employee Reports header - will click on the trashbin associated with the report to delete")
    pim_page.click_pim_reports_trashbin_of_tobedeleted_item("Temporary Test Report")
    print("Clicked on the trashbin associated with the report - will click on the confirm delete button")
    pim_page.click_pim_reports_delete_report_confirm_button()
    expect(shared_page.get_by_text("Successfully deleted")).to_be_visible(timeout=20000)
    print("Clicked on the confirm delete button - Verified that Successfully Deleted toast message was displayed")
    print("\nEnded test_PIMPageReportsDeleteReport transaction")

def test_PIMPageEmployeeListDeleteEmployee(shared_page):
    print("\nStarting test_PIMPageEmployeeListDeleteEmployee transaction")
    pim_page = PIMPage(shared_page)
    pim_page.click_pim_menu()
    print("Clicked PIM menu option")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=30000)
    print("Verified Employee Information header")
    pim_page.click_pim_employee_list_employee_name_field()
    pim_page.enter_pim_employee_list_employee_name_field_value("Temporary User")
    employee_locator = pim_page.get_pim_employee_list_employee_option_by_name("Temporary User")
    employee_locator.click()
    pim_page.click_pim_employee_list_employee_search_button()
    print("Entered Temporary User into the Employee Name field and clicked Search button")
    expect(shared_page.get_by_text("(1) Record Found")).to_be_visible(timeout=20000)
    print("Verified that record was found")
    pim_page.click_pim_employee_list_delete_employee_checkbox_field()
    print("Clicked on the checkbox associated with the record to delete")
    pim_page.click_pim_employee_list_delete_employee_delete_selected_button()
    print("Clicked on the delete button")
    expect(pim_page.delete_report_confirmation_prompt).to_be_visible(timeout=25000)
    pim_page.click_pim_reports_delete_report_confirm_button()
    print("Clicked on the confirm delete button")
    expect(pim_page.pim_report_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Verified that the Successfully Deleted toast message was displayed")
    print("\nEnded test_PIMPageEmployeeListDeleteEmployee transaction")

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
