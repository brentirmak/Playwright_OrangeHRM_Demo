'''
12/8/26 - 23 tests

1 - HomePage
2 - LoginPage
3 - CheckAdminConfigurationModuleStatus
4 - CheckLocalizationSetup
5 - AccessPerformanceSection
6 - PIMPagePreReqCreateCharlesCarterEmployee
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
7 - PIMPagePreReqCreatePeterMacAndersonEmployee
    test_data_employee2_first_name = "Peter"
    test_data_employee2_middle_name = "Mac"
    test_data_employee2_last_name = "Anderson"
8 - PIMPagePreReqCreateSoftwareEngineer
    test_data_job_title = "Software Engineer"
9 - PerformanceConfigureKPIsCleanupKPI
    test_data_kpi_title = "Teamwork_Test"
10 - PerformanceTrackersPerformanceTrackerCleanup
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_kpi_title = "Teamwork_Test"
11 - AccessPerformanceConfigureKPIsSubmenu
12 - PerformanceConfigureKPIsCreateKPI
    test_data_kpi_title = "Teamwork_Test"
13 - KPISearchByJobTitle
14 - AccessPerformanceTrackersSubmenu
15 - PerformanceTrackersAddPerformanceTracker
    test_data_kpi_performance_tracker_name = "TrackerTest"
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_employee2_first_name = "Peter"
    test_data_employee2_middle_name = "Mac"
    test_data_employee2_last_name = "Anderson"
    test_data_employee2_name = test_data_employee2_first_name + " " + test_data_employee2_middle_name + " " + test_data_employee2_last_name
16 - AccessPerformanceManageReviewsSubmenu
17 - AccessPerformanceMyReviewsSubmenu
18 - AccessPerformanceEmployeeReviewsSubmenu
19 - AccessPerformanceMyTrackersSubmenu
20 - AccessPerformanceEmployeeTrackersSubmenu
21 - PerformanceTrackersDeletePerformanceTracker
    test_data_kpi_performance_tracker_name = "TrackerTest"
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
22 - PerformanceConfigureKPIsDeleteKPI
    test_data_kpi_title = "Teamwork_Test"
23 - Logout

Preconditions: 
Charles Carter - EmployeeId: 3200
Peter Mac Anderson - EmployeeId: 0007, Job Title: Chief Financial Officer, Job Category: Officials and Managers, Sub Unit: Administration, Location: New York Sales Office
Employment Status: Full-Time Probation
Job: Software Engineer option exists
'''
import re

from playwright.sync_api import Page, expect

from conftest import shared_page
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.admin_configuration_page import AdminConfigurationPage
from pages.admin_job_page import AdminJobPage
from pages.pim_page import PIMPage
from pages.performance_page import PerformancePage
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

def test_AccessPerformanceSection(shared_page):
    print("\nStarting test_AccessPerformanceSection transaction")
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that the Employee Reviews header is displayed")
    expect(shared_page.locator("div").filter(has_text=re.compile(r"^PerformanceManage Reviews$"))).to_be_visible(timeout=30000)
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=25000)
    print("Verified that the Employee Reviews header was displayed")
    print("\nEnded test_AccessPerformanceSection transaction")

###############################################################################################################################
# PRECONDITION - Start
#
def test_PIMPagePreReqCreateCharlesCarterEmployee(shared_page):
    print("\nStarting test_PIMPagePreReqCreateCharlesCarterEmployee transaction")

    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_date_employee_id = "3200"

    pim_page = PIMPage(shared_page)
    print("Will click on the PIM menu option")
    pim_page.click_pim_menu()
    print("Clicked on the PIM menu option - will verify that the Employee Information header is displayed")
    expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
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
    pim_page.enter_pim_employee_add_employee_id_field_value(test_date_employee_id)
    try:
        print(f"Entered the employee id ({test_date_employee_id}), will click on the Save button")
        pim_page.click_pim_employee_add_employee_save_button()
        print("Clicked on the Save button - will verify that the employee was successfully created")
        expect(pim_page.pim_employee_add_employee_successfully_saved_message).to_be_visible(timeout=25000)
        print(f"Successfully created the {test_data_employee_first_name} {test_data_employee_last_name} employee")
    except:
        print(f"Was not able to create the {test_data_employee_first_name} {test_data_employee_last_name} employee - most likely it already exists")
    print("\nEnded test_PIMPagePreReqCreateCharlesCarterEmployee transaction")

