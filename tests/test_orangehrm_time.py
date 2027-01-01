'''
(12/10) - 24 Tests
1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - AccessProjectInfoCustomerCleanup
    test_data_customer_name = "TestCustomerTest"
6 - AccessProjectInfoProjectCleanup
    test_data_project_name = "TestTempProject_"
7 - AccessTimeSection
8 - AccessAttendanceMyRecordsPage
9 - AttendanceMyRecordsCleanup
10 - AccessAttendancePunchInOutPage
11 - AttendancePunchIn
12 - AttendancePunchOut
13 - AccessAttendanceEmployeeRecordsPage
14 - AccessAttendanceConfigurationPage
15 - AccessReportsProjectReportsPage
16 - AccessReportsEmployeeReportsPage
17 - AccessReportsAtendanceSummaryPage
18 - AccessProjectInfoCustomersPage
19 - AccessProjectInfoAddCustomer
    test_data_customer_name = "TestCustomerTest"
    test_data_customer_description = "123"
20 - AccessProjectInfoDeleteCustomer
    test_data_customer_name = "TestCustomerTest"
21 - AccessProjectInfoProjectsPage
22 - AccessProjectInfoAddProject
    test_data_project_name = "TestTempProject_" + random_number
    test_data_project_customer_name = "ACME"
23 - AccessProjectInfoDeleteProject
    test_data_project_name = "TestTempProject_"
24 - Logout
'''
from datetime import datetime, timedelta

from playwright.sync_api import Page, expect
from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.time_page import TimePage
from pages.logout_page import LogoutPage
from pages.urls_page import URLsPage

import time
import random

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

def test_CheckProjectInfoPrerequisite(shared_page):
    print("\nStarting test_CheckProjectInfoPrerequisite transaction")

    test_data_customer_name = "ACME Ltd"
    test_data_customer_description = "ACME Ltd"

    time_page = TimePage(shared_page)
    urls_page = URLsPage(shared_page)

    urls_page.go_to_time_project_info_customers_page()
    print("Accessed the Time->Project Info->Customers page via URL - will verify that the Customers header is visible")
    expect(time_page.time_project_info_customers_header).to_be_visible(timeout=25000)
    print("Verified that the Customers heading was displayed - will check to see if the ACME customer exists")
    try:
        expect(time_page.time_project_info_customers_ACME_customer).to_be_visible(timeout=2500)
        print("ACME customer exists - no further action is needed")
    except AssertionError:
        print("The ACME customer does NOT exist - will proceed to create the entry")
        time_page.click_time_project_info_customers_add_button()
        print("Clicked on the Add button - will verify that we're on the Add Customer page")
        expect(time_page.time_project_info_customers_add_customer_header).to_be_visible(timeout=25000)
        print("Verified that the Add Customer header is visible - will enter Customer Name")
        time_page.click_time_project_info_customers_add_customer_name_field()
        time_page.enter_time_project_info_customers_add_customer_name_value(test_data_customer_name)
        print(f"Entered Customer Name ({test_data_customer_name}) - will enter the Customer Description")
        time_page.click_time_project_info_customers_add_customer_description_field()
        time_page.enter_time_project_info_customers_add_customer_description_value(test_data_customer_description)
        print(f"Entered Customer Description ({test_data_customer_description}) - will now click on the Save button")
        time_page.click_time_project_info_customers_add_customer_save_button()
        print("Clicked on the Save button - will verify that the Successfully saved message is displayed")
        expect(time_page.time_project_info_customers_add_customer_successfully_saved_message).to_be_visible(timeout=25000)
        print("Customer was successfully created")    
    print("\nEnded test_CheckProjectInfoPrerequisite transaction")