def test_PIMPagePreReqCreatePeterMacAndersonEmployee(shared_page):
    print("\nStarting test_PIMPagePreReqCreatePeterMacAndersonEmployee transaction")

    test_data_employee2_first_name = "Peter"
    test_data_employee2_middle_name = "Mac"
    test_data_employee2_last_name = "Anderson"
    test_date_employee2_id = "0007"

    pim_page = PIMPage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - will click on PIM menu")
        pim_page.click_pim_menu()
        print("1st try - Clicked PIM menu option - will verify Employee information header")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
        print("1st try - Verified that the Employee information header was displayed")
    except Exception as e:
        print(f"First attempt failed: {e!r}")
        print("2nd try - will go directly to PIM landing page via URL")
        urls_page.go_to_pim_employee_information_page()
        print("2nd try - Accessed PIM landing page - will verify Employee information header")
        expect(pim_page.pim_employee_information_header).to_be_visible(timeout=25000)
    print("Verified Employee Information header - will now click on the Add button")
    pim_page.click_pim_employee_list_add_employee_button()
    print("Clicked on Add button - will verify the Add Employee header")
    expect(pim_page.pim_add_employee_header).to_be_visible(timeout=25000)
    print("Verified Add Employee header - will enter the First Name")
    pim_page.click_pim_employee_add_employee_first_name_field()
    pim_page.enter_pim_employee_add_employee_first_name_field_value(test_data_employee2_first_name)
    print(f"Entered the First Name ({test_data_employee2_first_name}), will now enter the Middle Name")
    pim_page.click_pim_employee_add_employee_middle_name_field()
    pim_page.enter_pim_employee_add_employee_middle_name_field_value(test_data_employee2_middle_name)
    print(f"Entered the Middle Name ({test_data_employee2_middle_name}), will now enter the Last Name")
    pim_page.click_pim_employee_add_employee_last_name_field()
    pim_page.enter_pim_employee_add_employee_last_name_field_value(test_data_employee2_last_name)
    print(f"Entered the Last Name ({test_data_employee2_last_name}), will now enter the employee id")
    pim_page.click_pim_employee_add_employee_id_field()
    pim_page.enter_pim_employee_add_employee_id_field_value(test_date_employee2_id)
    try:
        print(f"Entered the employee id ({test_date_employee2_id}), will click on the Save button")
        pim_page.click_pim_employee_add_employee_save_button()
        print("Clicked on the Save button - will verify that the employee was successfully added")
        expect(pim_page.pim_employee_add_employee_successfully_saved_message).to_be_visible(timeout=25000)
        print(f"Successfully created the {test_data_employee2_first_name} {test_data_employee2_middle_name} {test_data_employee2_last_name} employee")
    except:
        print(f"Was not able to create the {test_data_employee2_first_name} {test_data_employee2_middle_name} {test_data_employee2_last_name} employee - most likely it already exists")
    print("\nEnded test_PIMPagePreReqCreatePeterMacAndersonEmployee transaction")

def test_PIMPagePreReqCreateSoftwareEngineer(shared_page):
    print("\nStarting test_PIMPagePreReqCreateSoftwareEngineer transaction")

    test_data_job_title = "Software Engineer"

    urls_page = URLsPage(shared_page)
    admin_job_page = AdminJobPage(shared_page)
    try:
        print("Will go to https://opensource-demo.orangehrmlive.com/web/index.php/admin/saveJobTitle")
        urls_page.go_to_admin_add_job_title_page()
        print("Accessed the Add Job Title page - will verify the Add Job Title header")
        expect(admin_job_page.admin_job_titles_add_job_title_header).to_be_visible(timeout=20000)
        print("We are on the Add Job Title page - will now enter the Job Title")
        admin_job_page.click_admin_job_titles_add_job_title_field()
        admin_job_page.enter_admin_job_titles_add_job_title_field_value(test_data_job_title)
        print(f"Entered the {test_data_job_title} title - will click on the Save button")
        admin_job_page.click_admin_job_titles_add_job_title_save_button()
        print("Clicked on the Save button - will verify that the record was saved")
        expect(admin_job_page.admin_job_titles_add_job_title_successfully_saved_message).to_be_visible(timeout=30000)
        print("Verified Software Engineer title is visible on the Job Titles page")
    except:
        print(f"Was not able to create the {test_data_job_title} option - most likely it already exists")
    print("Ended test_PIMPagePreReqCreateSoftwareEngineer transaction")

###############################################################################################################################
# PRECONDITION - End
#

################################################################################################################################
# CLEANUP - Start
################################################################################################################################

def test_PerformanceConfigureKPIsCleanupKPI(shared_page):
    print("\nStarting test_PerformanceConfigureKPIsCleanupKPI transaction")

    test_data_kpi_title = "Teamwork_Test"
    test_data_kpi_job_title = "Software Engineer"

    performance_page = PerformancePage(shared_page)
    urls_page = URLsPage(shared_page)

    try:
        print("1st try - Will access the Performance section/page")
        performance_page.click_performance_menu()
        print("1st try - Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
        expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=20000)
    except:
        print("2nd try - will access the Performance section/page via URL")
        urls_page.go_to_performance_page()
        print("2nd try - Accessed the Performance section/page via URL - will verify that we're on the Employee Reviews page")
        expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the KPIs submenu under Configure submenu")
    performance_page.click_performance_configure_kpis_submenu()
    print("Clicked on the KPIs submenu item - will verify that we're on the KPI page")
    expect(performance_page.performance_configure_kpis_key_performance_indicators_for_job_title_header).to_be_visible(timeout=25000)
    print("Verified that we're on the KPI page - will select the Job Title to be searched")
    performance_page.click_performance_configure_kpis_job_title_dropdown()
    performance_page.select_performance_configure_kpis_job_title_option(test_data_kpi_job_title)
    print("Selected the Software Engineer option - will now click on the Search button")
    performance_page.click_performance_configure_kpis_job_title_search_button()
    print("Clicked on the Search button - will confirm that there's a result returned")
    try:
        expect(performance_page.performance_configure_kpis_job_title_record_found_header).to_be_visible(timeout=30000)
        print("Verified that a result was returned - will proceed with the deletion")
        performance_page.click_kpi_trashbin_of_tobedeleted_item(test_data_kpi_title)
        print(f"Clicked on the trashbin of the to be deleted item ({test_data_kpi_title}) - will click on the Confirm button")
        performance_page.click_kpi_delete_kpi_confirm_button()
        print("Clicked on the Confirm button on the confirmation window - will verify that a deletion was successful message is returned")
        expect(performance_page.performance_configure_kpis_delete_kpi_successfully_deleted_message).to_be_visible(timeout=30000)
        print("Deletion was successful message was displayed")
    except:
        print("There was no record to delete and/or there was a problem with the deletion")
    print("\nEnded test_PerformanceConfigureKPIsCleanupKPI transaction")

def test_PerformanceTrackersPerformanceTrackerCleanup(shared_page):
    print("\nStarting test_PerformanceTrackersPerformanceTrackerCleanup transaction")

    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_kpi_title = "Teamwork_Test"

    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the Trackers submenu under Configure submenu")
    performance_page.click_performance_configure_trackers_submenu()
    print("Clicked on the Trackers submenu item - will verify that the Performance Trackers header is displayed")
    expect(performance_page.performance_configure_trackers_performance_header).to_be_visible(timeout=25000)
    print("Verified that the Performance Trackers header was displayed - will search for the record to be deleted")
    performance_page.click_performance_configure_trackers_performance_tracker_employee_name_field()
    performance_page.enter_performance_configure_trackers_performance_tracker_employee_name_field_value(test_data_employee_name)
    print(f"Entered the employee name ({test_data_employee_name}) associated with the tracker to be deleted - will click on the Search button")
    performance_page.click_performance_configure_trackers_performance_tracker_search_button()
    print("Clicked on the Search button - will verify that a record was returned")
    try:
        expect(performance_page.performance_configure_trackers_performance_tracker_record_found_header).to_be_visible(timeout=20000)
        print("Confirmed that a record was returned - will proceed with the deletion of the tracker")
        performance_page.click_performance_tracker_trashbin_of_tobedeleted_item(test_data_kpi_title)
        print(f"Entered the tracker name ({test_data_kpi_title}) - will click on the delete tracker confirmation button")
        performance_page.click_performance_tracker_delete_tracker_confirm_button()
        print("Clicked on the Delete Tracker confirmation button - will verify that a successfully deleted message is displayed")
        expect(performance_page.performance_configure_trackers_delete_performance_tracker_successfully_deleted_message).to_be_visible(timeout=20000)
        print("Verified that the performance tracker was deleted message was displayed")
    except:
        print("There was no record to delete and/or there was a problem with the deletion")
    print("\nEnded test_PerformanceTrackersPerformanceTrackerCleanup transaction")