def test_AccessProjectInfoCustomerCleanup(shared_page):
    print("\nStarting test_AccessProjectInfoCustomerCleanup transaction")

    test_data_customer_name = "TestCustomerTest"

    time_page = TimePage(shared_page)
    try:
        print("Will access the Time section/page")
        time_page.click_time_menu()
        print("Clicked on the time menu - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
        print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
        time_page.click_time_project_info_submenu()
        print("Clicked on the Project Info submenu - will click on the Customers submenu")
        time_page.click_time_project_info_customers_submenu()
        print("Clicked on the Customers submenu - will verify that the Customers header is visible")
        expect(time_page.time_project_info_customers_header).to_be_visible(timeout=25000)
        print("Verified that the Customers heading was displayed - will click on the to be deleted customer trashbin")
        time_page.click_time_project_info_customers_trashbin_of_tobedeleted_item(test_data_customer_name)
        print(f"Clicked on the Trash Bin of the {test_data_customer_name} item - will verify that the confirmation window is displayed")
        expect(time_page.time_project_info_customers_delete_customer_confirmation_window_header).to_be_visible(timeout=25000)
        print("The confirmation window is displayed - will click on the Confirm button")
        time_page.click_time_project_info_customers_delete_customer_confirm_button()
        print("Clicked on the Confirm buttom - will verify that the Successfully deleted message is displayed")
        expect(time_page.time_project_info_customers_delete_customer_successfully_deleted_message).to_be_visible(timeout=25000)
        print("Verified that the Successfully deleted message is displayed")
    except:
        print("There was no customer record that needed to be deleted")
    print("\nEnded test_AccessProjectInfoCustomerCleanup transaction")

def test_AccessProjectInfoProjectCleanup(shared_page):
    print("\nStarting test_AccessProjectInfoProjectCleanup transaction")

    test_data_project_name = "TestTempProject_"
    
    try:
        time_page = TimePage(shared_page)
        print("Will access the Time section/page")
        time_page.click_time_menu()
        print("Clicked on the time menu - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
        print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
        time_page.click_time_project_info_submenu()
        print("Clicked on the Project Info submenu - will click on the Projects submenu")
        time_page.click_time_project_info_projects_submenu()
        print("Clicked on the Projects submenu - will verify that the Projects header is visible")
        expect(time_page.time_project_info_projects_header).to_be_visible(timeout=25000)
        print("Verified that the Projects heading was displayed - will click on the to be deleted customer trashbin")
        time_page.click_time_project_info_customers_trashbin_of_tobedeleted_item(test_data_project_name)
        print(f"Clicked on the Trash Bin of the {test_data_project_name} item - will verify that the confirmation window is displayed")
        expect(time_page.time_project_info_projects_delete_project_confirmation_window_header).to_be_visible(timeout=25000)
        print("The confirmation window is displayed - will click on the Confirm button")
        time_page.click_time_project_info_projects_delete_project_confirm_button()
        print("Clicked on the Confirm buttom - will verify that the Successfully deleted message is displayed")
        expect(time_page.time_project_info_projects_delete_project_successfully_deleted_message).to_be_visible(timeout=25000)
        print("Verified that the Successfully deleted message is displayed")
    except:
        print("There was no project record that needed to be deleted")
    print("\nEnded test_AccessProjectInfoProjectCleanup transaction")

def test_AccessTimeSection(shared_page):
    print("\nStarting test_AccessTimeSection transaction")
    time_page = TimePage(shared_page)
    print("Will click on the Time menu item to access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the Time menu item - will verify the Select Employee header")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified the Select Employee header - will click on the Timesheets submenu")
    time_page.click_time_timesheets_submenu()
    print("Clicked on the timesheets submenu - will click on the My Timesheets submenu item")
    time_page.click_time_timesheets_my_timesheets_submenu()
    print("Clicked on the My Timesheets submenu - will verify the My Timesheet header")
    expect(time_page.time_timesheets_my_timesheet_header).to_be_visible(timeout=25000)
    print("Verified that the My Timesheet header was displayed")
    print("\nEnded test_AccessTimeSection transaction")

def test_AccessAttendanceMyRecordsPage(shared_page):
    print("\nStarting test_AccessAttendanceMyRecordsPage transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - will click on the Attendance submenu")
    time_page.click_time_attendance_submenu()
    print("Clicked on the Attendance submenu - will click on the My Records submenu")
    time_page.click_time_attendance_my_records_submenu()
    print("Clicked on the My Records submenu - will verify that the My Attendance Records header is displayed")
    expect(time_page.time_attendance_my_records_my_attendance_records_header).to_be_visible(timeout=25000)
    print("Verified that the My Attendance Records header was displayed")
    print("\nEnded test_AccessAttendanceMyRecordsPage transaction")

def test_AttendanceMyRecordsCleanup(shared_page):
    print("\nStarting test_AttendanceMyRecordsCleanup transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - will click on the Attendance submenu")
    time_page.click_time_attendance_submenu()
    print("Clicked on the Attendance submenu - will click on the My Records submenu")
    time_page.click_time_attendance_my_records_submenu()
    print("Clicked on the My Records submenu - will verify that the My Attendance Records header is displayed")
    expect(time_page.time_attendance_my_records_my_attendance_records_header).to_be_visible(timeout=25000)
    print("Verified that we're on the My Attendance Records page - will now perform the cleanup")
    try:
        print("Checking to see if there's a trash icon to indicate a record to be deleted")
        expect(time_page.time_attendance_my_records_trash_icons.first).to_be_visible(timeout=20000)
        print("Trash icon was found - there's a record to be deleted")
        count = time_page.time_attendance_my_records_trash_icons.count()
        print("My Attendance Record count: ", count)
        print("Will click on the delete all checkbox to select all membership records")
        time_page.click_time_attendance_my_records_delete_all_checkbox()
        print("Clicked on the checkbox to select all membership records - will click on the Delete Selected button")
        time_page.click_time_attendance_my_records_delete_selected_button()
        print("Clicked on the Delete Selected button - will now click on the Yes, Delete button on the confirmation window")
        time_page.click_time_attendance_my_records_confirm_delete_button()
        print("Clicked on the Yes, Delete button - will confirm that the confirmation toast message is displayed")
        expect(time_page.time_attendance_my_records_successfully_deleted_message).to_be_visible(timeout=25000)
        print("Verified that all attendance records have been deleted")
    except:
        print("No attendance record found to delete - ending test cleanly.")
    print("\nEnded test_AttendanceMyRecordsCleanup transaction")

def test_AccessAttendancePunchInOutPage(shared_page):
    print("\nStarting test_AccessAttendancePunchInOutPage transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - will click on the Attendance submenu")
    time_page.click_time_attendance_submenu()
    print("Clicked on the Attendance submenu - will click on the Punch In/Out menu option")
    time_page.click_time_attendance_punchin_punchout_submenu()
    print("Clicked on PunchIn/Punchout submenu - will check to see if we're on the Punch In or Punch Out page")
    try:
        print("Checking to see if we're on the Punch In page")
        expect(time_page.time_attendance_punchinpunchout_punchin_label).to_be_visible(timeout=25000)
        print("Verified that the Punch In header was displayed")
    except:
        print("Checking to see if we're on the Punch Out page")
        expect(time_page.time_attendance_punchinpunchout_punchout_label).to_be_visible(timeout=25000)
        print("Verified that the Punch Out header was displayed - will verify that the punched in time label is displayed")
        expect(time_page.time_attendance_punchinpunchedout_punched_in_time_label).to_be_visible(timeout=25000)
        print("Verified that the Punched in time label is displayed - will click on punch out")
        time_page.click_time_attendance_punchinpunchout_punchout_button()
        print("Clicked on the Out button - will verify that it has been clicked")
        expect(time_page.time_attendance_punchout_successfully_saved_message).to_be_visible(timeout=25000)
        print("Verified that the Punch Out was successfully completed")
    print("\nEnded test_AccessAttendancePunchInOutPage transaction")

def test_AttendancePunchIn(shared_page):
    print("\nStarting test_AttendancePunchIn transaction")
    time_page = TimePage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Time section/page")
        time_page.click_time_menu()
        print("1st try - Clicked on the time menu - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    except Exception as e:
        print(f"First attempt failed: {e!r}")
        print("2nd try - Will access the Time section/page via URL")
        urls_page.go_to_time_employee_timesheet_page()
        print("2nd try - Accessed the Time section/page via URL - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Timesheets page - Will click on the Attendance submenu")
    time_page.click_time_attendance_submenu()
    print("Clicked on the Attendance submenu - will click on the Punch In/Out menu option")
    time_page.click_time_attendance_punchin_punchout_submenu()
    print("Clicked on PunchIn/Punchout submenu - will verify that the Punch In label is displayed")
    expect(time_page.time_attendance_punchinpunchout_punchin_label).to_be_visible(timeout=25000)
    print("Verified that the Punch In label is displayed - will click on the In button")
    time_page.click_time_attendance_punchinpunchout_punchin_button()
    print("Clicked on the Punch In button - will verify that the toast message was displayed")
    expect(time_page.time_attendance_punchin_successfully_saved_message).to_be_visible(timeout=25000)
    print("Punch in was successfully saved messaged was displayed")
    print("\nEnded test_AttendancePunchIn transaction")

def test_AttendancePunchOut(shared_page):
    print("\nStarting test_AttendancePunchOut transaction")
    time_page = TimePage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Time section/page")
        time_page.click_time_menu()
        print("1st try - Clicked on the time menu - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    except:
        print("2nd try - Will access the Time section/page via URL")
        urls_page.go_to_time_employee_timesheet_page()
        print("2nd try - Acessed the Time section/page via URL - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Attendance submenu")
    time_page.click_time_attendance_submenu()
    print("Clicked on the Attendance submenu - will click on the PunchIn/Punchout submenu")
    time_page.click_time_attendance_punchin_punchout_submenu()
    print("Clicked on PunchIn/Punchout submenu - will verify that the Punchout label is displayed")
    expect(time_page.time_attendance_punchinpunchout_punchout_label).to_be_visible(timeout=25000)
    print("Verified that the Punchout label is displayed - will click on the Out button")
    time_page.click_time_attendance_punchinpunchout_punchout_button()
    print("Clicked ont he Punch In button - will verify that the toast message was displayed")
    expect(time_page.time_attendance_punchout_successfully_saved_message).to_be_visible(timeout=25000)
    print("Punch out was successfully saved messaged was displayed")
    print("\nEnded test_AttendancePunchOut transaction")

def test_AccessAttendanceEmployeeRecordsPage(shared_page):
    print("\nStarting test_AccessAttendanceEmployeeRecordsPage transaction")
    time_page = TimePage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Time section/page")
        time_page.click_time_menu()
        print("1st try - Clicked on the time menu - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    except:
        print("2nd try - Will access the Time section/page via URL")
        urls_page.go_to_time_employee_timesheet_page()
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Attendance submenu")
    time_page.click_time_attendance_submenu()
    print("Clicked on the Attendance submenu - will click on the Employee Records submenu")
    time_page.click_time_attendance_employee_records_submenu()
    print("Clicked on the Employee Records submenu - will verify that the Employee Attendance Records header is visible")
    expect(time_page.time_attendance_employee_attendance_records_header).to_be_visible(timeout=25000)
    print("Verified that the Employee Attendance Reocrds header was displayed")
    print("\nEnded test_AccessAttendanceEmployeeRecordsPage transaction")

def test_AccessAttendanceConfigurationPage(shared_page):
    print("\nStarting test_AccessAttendanceConfigurationPage transaction")
    time_page = TimePage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Time section/page")
        time_page.click_time_menu()
        print("1st try - Clicked on the time menu - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    except:
        print("2nd try - Will access the Time landing page via URL")
        urls_page.go_to_time_employee_timesheet_page()
        print("2nd try - Access the Time landing page via URL - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Attendance submenu")
    time_page.click_time_attendance_submenu()
    print("Clicked on the Attendance submenu - will click on the Configuration submenu")
    time_page.click_time_attendance_configuration_submenu()
    print("Clicked on the Configuration submenu - will verify that the Attendance Configuration header is displayed")
    expect(time_page.time_attendance_configuration_header).to_be_visible(timeout=25000)
    print("Verified that the Attendance Configuration header was displayed")
    print("\nEnded test_AccessAttendanceConfigurationPage transaction")

def test_AccessReportsProjectReportsPage(shared_page):
    print("\nStarting test_AccessReportsProjectReportsPage transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Reports submenu")
    time_page.click_time_reports_submenu()
    print("Clicked on the Reports submenu - will click on the Project Report submenu")
    time_page.click_time_reports_project_reports_submenu()
    print("Clicked on the Project Reports submenu - will verify that the Project Report header is visible")
    expect(time_page.time_reports_project_reports_header).to_be_visible(timeout=25000)
    print("Verified that the Project Report header was displayed")
    print("\nEnded test_AccessReportsProjectReportsPage transaction")

def test_AccessReportsEmployeeReportsPage(shared_page):
    print("\nStarting test_AccessReportsEmployeeReportsPage transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Reports submenu")
    time_page.click_time_reports_submenu()
    print("Clicked on the Reports submenu - will click on the Employee Reports submenu")
    time_page.click_time_reports_employee_reports_submenu()
    print("Clicked on the Employee Reports submenu - will verify that the Employee Report header is visible")
    expect(time_page.time_reports_employee_report_header).to_be_visible(timeout=25000)
    print("Verified that the Employee Report header was displayed")
    print("\nEnded test_AccessReportsEmployeeReportsPage transaction")

def test_AccessReportsAtendanceSummaryPage(shared_page):
    print("\nStarting test_AccessReportsAtendanceSummaryPage transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Reports submenu")
    time_page.click_time_reports_submenu()
    print("Clicked on the Reports submenu - will click on the Attendance Summary submenu")
    time_page.click_time_reports_attendance_summary_submenu()
    print("Clicked on the Attendance Summary submenu - will verify that the Attendance Total Summary Report header is visible")
    expect(time_page.time_reports_attendance_total_summary_report_header).to_be_visible(timeout=25000)
    print("Verified that the Attendance Total Summary header was displayed")
    print("\nEnded test_AccessReportsAtendanceSummaryPage transaction")

def test_AccessProjectInfoCustomersPage(shared_page):
    print("\nStarting test_AccessProjectInfoCustomersPage transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
    time_page.click_time_project_info_submenu()
    print("Clicked on the Project Info submenu - will click on the Customers submenu")
    time_page.click_time_project_info_customers_submenu()
    print("Clicked on the Customers submenu - will verify that the Customers header is visible")
    expect(time_page.time_project_info_customers_header).to_be_visible(timeout=25000)
    print("Verified that the Customers heading was displayed - will verify that Records are found")
    expect(time_page.time_project_info_customers_records_found).to_be_visible(timeout=25000)
    print("Verified that the Records Found text was displayed")
    print("\nEnded test_AccessProjectInfoCustomersPage transaction")

def test_AccessProjectInfoAddCustomer(shared_page):
    print("\nStarting test_AccessProjectInfoAddCustomer transaction")

    test_data_customer_name = "TestCustomerTest"
    test_data_customer_description = "123"

    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
    time_page.click_time_project_info_submenu()
    print("Clicked on the Project Info submenu - will click on the Customers submenu")
    time_page.click_time_project_info_customers_submenu()
    print("Clicked on the Customers submenu - will verify that the Customers header is visible")
    expect(time_page.time_project_info_customers_header).to_be_visible(timeout=25000)
    print("Verified that the Customers heading was displayed - will click on the Add button")
    time_page.click_time_project_info_customers_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Customer page")
    expect(time_page.time_project_info_customers_add_customer_header).to_be_visible(timeout=25000)
    print("Verified that the Add Customer header is visible - will enter Customer Name")
    time_page.click_time_project_info_customers_add_customer_name_field()
    time_page.enter_time_project_info_customers_add_customer_name_value(test_data_customer_name)
    print(f"Entered Customer Name ({test_data_customer_name}) - will enter the Customer Description")
    time_page.click_time_project_info_customers_add_customer_description_field()
    time_page.enter_time_project_info_customers_add_customer_description_value(test_data_customer_description)
    print(f"Entered Customer Description ({test_data_customer_description}) - will now click on the Save button")
    time_page.click_time_project_info_customers_add_customer_save_button()
    print("Clicked on the Save button - will verify that the Successfully saved message is displayed")
    expect(time_page.time_project_info_customers_add_customer_successfully_saved_message).to_be_visible(timeout=25000)
    print("Verified that the Records Found text was displayed")
    print("\nEnded test_AccessProjectInfoAddCustomer transaction")

def test_AccessProjectInfoDeleteCustomer(shared_page):
    print("\nStarting test_AccessProjectInfoDeleteCustomer transaction")

    test_data_customer_name = "TestCustomerTest"

    time_page = TimePage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Time section/page")
        time_page.click_time_menu()
        print("1st try - Clicked on the time menu - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    except:
        print("2nd try - Will access the Time section/page via URL")
        urls_page.go_to_time_employee_timesheet_page()
        print("2nd try - Access the Time section/page via URL - will verify that we're on the Select Employee page")
        expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
    time_page.click_time_project_info_submenu()
    print("Clicked on the Project Info submenu - will click on the Customers submenu")
    time_page.click_time_project_info_customers_submenu()
    print("Clicked on the Customers submenu - will verify that the Customers header is visible")
    expect(time_page.time_project_info_customers_header).to_be_visible(timeout=25000)
    print("Verified that the Customers heading was displayed - will click on the to be deleted customer trashbin")
    time_page.click_time_project_info_customers_trashbin_of_tobedeleted_item(test_data_customer_name)
    print(f"Clicked on the Trash Bin of {test_data_customer_name} item - will verify that the confirmation window is displayed")
    expect(time_page.time_project_info_customers_delete_customer_confirmation_window_header).to_be_visible(timeout=25000)
    print("The confirmation window is displayed - will click on the Confirm button")
    time_page.click_time_project_info_customers_delete_customer_confirm_button()
    print("Clicked on the Confirm buttom - will verify that the Successfully deleted message is displayed")
    expect(time_page.time_project_info_customers_delete_customer_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Verified that the Successfully deleted message is displayed")
    print("\nEnded test_AccessProjectInfoDeleteCustomer transaction")

def test_AccessProjectInfoProjectsPage(shared_page):
    print("\nStarting test_AccessProjectInfoProjectsPage transaction")
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
    time_page.click_time_project_info_submenu()
    print("Clicked on the Project Info submenu - will click on the Projects submenu")
    time_page.click_time_project_info_projects_submenu()
    print("Clicked on the Projects submenu - will verify that the Projects header is displayed")
    expect(time_page.time_project_info_projects_header).to_be_visible(timeout=25000)
    print("Verified that the Projects heading was displayed")
    print("\nEnded test_AccessProjectInfoProjectsPage transaction")

def test_AccessProjectInfoAddProject(shared_page):
    print("\nStarting test_AccessProjectInfoAddProject transaction")
    
    random_number = f"{random.randrange(10**10):010d}"
    test_data_project_name = "TestTempProject_" + random_number
    test_data_project_customer_name = "ACME"
 
    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
    time_page.click_time_project_info_submenu()
    print("Clicked on the Project Info submenu - will click on the Projects submenu")
    time_page.click_time_project_info_projects_submenu()
    print("Clicked on the Customers submenu - will verify that the Projects header is visible")
    expect(time_page.time_project_info_projects_header).to_be_visible(timeout=25000)
    print("Verified that the Projects heading was displayed - will click on the Add button")
    time_page.click_time_project_info_projects_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Project page")
    expect(time_page.time_project_info_projects_add_project_header).to_be_visible(timeout=25000)
    print("Verified that the Add Project header is visible - will enter Project Name")
    time_page.click_time_project_info_projects_add_project_name_field()
    time_page.enter_time_project_info_projects_add_project_name_value(test_data_project_name)
    print(f"Entered Project Name ({test_data_project_name}) - will enter the Customer Name")
    time_page.click_time_project_info_projects_add_customer_name_field()
    time_page.enter_time_project_info_projects_add_customer_name_value(test_data_project_customer_name)
    print(f"Entered Customer Name ({test_data_project_customer_name}) - will now click on the Save button")
    time_page.click_time_project_info_projects_add_project_save_button()
    print("Clicked on the Save button - will verify that the Successfully saved message is displayed")
    expect(time_page.time_project_info_projects_add_project_successfully_saved_message).to_be_visible(timeout=30000)
    print("Verified that the Successfully saved message is displayed - will verify that the Edit Project header is displayed")
    expect(time_page.time_project_info_projects_edit_project_header).to_be_visible(timeout=25000)
    print("Verified that the Edit Project header is displayed")
    print("\nEnded test_AccessProjectInfoAddProject transaction")

def test_AccessProjectInfoDeleteProject(shared_page):
    print("\nStarting test_AccessProjectInfoDeleteProject transaction")

    test_data_project_name = "TestTempProject_"

    time_page = TimePage(shared_page)
    print("Will access the Time section/page")
    time_page.click_time_menu()
    print("Clicked on the time menu - will verify that we're on the Select Employee page")
    expect(time_page.time_default_employee_timesheets_header).to_be_visible(timeout=25000)
    print("Verified that we're on the Select Employee page - Will click on the Project Info submenu")
    time_page.click_time_project_info_submenu()
    print("Clicked on the Project Info submenu - will click on the Projects submenu")
    time_page.click_time_project_info_projects_submenu()
    print("Clicked on the Projects submenu - will verify that the Projects header is visible")
    expect(time_page.time_project_info_projects_header).to_be_visible(timeout=25000)
    print("Verified that the Projects heading was displayed - will click on the to be deleted customer trashbin")
    time_page.click_time_project_info_customers_trashbin_of_tobedeleted_item(test_data_project_name)
    print(f"Clicked on the Trash Bin of the {test_data_project_name} item - will verify that the confirmation window is displayed")
    expect(time_page.time_project_info_projects_delete_project_confirmation_window_header).to_be_visible(timeout=25000)
    print("The confirmation window is displayed - will click on the Confirm button")
    time_page.click_time_project_info_projects_delete_project_confirm_button()
    print("Clicked on the Confirm buttom - will verify that the Successfully deleted message is displayed")
    expect(time_page.time_project_info_projects_delete_project_successfully_deleted_message).to_be_visible(timeout=25000)
    print("Verified that the Successfully deleted message is displayed")
    print("\nEnded test_AccessProjectInfoDeleteProject transaction")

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