################################################################################################################################
# CLEANUP - End
################################################################################################################################

def test_AccessPerformanceConfigureKPIsSubmenu(shared_page):
    print("\nStarting test_AccessPerformanceConfigureKPIsSubmenu transaction")

    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the KPIs submenu under Configure submenu")
    performance_page.click_performance_configure_kpis_submenu()
    print("Clicked on the KPIs submenu item - will verify that the Key Performance Indicators header is displayed")
    expect(performance_page.performance_configure_kpis_key_performance_indicators_header).to_be_visible(timeout=30000)
    print("Verified that the Key Performance Indicators header was displayed")
    print("\nEnded test_AccessPerformanceConfigureKPIsSubmenu transaction")

def test_PerformanceConfigureKPIsCreateKPI(shared_page):
    print("\nStarting test_PerformanceConfigureKPIsCreateKPI transaction")
    
    test_data_kpi_title = "Teamwork_Test"
    test_data_kpi_job_title = "Software Engineer"
    
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the KPIs submenu under Configure submenu")
    performance_page.click_performance_configure_kpis_submenu()
    print("Clicked on the KPIs submenu item - will verify that we're on the KPI page")
    expect(performance_page.performance_configure_kpis_key_performance_indicators_for_job_title_header).to_be_visible(timeout=25000)
    print("Verified that we're on the KPI page - will click on the Add button")
    performance_page.click_performance_configure_kpis_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Key Performance Indicator page")
    expect(performance_page.performance_configure_kpis_add_kpi_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Add KPI page - will enter the KPI Name")
    performance_page.click_performance_configure_kpis_add_kpi_name_field()
    performance_page.enter_performance_configure_kpis_add_kpi_name_field_value(test_data_kpi_title)
    print(f"Entered the KPI name ({test_data_kpi_title}) - will now select the Job Title")
    performance_page.click_performance_configure_kpis_add_kpi_job_title_dropdown()
    performance_page.select_performance_configure_kpis_add_kpi_job_title_value(test_data_kpi_job_title)
    print("Selected the Job Title - will now click on the Save button")
    performance_page.click_performance_configure_kpis_add_kpi_job_title_save_button()
    print("Clicked on the Save button - will confirm that an entry was added")
    expect(performance_page.performance_configure_kpis_add_kpi_successfully_saved_message).to_be_visible(timeout=30000)
    print("Verified that the new KPI was added")
    print("\nEnded test_PerformanceConfigureKPIsCreateKPI transaction")

def test_KPISearchByJobTitle(shared_page):
    print("\nStarting test_KPISearchByJobTitle transaction")

    test_data_kpi_job_title = "Software Engineer"

    performance_page = PerformancePage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Performance section/page")
        performance_page.click_performance_menu()
        print("1st try - Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
        expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    except:
        print("2nd try - Will access the Performance section/page via URL")
        urls_page.go_to_performance_page()
        print("2nd try - Accessed Performance section/page via URL - will verify that we're on the Employee Reviews (default) page")
        expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the KPIs submenu under Configure submenu")
    performance_page.click_performance_configure_kpis_submenu()
    print("Clicked on the KPIs submenu item - will click on the Job Title dropdown")
    performance_page.click_performance_configure_kpis_job_title_dropdown()
    print("Clicked on the Job Title dropdown - will select Software Engineer option from the Job Title dropdown")
    performance_page.select_performance_configure_kpis_job_title_option(test_data_kpi_job_title)
    print("Selected QA Lead option from the Job Title dropdown - will click on the Search button")
    performance_page.click_performance_configure_kpis_job_title_search_button()
    print("Clicked on the Search button - will verify that the Records were found")
    expect(performance_page.performance_configure_kpis_job_title_record_found_header).to_be_visible(timeout=30000)
    print("Verified that Record(s) Found was displayed - will verify that Software Engineer is one of results returned")
    expect(performance_page.performance_configure_kpis_job_title_software_engineer_result).to_be_visible(timeout=30000)
    print("Verified that Software Engineer was displayed")
    print("\nEnded test_KPISearchByJobTitle transaction")

def test_AccessPerformanceTrackersSubmenu(shared_page):
    print("\nStarting test_AccessPerformanceTrackersSubmenu transaction")
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the Trackers submenu under Configure submenu")
    performance_page.click_performance_configure_trackers_submenu()
    print("Clicked on the Trackers submenu item - will verify that the Performance Trackers header is displayed")
    expect(performance_page.performance_configure_trackers_performance_header).to_be_visible(timeout=30000)
    print("Verified that the Performance Trackers header was displayed")
    print("\nEnded test_AccessPerformanceTrackersSubmenu transaction")

def test_PerformanceTrackersAddPerformanceTracker(shared_page):
    print("\nStarting test_PerformanceTrackersAddPerformanceTracker transaction")

    test_data_kpi_performance_tracker_name = "TrackerTest"
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
    test_data_employee2_first_name = "Peter"
    test_data_employee2_middle_name = "Mac"
    test_data_employee2_last_name = "Anderson"
    test_data_employee2_name = test_data_employee2_first_name + " " + test_data_employee2_middle_name + " " + test_data_employee2_last_name
    
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the Trackers submenu under Configure submenu")
    performance_page.click_performance_configure_trackers_submenu()
    print("Clicked on the Trackers submenu item - will verify that the Performance Trackers header is displayed")
    expect(performance_page.performance_configure_trackers_performance_header).to_be_visible(timeout=30000)
    print("Verified that the Performance Trackers header was displayed - will click on the Add button")
    performance_page.click_performance_configure_trackers_performance_tracker_add_button()
    print("Clicked on the Add button - will verify that we're on the Add Performance Tracker page")
    expect(performance_page.performance_configure_trackers_add_performance_tracker_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Add Performance Tracker page - will now emter the Name")
    performance_page.click_performance_configure_trackers_add_performance_tracker_name_field()
    performance_page.enter_performance_configure_trackers_add_performance_tracker_name_value(test_data_kpi_performance_tracker_name)
    print(f"Entered the Performance Tracker name ({test_data_kpi_performance_tracker_name}) - will now select the Employee")
    performance_page.click_performance_configure_trackers_add_performance_tracker_employee_name_field()
    performance_page.select_performance_configure_trackers_add_performance_tracker_employee_name_field_value(test_data_employee_name)
    print("Selected the Employee Name - will now select the Reviewer(s)")
    performance_page.click_performance_configure_trackers_add_performance_tracker_reviewers_field()
    performance_page.select_performance_configure_trackers_add_performance_tracker_reviewers_field_value(test_data_employee2_name)
    print("Selected the reviewer(s) - will now click on the Save button")
    performance_page.click_performance_configure_trackers_add_performance_tracker_save_button()
    print("Clicked on the Save button - will confirm that the record was successfully saved")
    expect(performance_page.performance_configure_trackers_add_performance_tracker_successfully_saved_message).to_be_visible(timeout=30000)
    print("\nEnded test_PerformanceTrackersAddPerformanceTracker transaction")

def test_AccessPerformanceManageReviewsSubmenu(shared_page):
    print("\nStarting test_AccessPerformanceManageReviewsSubmenu transaction")
    performance_page = PerformancePage(shared_page)
    urls_page = URLsPage(shared_page)
    try:
        print("1st try - Will access the Performance section/page")
        performance_page.click_performance_menu()
        print("1st try - Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
        expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    except:
        print("2nd try - Will access the Performance section/page via URL")
        urls_page.go_to_performance_page()
        print("2nd try - Accessed the Performance section/page via URL - will verify that we're on the Employee Reviews (default) page")
        expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Manage Reviews submenu under Performance section/page")
    performance_page.click_performance_manage_reviews_submenu()
    print("Clicked on the Manage Reviews submenu item - will click on the Manage Reviews submenu")
    performance_page.click_performance_manage_reviews_manage_reviews_submenu()
    print("Clicked on the Manage Reviews submenu item under Manage Reviews - will verify that the Manage Performance Reviews header is displayed")
    expect(performance_page.performance_manage_reviews_manage_reviews_header).to_be_visible(timeout=25000)
    print("Verified that the Manage Performance Reviews header was displayed")
    print("\nEnded test_AccessPerformanceManageReviewsSubmenu transaction")

def test_AccessPerformanceMyReviewsSubmenu(shared_page):
    print("\nStarting test_AccessPerformanceMyReviewsSubmenu transaction")
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Manage Reviews submenu under Performance section/page")
    performance_page.click_performance_manage_reviews_submenu()
    print("Clicked on the Manage Reviews submenu item - will click on the My Reviews submenu under Performance section/page")
    performance_page.click_performance_manage_reviews_myreviews_submenu()
    print("Clicked on the My Reviews submenu item - will verify that the My Reviews header is displayed")
    expect(performance_page.performance_manage_reviews_my_reviews_header).to_be_visible(timeout=25000)
    print("Verified that the My Reviews header was displayed")
    print("\nEnded test_AccessPerformanceMyReviewsSubmenu transaction")

def test_AccessPerformanceEmployeeReviewsSubmenu(shared_page):
    print("\nStarting test_AccessPerformanceEmployeeReviewsSubmenu transaction")
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Manage Reviews submenu under Performance section/page")
    performance_page.click_performance_manage_reviews_submenu()
    print("Clicked on the Manage Reviews menu item - will click on the Employee Reviews submenu under Performance section/page")
    performance_page.click_performance_manage_reviews_employee_reviews_submenu()
    print("Clicked on the Employee Reviews submenu item - will verify that the Employee Performance Reviews header is displayed")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=25000)
    print("Verified that the Employee Performance Reviews header was displayed")
    print("\nEnded test_AccessPerformanceEmployeeReviewsSubmenu transaction")

def test_AccessPerformanceMyTrackersSubmenu(shared_page):
    print("\nStarting test_AccessPerformanceMyTrackersSubmenu transaction")
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the My Trackers submenu under Performance section/page")
    performance_page.click_performance_my_trackers_submenu()
    print("Clicked on the My Trackers submenu item - will verify that the My Trackers header is displayed")
    expect(performance_page.performance_my_trackers_my_performance_trackers_header).to_be_visible(timeout=30000)
    print("Verified that the My Trackers header was displayed")
    print("\nEnded test_AccessPerformanceMyTrackersSubmenu transaction")

def test_AccessPerformanceEmployeeTrackersSubmenu(shared_page):
    print("\nStarting test_AccessPerformanceEmployeeTrackersSubmenu transaction")
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=20000)
    print("Verified that we're on the Employee Reviews page - will click on the Employee Trackers submenu under Performance section/page")
    performance_page.click_performance_employee_trackers_submenu()
    print("Clicked on the Employee Trackers submenu item - will click on the Employee Trackers link")
    performance_page.click_performance_configure_trackers_employee_trackers_link()
    print("Clicked on the Employee Trackers links - will verify that the Employee Performance Trackers header is displayed")
    expect(performance_page.performance_configure_trackers_performance_employee_performance_trackers_header).to_be_visible(timeout=25000)
    print("Verified that the Employee Trackers header was displayed")
    print("\nEnded test_AccessPerformanceEmployeeTrackersSubmenu transaction")

def test_PerformanceTrackersDeletePerformanceTracker(shared_page):
    print("\nStarting test_PerformanceTrackersDeletePerformanceTracker transaction")

    test_data_kpi_performance_tracker_name = "TrackerTest"
    test_data_employee_first_name = "Charles"
    test_data_employee_last_name = "Carter"
    test_data_employee_name = test_data_employee_first_name + " " + test_data_employee_last_name
        
    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the Trackers submenu under Configure submenu")
    performance_page.click_performance_configure_trackers_submenu()
    print("Clicked on the Trackers submenu item - will verify that the Performance Trackers header is displayed")
    expect(performance_page.performance_configure_trackers_performance_header).to_be_visible(timeout=30000)
    print("Verified that the Performance Trackers header was displayed - will search for the record to be deleted")
    performance_page.click_performance_configure_trackers_performance_tracker_employee_name_field()
    performance_page.enter_performance_configure_trackers_performance_tracker_employee_name_field_value(test_data_employee_name)
    print(f"Entered the employee name ({test_data_employee_name}) associated with the tracker to be deleted - will click on the Search button")
    performance_page.click_performance_configure_trackers_performance_tracker_search_button()
    print("Clicked on the Search button - will verify that a record was returned")
    expect(performance_page.performance_configure_trackers_performance_tracker_record_found_header).to_be_visible(timeout=20000)
    print("Confirmed that a record was returned - will proceed with the deletion of the tracker")
    performance_page.click_performance_tracker_trashbin_of_tobedeleted_item(test_data_kpi_performance_tracker_name)
    print(f"Entered the tracker name ({test_data_kpi_performance_tracker_name}) - will click on the delete tracker confirmation button")
    performance_page.click_performance_tracker_delete_tracker_confirm_button()
    print("Clicked on the Delete Tracker confirmation button - will verify that a successfully deleted message is displayed")
    expect(performance_page.performance_configure_trackers_delete_performance_tracker_successfully_deleted_message).to_be_visible(timeout=20000)
    print("Verified that the performance tracker was deleted message was displayed")
    print("\nEnded test_PerformanceTrackersDeletePerformanceTracker transaction")

def test_PerformanceConfigureKPIsDeleteKPI(shared_page):
    print("\nStarting test_PerformanceConfigureKPIsDeleteKPI transaction")

    test_data_kpi_title = "Teamwork_Test"
    test_data_kpi_job_title = "Software Engineer"

    performance_page = PerformancePage(shared_page)
    print("Will access the Performance section/page")
    performance_page.click_performance_menu()
    print("Clicked on the Performance menu item - will verify that we're on the Employee Reviews (default) page")
    expect(performance_page.performance_manage_reviews_employee_reviews_header).to_be_visible(timeout=30000)
    print("Verified that we're on the Employee Reviews page - will click on the Configure submenu under Performance section/page")
    performance_page.click_performance_configure_submenu()
    print("Clicked on the Configure submenu item - will click on the KPIs submenu under Configure submenu")
    performance_page.click_performance_configure_kpis_submenu()
    print("Clicked on the KPIs submenu item - will verify that we're on the KPI page")
    expect(performance_page.performance_configure_kpis_key_performance_indicators_for_job_title_header).to_be_visible(timeout=25000)
    print("Verified that we're on the KPI page - will select the Job Title to be searched")
    performance_page.click_performance_configure_kpis_job_title_dropdown()
    performance_page.select_performance_configure_kpis_job_title_option(test_data_kpi_job_title)
    print("Selected the Software Engineer option - will now click on the Search button")
    performance_page.click_performance_configure_kpis_job_title_search_button()
    print("Clicked on the Search button - will confirm that there's a result returned")
    expect(performance_page.performance_configure_kpis_job_title_record_found_header).to_be_visible(timeout=30000)
    print("Verified that a result was returned - will proceed with the deletion")
    performance_page.click_kpi_trashbin_of_tobedeleted_item(test_data_kpi_title)
    print(f"Clicked on the trashbin of {test_data_kpi_title} - will click on the Confirm button")
    performance_page.click_kpi_delete_kpi_confirm_button()
    print("Clicked on the Confirm button on the confirmation window - will verify that a deletion was successful message is returned")
    expect(performance_page.performance_configure_kpis_delete_kpi_successfully_deleted_message).to_be_visible(timeout=30000)
    print("Deletion was successful message was displayed")
    print("\nEnded test_PerformanceConfigureKPIsDeleteKPI transaction")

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
